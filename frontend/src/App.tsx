import { useEffect, useState } from "react";
import "./App.css";
import DependencyGraph from "./DependencyGraph";
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
  PieChart,
  Pie,
  Cell,
  LineChart,
  Line,
} from "recharts";
const API_URL = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";
interface Service {
  id: number;
  name: string;
  status: string;
  latency_ms: number;
}
interface LatencyHistory {
  time: string;
  average_latency: number;
}
interface Incident {
  id: number;
  service_id: number;
  service_name: string;
  status: string;
  severity: string;
  description: string;
  started_at: string;
  resolved_at: string | null;
}
function App() {
  const [services, setServices] = useState<Service[]>([]);
  const [error, setError] = useState("");
  const [latencyHistory, setLatencyHistory] =
      useState<LatencyHistory[]>([]);
  const [incidents, setIncidents] =
  useState<Incident[]>([]);
  useEffect(() => {
    async function fetchServices() {
      try {
        const response = await fetch(
  		`${API_URL}/services`
	);

        if (!response.ok) {
          throw new Error("Request failed");
        }

        const data = await response.json();
        setServices(data);
        setError("");
      } catch {
        setError("Unable to connect to backend");
      }
    }

    fetchServices();

    const interval = setInterval(fetchServices, 5000);

    return () => clearInterval(interval);
  }, []);
  useEffect(() => {
  async function fetchLatencyHistory() {
    try {
      const response = await fetch(
  	`${API_URL}/latency-history`
      );

      if (!response.ok) {
        throw new Error("Request failed");
      }

      const data = await response.json();
      setLatencyHistory(data);
    } catch (error) {
      console.error(error);
    }
  }

  fetchLatencyHistory();

  const interval = setInterval(fetchLatencyHistory, 5000);

  return () => clearInterval(interval);
}, []);
useEffect(() => {
  async function fetchIncidents() {
    try {
      const response = await fetch(
  	`${API_URL}/incidents`
      );

      if (!response.ok) {
        throw new Error("Request failed");
      }

      const data = await response.json();
      setIncidents(data);
    } catch (error) {
      console.error(error);
    }
  }

  fetchIncidents();

  const interval = setInterval(fetchIncidents, 5000);

  return () => clearInterval(interval);
}, []);
const totalIncidents = incidents.length;

const openIncidents = incidents.filter(
  (incident) => incident.status === "open"
).length;

const resolvedIncidents = incidents.filter(
  (incident) => incident.status === "resolved"
).length;
const totalServices = services.length;

const healthyServices = services.filter(
  (service) => service.status === "healthy"
).length;

const unhealthyServices = services.filter(
  (service) => service.status === "unhealthy"
).length;

const averageLatency = totalServices > 0
  ? services.reduce(
      (sum, service) => sum + service.latency_ms, 0
    ) / totalServices
  : 0;
  const healthData = [
  { name: "Healthy", value: healthyServices },
  { name: "Unhealthy", value: unhealthyServices }
];

const COLORS = ["#22c55e", "#ef4444"];
  return (
    <div>
      <h1>CloudOps</h1>
      <h2>Service Reliability Dashboard</h2>
      <div className="kpi-grid">
  <div className="kpi-card">
    <h3>Total Services</h3>
    <h2>{totalServices}</h2>
  </div>

  <div className="kpi-card">
    <h3>Healthy Services</h3>
    <h2 style={{ color: "#22c55e" }}>
      {healthyServices}
    </h2>
  </div>

  <div className="kpi-card">
    <h3>Unhealthy Services</h3>
    <h2 style={{ color: "#ef4444" }}>
      {unhealthyServices}
    </h2>
  </div>

  <div className="kpi-card">
    <h3>Average Latency</h3>
    <h2>{averageLatency.toFixed(2)} ms</h2>
  </div>
</div>
<div className="chart-card">
  <h2>Service Response Times</h2>

  <ResponsiveContainer width="100%" height={350}>
    <BarChart data={services}>
      <CartesianGrid strokeDasharray="3 3" stroke="#334155" />

      <XAxis
        dataKey="name"
        stroke="#94a3b8"
        tick={{ fontSize: 11 }}
        interval={0}
        angle={-25}
        textAnchor="end"
        height={90}
      />

      <YAxis stroke="#94a3b8" unit=" ms" />

      <Tooltip />

      <Bar
        dataKey="latency_ms"
        name="Latency (ms)"
        fill="#3b82f6"
        radius={[6, 6, 0, 0]}
      />
    </BarChart>
  </ResponsiveContainer>

</div>
      {error && <p>{error}</p>}
      <div className="chart-card">
  <h2>Historical Latency — Last 30 Minutes</h2>

  <ResponsiveContainer width="100%" height={350}>
    <LineChart data={latencyHistory}>
      <CartesianGrid
        strokeDasharray="3 3"
        stroke="#334155"
      />

      <XAxis
        dataKey="time"
        stroke="#94a3b8"
        tickFormatter={(time) =>
          new Date(time).toLocaleTimeString([], {
            hour: "2-digit",
            minute: "2-digit"
          })
        }
      />

      <YAxis stroke="#94a3b8" unit=" ms" />

      <Tooltip
        labelFormatter={(time) =>
  	   typeof time === "string" || typeof time === "number"
    		? new Date(time).toLocaleTimeString()
    		: ""
	}
        contentStyle={{
          backgroundColor: "#1e293b",
          border: "1px solid #334155",
          borderRadius: "8px"
        }}
      />

      <Line
        type="monotone"
        dataKey="average_latency"
        name="Average Latency (ms)"
        stroke="#3b82f6"
        strokeWidth={3}
        dot={false}
      />
    </LineChart>
  </ResponsiveContainer>
</div>
<div className="chart-card">
  <h2>Service Health Overview</h2>

  <ResponsiveContainer width="100%" height={300}>
    <PieChart>
      <Pie
        data={healthData}
        dataKey="value"
        nameKey="name"
        cx="50%"
        cy="50%"
        innerRadius={70}
        outerRadius={110}
        label
      >
        {healthData.map((entry, index) => (
          <Cell
            key={entry.name}
            fill={COLORS[index]}
          />
        ))}
      </Pie>

      <Tooltip />
    </PieChart>
  </ResponsiveContainer>
</div>
      <DependencyGraph />
      <div className="table-container">
          <h2>Service Monitoring</h2>

  <table className="service-table">
    <thead>
      <tr>
        <th>Service ID</th>
        <th>Service Name</th>
        <th>Status</th>
        <th>Latency</th>
      </tr>
    </thead>

    <tbody>
      {services.map((service) => (
        <tr key={service.id}>
          <td>{service.id}</td>
          <td>{service.name}</td>
          <td>
            <span className={`status ${service.status}`}>
              ● {service.status}
            </span>
          </td>
          <td>{service.latency_ms.toFixed(2)} ms</td>
        </tr>
      ))}
    </tbody>
  </table>
</div>
<div className="table-container">
  <h2>Incident Management</h2>

  <div className="kpi-grid">
    <div className="kpi-card">
      <h3>Total Incidents</h3>
      <h2>{totalIncidents}</h2>
    </div>

    <div className="kpi-card">
      <h3>Open Incidents</h3>
      <h2 style={{ color: "#ef4444" }}>
        {openIncidents}
      </h2>
    </div>

    <div className="kpi-card">
      <h3>Resolved Incidents</h3>
      <h2 style={{ color: "#22c55e" }}>
        {resolvedIncidents}
      </h2>
    </div>
  </div>

  <table className="service-table">
    <thead>
      <tr>
        <th>Incident ID</th>
        <th>Service</th>
        <th>Severity</th>
        <th>Status</th>
        <th>Started At</th>
        <th>Resolved At</th>
      </tr>
    </thead>

    <tbody>
      {incidents.map((incident) => (
        <tr key={incident.id}>
          <td>{incident.id}</td>
          <td>{incident.service_name}</td>
          <td style={{ color: "#ef4444" }}>
            {incident.severity}
          </td>
          <td>
            <span className={`status ${
              incident.status === "resolved"
                ? "healthy"
                : "unhealthy"
            }`}>
              ● {incident.status}
            </span>
          </td>
          <td>
            {new Date(incident.started_at).toLocaleString()}
          </td>
          <td>
            {incident.resolved_at
              ? new Date(incident.resolved_at).toLocaleString()
              : "Ongoing"}
          </td>
        </tr>
      ))}
    </tbody>
  </table>
</div>
    </div>
  );
}

export default App;
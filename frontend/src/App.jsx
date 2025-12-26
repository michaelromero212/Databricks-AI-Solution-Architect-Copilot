import React, { useState } from 'react';
import './styles/index.css';
import {
  ClipboardList,
  Map,
  Library,
  BarChart3,
  Settings,
  ChevronRight,
  Search,
  Database,
  Layers,
  Shield,
  Zap,
  GitBranch,
  TrendingUp,
  Clock,
  Users,
  Sparkles,
  ArrowRight,
  Check,
  Server,
  Cloud,
  Lock,
  RefreshCw,
  FileText,
  Plus,
  CheckCircle,
  Loader2
} from 'lucide-react';

// Sidebar Component
const Sidebar = ({ activeTab, setActiveTab }) => {
  const menuItems = [
    { id: 'intake', label: 'Engagement Intake', icon: ClipboardList },
    { id: 'architecture', label: 'Solution Design', icon: Map },
    { id: 'patterns', label: 'Pattern Library', icon: Library },
    { id: 'metrics', label: 'Impact Dashboard', icon: BarChart3 },
  ];

  return (
    <aside className="sidebar">
      <div className="sidebar-header">
        <div className="sidebar-brand">
          <div className="sidebar-logo">
            <Database size={20} color="white" />
          </div>
          <div>
            <div className="sidebar-title">PS COPILOT</div>
            <div className="sidebar-subtitle">Solution Architect AI</div>
          </div>
        </div>
      </div>

      <nav className="sidebar-nav">
        <div className="nav-section">
          <div className="nav-section-title">Workspace</div>
          {menuItems.map((item) => (
            <div
              key={item.id}
              onClick={() => setActiveTab(item.id)}
              className={`nav-item ${activeTab === item.id ? 'active' : ''}`}
            >
              <item.icon size={20} className="nav-item-icon" />
              <span>{item.label}</span>
              {activeTab === item.id && <span className="nav-item-indicator" />}
            </div>
          ))}
        </div>
      </nav>

      <div className="sidebar-footer">
        <div className="nav-item">
          <Settings size={18} className="nav-item-icon" />
          <span>Settings</span>
        </div>
      </div>
    </aside>
  );
};

// Page Header Component
const PageHeader = ({ title, subtitle, children }) => (
  <header className="page-header">
    <div className="page-header-content">
      <div>
        <h1 className="page-title">{title}</h1>
        {subtitle && <p className="page-subtitle">{subtitle}</p>}
      </div>
      <div className="page-actions">
        {children}
      </div>
    </div>
  </header>
);

// Search Component
const SearchInput = ({ placeholder = "Search..." }) => (
  <div className="search-container">
    <Search size={18} color="var(--text-muted)" />
    <input
      type="text"
      className="search-input"
      placeholder={placeholder}
    />
  </div>
);

// Simple Bar Chart Component
const BarChart = ({ data, title }) => {
  const maxValue = Math.max(...data.map(d => d.value));

  return (
    <div style={{ padding: '1rem 0' }}>
      {data.map((item, i) => (
        <div key={i} style={{ marginBottom: '1rem' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem' }}>
            <span style={{ fontSize: '0.875rem', color: 'var(--text-secondary)' }}>{item.label}</span>
            <span style={{ fontSize: '0.875rem', fontWeight: 600 }}>{item.value}</span>
          </div>
          <div style={{
            height: '8px',
            background: 'var(--bg-tertiary)',
            borderRadius: '4px',
            overflow: 'hidden'
          }}>
            <div style={{
              height: '100%',
              width: `${(item.value / maxValue) * 100}%`,
              background: item.color || 'var(--accent-primary)',
              borderRadius: '4px',
              transition: 'width 0.5s ease'
            }} />
          </div>
        </div>
      ))}
    </div>
  );
};

// Donut Chart Component
const DonutChart = ({ data }) => {
  const total = data.reduce((sum, d) => sum + d.value, 0);
  let currentAngle = 0;

  const colors = ['#ff3621', '#3b82f6', '#10b981', '#f59e0b', '#8b5cf6'];

  return (
    <div style={{ display: 'flex', alignItems: 'center', gap: '2rem', padding: '1rem 0' }}>
      <svg width="120" height="120" viewBox="0 0 120 120">
        {data.map((item, i) => {
          const angle = (item.value / total) * 360;
          const startAngle = currentAngle;
          currentAngle += angle;

          const x1 = 60 + 50 * Math.cos((startAngle - 90) * Math.PI / 180);
          const y1 = 60 + 50 * Math.sin((startAngle - 90) * Math.PI / 180);
          const x2 = 60 + 50 * Math.cos((startAngle + angle - 90) * Math.PI / 180);
          const y2 = 60 + 50 * Math.sin((startAngle + angle - 90) * Math.PI / 180);

          const largeArc = angle > 180 ? 1 : 0;

          return (
            <path
              key={i}
              d={`M 60 60 L ${x1} ${y1} A 50 50 0 ${largeArc} 1 ${x2} ${y2} Z`}
              fill={colors[i % colors.length]}
              opacity={0.9}
            />
          );
        })}
        <circle cx="60" cy="60" r="30" fill="var(--bg-secondary)" />
      </svg>
      <div style={{ flex: 1 }}>
        {data.map((item, i) => (
          <div key={i} style={{ display: 'flex', alignItems: 'center', gap: '0.75rem', marginBottom: '0.5rem' }}>
            <div style={{ width: '12px', height: '12px', borderRadius: '3px', background: colors[i % colors.length] }} />
            <span style={{ fontSize: '0.875rem', color: 'var(--text-secondary)', flex: 1 }}>{item.label}</span>
            <span style={{ fontSize: '0.875rem', fontWeight: 600 }}>{item.value}</span>
          </div>
        ))}
      </div>
    </div>
  );
};

// Engagement Intake View
const IntakeView = ({ onGenerate, isGenerating }) => {
  const [formData, setFormData] = useState({
    customerName: '',
    industry: '',
    dataSources: '',
    dataVolume: 'Less than 1 TB',
    dataVelocity: 'Batch (Daily/Weekly)',
    workloads: [],
    securityReqs: '',
    timeline: ''
  });

  const industries = [
    'Retail & E-commerce',
    'Financial Services',
    'Healthcare & Life Sciences',
    'Manufacturing',
    'Media & Entertainment',
    'Technology',
    'Public Sector'
  ];

  const workloadTypes = [
    { id: 'bi', label: 'Business Intelligence', icon: BarChart3 },
    { id: 'streaming', label: 'Real-time Streaming', icon: Zap },
    { id: 'ml', label: 'Machine Learning', icon: Sparkles },
    { id: 'genai', label: 'Generative AI', icon: GitBranch },
  ];

  const toggleWorkload = (id) => {
    setFormData(prev => ({
      ...prev,
      workloads: prev.workloads.includes(id)
        ? prev.workloads.filter(w => w !== id)
        : [...prev.workloads, id]
    }));
  };

  const handleSubmit = () => {
    if (!formData.customerName || !formData.industry) {
      alert('Please fill in Customer Name and Industry');
      return;
    }
    onGenerate(formData);
  };

  return (
    <>
      <PageHeader
        title="New Engagement Intake"
        subtitle="Capture customer context to generate tailored architecture recommendations"
      >
        <button className="btn btn-secondary">
          <FileText size={18} />
          Load Template
        </button>
      </PageHeader>

      <div className="page-body">
        <div style={{ maxWidth: '900px' }}>
          <div className="card">
            <div className="card-header">
              <h3 className="card-title">Customer Information</h3>
              <span className="badge badge-warning">Draft</span>
            </div>
            <div className="card-body">
              <div style={{ display: 'flex', flexDirection: 'column', gap: '1.5rem' }}>
                <div className="form-row form-row-2">
                  <div className="form-group">
                    <label className="form-label">Customer Name</label>
                    <input
                      type="text"
                      className="form-input"
                      placeholder="Enter customer name"
                      value={formData.customerName}
                      onChange={(e) => setFormData({ ...formData, customerName: e.target.value })}
                    />
                  </div>
                  <div className="form-group">
                    <label className="form-label">Industry</label>
                    <select
                      className="form-select"
                      value={formData.industry}
                      onChange={(e) => setFormData({ ...formData, industry: e.target.value })}
                    >
                      <option value="">Select industry...</option>
                      {industries.map(ind => (
                        <option key={ind} value={ind}>{ind}</option>
                      ))}
                    </select>
                  </div>
                </div>

                <div className="form-group">
                  <label className="form-label">Data Sources</label>
                  <textarea
                    className="form-textarea"
                    rows="3"
                    placeholder="Describe current data sources (S3, ADLS, Snowflake, Kafka, RDBMS, APIs...)"
                    value={formData.dataSources}
                    onChange={(e) => setFormData({ ...formData, dataSources: e.target.value })}
                  />
                </div>

                <div className="form-row form-row-2">
                  <div className="form-group">
                    <label className="form-label">Data Volume</label>
                    <select
                      className="form-select"
                      value={formData.dataVolume}
                      onChange={(e) => setFormData({ ...formData, dataVolume: e.target.value })}
                    >
                      <option>Less than 1 TB</option>
                      <option>1-10 TB</option>
                      <option>10-100 TB</option>
                      <option>100 TB - 1 PB</option>
                      <option>Greater than 1 PB</option>
                    </select>
                  </div>
                  <div className="form-group">
                    <label className="form-label">Data Velocity</label>
                    <select
                      className="form-select"
                      value={formData.dataVelocity}
                      onChange={(e) => setFormData({ ...formData, dataVelocity: e.target.value })}
                    >
                      <option>Batch (Daily/Weekly)</option>
                      <option>Near Real-time (Minutes)</option>
                      <option>Real-time (Seconds)</option>
                      <option>Streaming (Sub-second)</option>
                    </select>
                  </div>
                </div>

                <div className="form-group">
                  <label className="form-label">Workload Types</label>
                  <div style={{ display: 'grid', gridTemplateColumns: 'repeat(2, 1fr)', gap: '0.75rem' }}>
                    {workloadTypes.map(wl => (
                      <div
                        key={wl.id}
                        className="component-item"
                        style={{
                          cursor: 'pointer',
                          borderColor: formData.workloads.includes(wl.id) ? 'var(--accent-primary)' : 'var(--border-subtle)',
                          background: formData.workloads.includes(wl.id) ? 'rgba(255, 54, 33, 0.1)' : 'var(--bg-tertiary)'
                        }}
                        onClick={() => toggleWorkload(wl.id)}
                      >
                        <div className="component-icon" style={{
                          background: formData.workloads.includes(wl.id) ? 'var(--accent-primary)' : 'var(--bg-elevated)'
                        }}>
                          <wl.icon size={20} color={formData.workloads.includes(wl.id) ? 'white' : 'var(--text-secondary)'} />
                        </div>
                        <div className="component-content">
                          <div className="component-name">{wl.label}</div>
                        </div>
                        {formData.workloads.includes(wl.id) && (
                          <CheckCircle size={20} color="var(--accent-primary)" />
                        )}
                      </div>
                    ))}
                  </div>
                </div>

                <div className="form-group">
                  <label className="form-label">Security & Governance Requirements</label>
                  <textarea
                    className="form-textarea"
                    rows="2"
                    placeholder="HIPAA, PCI-DSS, SOC2, data residency requirements..."
                    value={formData.securityReqs}
                    onChange={(e) => setFormData({ ...formData, securityReqs: e.target.value })}
                  />
                </div>

                <div className="form-group">
                  <label className="form-label">Timeline Constraints</label>
                  <input
                    type="text"
                    className="form-input"
                    placeholder="e.g., POC in 4 weeks, Production in Q2 2024"
                    value={formData.timeline}
                    onChange={(e) => setFormData({ ...formData, timeline: e.target.value })}
                  />
                </div>
              </div>
            </div>
          </div>

          <div style={{ marginTop: '1.5rem', display: 'flex', gap: '1rem', justifyContent: 'flex-end' }}>
            <button className="btn btn-secondary">Save as Draft</button>
            <button
              className="btn btn-primary btn-lg"
              onClick={handleSubmit}
              disabled={isGenerating}
            >
              {isGenerating ? (
                <>
                  <Loader2 size={20} className="spin" />
                  Generating...
                </>
              ) : (
                <>
                  Generate Solution Design
                  <ArrowRight size={20} />
                </>
              )}
            </button>
          </div>
        </div>
      </div>
    </>
  );
};

// Architecture View
const ArchitectureView = ({ architecture, engagement, onStartNew }) => {
  // Map component names to icons
  const getIconForComponent = (name) => {
    const iconMap = {
      'Unity Catalog': Shield,
      'Delta Lake': Database,
      'SQL Warehouse': Server,
      'Databricks Jobs': RefreshCw,
      'MLflow': Sparkles,
      'Delta Live Tables': Zap,
      'Auto Loader': Cloud,
    };
    return iconMap[name] || Database;
  };


  if (!architecture) {
    return (
      <>
        <PageHeader
          title="Solution Design"
          subtitle="AI-generated architecture recommendation based on engagement context"
        >
          <button className="btn btn-secondary" disabled>
            <RefreshCw size={18} />
            Regenerate
          </button>
          <button className="btn btn-primary" disabled>
            <Library size={18} />
            Save to Library
          </button>
        </PageHeader>

        <div className="page-body">
          <div className="empty-state">
            <div className="empty-state-icon">
              <Map size={32} />
            </div>
            <h3 className="empty-state-title">No Active Design</h3>
            <p className="empty-state-description">
              Complete an engagement intake to generate an AI-powered architecture recommendation tailored to your customer's needs.
            </p>
            <button className="btn btn-primary" style={{ marginTop: '1.5rem' }} onClick={onStartNew}>
              <ClipboardList size={18} />
              Start New Intake
            </button>
          </div>
        </div>
      </>
    );
  }

  return (
    <>
      <PageHeader
        title="Solution Design"
        subtitle={`Architecture for ${engagement.customerName} (${engagement.industry})`}
      >
        <button className="btn btn-secondary">
          <RefreshCw size={18} />
          Regenerate
        </button>
        <button className="btn btn-primary">
          <Library size={18} />
          Save to Library
        </button>
      </PageHeader>

      <div className="page-body">
        <div style={{ display: 'grid', gridTemplateColumns: '1fr 380px', gap: '2rem' }}>
          <div>
            <div className="card" style={{ marginBottom: '1.5rem' }}>
              <div className="card-header">
                <h3 className="card-title">Architecture Summary</h3>
                <span className="badge badge-success">Generated</span>
              </div>
              <div className="card-body">
                <p style={{ color: 'var(--text-secondary)', lineHeight: 1.7 }}>
                  {architecture.summary}
                </p>
              </div>
            </div>

            <div className="card">
              <div className="card-header">
                <h3 className="card-title">Recommended Components</h3>
              </div>
              <div className="card-body">
                <div className="component-list">
                  {(architecture.components || []).map((comp, i) => {
                    const IconComponent = getIconForComponent(comp.name);
                    return (
                      <div key={i} className="component-item">
                        <div className="component-icon">
                          <IconComponent size={20} color="var(--accent-primary)" />
                        </div>
                        <div className="component-content">
                          <div className="component-name">{comp.name}</div>
                          <div className="component-description">{comp.description}</div>
                          <div style={{
                            marginTop: '0.5rem',
                            padding: '0.5rem 0.75rem',
                            background: 'var(--bg-elevated)',
                            borderRadius: '6px',
                            fontSize: '0.8125rem',
                            color: 'var(--text-muted)'
                          }}>
                            <strong>Justification:</strong> {comp.justification}
                          </div>
                        </div>
                      </div>
                    );
                  })}
                </div>
              </div>
            </div>
          </div>

          <div>
            <div className="card" style={{ marginBottom: '1.25rem' }}>
              <div className="card-header">
                <h3 className="card-title">Engagement Details</h3>
              </div>
              <div className="card-body">
                <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
                  <div>
                    <div style={{ fontSize: '0.75rem', color: 'var(--text-muted)', textTransform: 'uppercase', letterSpacing: '0.05em' }}>Customer</div>
                    <div style={{ fontWeight: 500 }}>{engagement.customerName}</div>
                  </div>
                  <div>
                    <div style={{ fontSize: '0.75rem', color: 'var(--text-muted)', textTransform: 'uppercase', letterSpacing: '0.05em' }}>Industry</div>
                    <div style={{ fontWeight: 500 }}>{engagement.industry}</div>
                  </div>
                  <div>
                    <div style={{ fontSize: '0.75rem', color: 'var(--text-muted)', textTransform: 'uppercase', letterSpacing: '0.05em' }}>Data Volume</div>
                    <div style={{ fontWeight: 500 }}>{engagement.dataVolume}</div>
                  </div>
                  <div>
                    <div style={{ fontSize: '0.75rem', color: 'var(--text-muted)', textTransform: 'uppercase', letterSpacing: '0.05em' }}>Velocity</div>
                    <div style={{ fontWeight: 500 }}>{engagement.dataVelocity}</div>
                  </div>
                </div>
              </div>
            </div>

            <div className="card">
              <div className="card-header">
                <h3 className="card-title">PS Best Practices</h3>
              </div>
              <div className="card-body">
                <ul style={{ paddingLeft: '1.25rem', color: 'var(--text-secondary)', lineHeight: 1.8 }}>
                  {architecture.bestPractices.map((bp, i) => (
                    <li key={i}>{bp}</li>
                  ))}
                </ul>
              </div>
            </div>
          </div>
        </div>
      </div>
    </>
  );
};

// Pattern Library View
const PatternsView = () => {
  const patterns = [
    {
      name: 'Medallion Lakehouse',
      industry: 'Cross-Industry',
      description: 'Bronze-Silver-Gold architecture for progressive data refinement with Delta Lake.',
      complexity: 'Medium',
      tags: ['Delta Lake', 'ETL', 'Best Practice']
    },
    {
      name: 'Real-time Analytics Platform',
      industry: 'Retail',
      description: 'Streaming ingestion with Delta Live Tables for sub-minute freshness dashboards.',
      complexity: 'High',
      tags: ['Streaming', 'DLT', 'Auto Loader']
    },
    {
      name: 'ML Feature Store',
      industry: 'Financial Services',
      description: 'Centralized feature engineering with Unity Catalog and Feature Store integration.',
      complexity: 'High',
      tags: ['MLflow', 'Feature Store', 'UC']
    },
    {
      name: 'Data Mesh Foundation',
      industry: 'Enterprise',
      description: 'Domain-oriented data products with self-serve infrastructure and governance.',
      complexity: 'Very High',
      tags: ['Governance', 'Multi-domain', 'UC']
    },
  ];

  return (
    <>
      <PageHeader
        title="Pattern Library"
        subtitle="Reusable architecture patterns from successful engagements"
      >
        <SearchInput placeholder="Search patterns..." />
        <button className="btn btn-primary">
          <Plus size={18} />
          Add Pattern
        </button>
      </PageHeader>

      <div className="page-body">
        <div className="pattern-grid">
          {patterns.map((pattern, i) => (
            <div key={i} className="pattern-card">
              <div className="pattern-header">
                <div>
                  <h3 className="pattern-title">{pattern.name}</h3>
                  <p className="pattern-industry">{pattern.industry}</p>
                </div>
                <span className={`badge ${pattern.complexity === 'High' || pattern.complexity === 'Very High' ? 'badge-warning' : 'badge-success'}`}>
                  {pattern.complexity}
                </span>
              </div>
              <p className="pattern-description">{pattern.description}</p>
              <div className="pattern-tags">
                {pattern.tags.map((tag, j) => (
                  <span key={j} className="tag">{tag}</span>
                ))}
              </div>
            </div>
          ))}
        </div>
      </div>
    </>
  );
};

// Metrics Dashboard View
const MetricsView = () => {
  const [insights, setInsights] = React.useState(null);
  const [isLoading, setIsLoading] = React.useState(true);
  const [warehouseStatus, setWarehouseStatus] = React.useState('Checking...');
  const [isRefreshing, setIsRefreshing] = React.useState(false);

  React.useEffect(() => {
    const fetchInsights = async () => {
      try {
        const response = await fetch('http://localhost:8000/api/metrics-insights');
        if (response.ok) {
          const data = await response.json();
          setInsights(data.insights);
        }
      } catch (error) {
        console.error('Error fetching metrics insights:', error);
      } finally {
        setIsLoading(false);
      }
    };

    const fetchWarehouseStatus = async () => {
      try {
        const response = await fetch('http://localhost:8000/api/databricks/warehouse-status');
        if (response.ok) {
          const data = await response.json();
          setWarehouseStatus(data.status);
        }
      } catch (error) {
        console.error('Error fetching warehouse status:', error);
        setWarehouseStatus('ERROR');
      }
    };

    fetchInsights();
    fetchWarehouseStatus();
  }, []);

  const handleRefreshMetrics = async () => {
    setIsRefreshing(true);
    // In a real scenario, we'd trigger a specific Job ID from environment variables
    // For demo, we'll call the endpoint with a placeholder or simulated success
    try {
      const response = await fetch('http://localhost:8000/api/databricks/run-job/default_refresh_job', {
        method: 'POST'
      });
      if (response.ok) {
        alert('Metrics refresh job triggered successfully!');
      } else {
        // Fallback for demo if job ID isn't configured yet
        await new Promise(resolve => setTimeout(resolve, 1500));
        alert('Simulated metrics refresh complete!');
      }
    } catch (error) {
      console.error('Error refreshing metrics:', error);
    } finally {
      setIsRefreshing(false);
    }
  };

  const stats = [
    { label: 'Total Engagements', value: '47', trend: '+12%', trendUp: true },
    { label: 'Hours Saved', value: '312', trend: '+28%', trendUp: true, className: 'success' },
    { label: 'Patterns Reused', value: '23', trend: '+8%', trendUp: true, className: 'accent' },
    { label: 'Avg. Design Time', value: '2.4h', trend: '-15%', trendUp: true, className: 'warning' },
  ];

  const industryData = [
    { label: 'Retail & E-commerce', value: 14, color: '#ff3621' },
    { label: 'Financial Services', value: 11, color: '#3b82f6' },
    { label: 'Healthcare', value: 8, color: '#10b981' },
    { label: 'Manufacturing', value: 7, color: '#f59e0b' },
    { label: 'Other', value: 7, color: '#8b5cf6' },
  ];

  const workloadData = [
    { label: 'Business Intelligence', value: 32, color: '#ff3621' },
    { label: 'Real-time Streaming', value: 24, color: '#3b82f6' },
    { label: 'Machine Learning', value: 18, color: '#10b981' },
    { label: 'Generative AI', value: 12, color: '#f59e0b' },
  ];

  return (
    <>
      <PageHeader
        title="Impact Dashboard"
        subtitle="Track PS productivity gains and adoption metrics"
      >
        <div style={{ display: 'flex', alignItems: 'center', gap: '1rem', marginRight: '1rem' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', fontSize: '0.75rem', color: 'var(--text-muted)' }}>
            <Server size={14} />
            Warehouse:
            <span style={{
              color: warehouseStatus === 'RUNNING' ? 'var(--status-success)' : 'var(--status-warning)',
              fontWeight: 600,
              textTransform: 'uppercase'
            }}>
              {warehouseStatus}
            </span>
          </div>
          <button
            className="btn btn-secondary"
            onClick={handleRefreshMetrics}
            disabled={isRefreshing}
            style={{ padding: '0.4rem 0.8rem', fontSize: '0.8125rem' }}
          >
            <RefreshCw size={16} className={isRefreshing ? 'spin' : ''} />
            {isRefreshing ? 'Refreshing...' : 'Refresh Metrics'}
          </button>
        </div>
        <select className="form-select" style={{ minWidth: '160px' }}>
          <option>Last 30 days</option>
          <option>Last 90 days</option>
          <option>Last 12 months</option>
          <option>All time</option>
        </select>
      </PageHeader>

      <div className="page-body">
        <div className="stats-grid">
          {stats.map((stat, i) => (
            <div key={i} className="stat-card">
              <div className="stat-label">{stat.label}</div>
              <div className={`stat-value ${stat.className || ''}`}>{stat.value}</div>
              <div className={`stat-trend ${stat.trendUp ? 'up' : 'down'}`}>
                <TrendingUp size={14} />
                {stat.trend} vs last period
              </div>
            </div>
          ))}
        </div>

        <div style={{ display: 'grid', gridTemplateColumns: '1fr 350px', gap: '1.5rem', marginBottom: '1.5rem' }}>
          <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '1.5rem' }}>
            <div className="card">
              <div className="card-header">
                <h3 className="card-title">Engagements by Industry</h3>
              </div>
              <div className="card-body">
                <DonutChart data={industryData} />
              </div>
            </div>
            <div className="card">
              <div className="card-header">
                <h3 className="card-title">Top Workload Types</h3>
              </div>
              <div className="card-body">
                <BarChart data={workloadData} />
              </div>
            </div>
          </div>

          <div className="card">
            <div className="card-header">
              <h3 className="card-title" style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                <Sparkles size={18} color="var(--accent-primary)" />
                AI Insights
              </h3>
            </div>
            <div className="card-body">
              {isLoading ? (
                <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem', padding: '1rem 0' }}>
                  <div className="skeleton" style={{ height: '40px', width: '100%' }} />
                  <div className="skeleton" style={{ height: '60px', width: '90%' }} />
                </div>
              ) : (
                <div style={{ display: 'flex', flexDirection: 'column', gap: '1.25rem' }}>
                  {insights?.map((insight, i) => (
                    <div key={i}>
                      <div style={{ fontWeight: 600, fontSize: '0.875rem', marginBottom: '0.25rem', color: 'var(--text-primary)' }}>
                        {insight.title}
                      </div>
                      <div style={{ fontSize: '0.8125rem', color: 'var(--text-muted)', lineHeight: 1.5 }}>
                        {insight.content}
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </div>
          </div>
        </div>
      </div>
    </>
  );
};

// Main App
function App() {
  const [activeTab, setActiveTab] = useState('intake');
  const [isGenerating, setIsGenerating] = useState(false);
  const [currentEngagement, setCurrentEngagement] = useState(null);
  const [currentArchitecture, setCurrentArchitecture] = useState(null);

  const handleGenerate = async (formData) => {
    setIsGenerating(true);

    try {
      // Call backend API for AI-powered architecture generation
      const response = await fetch('http://localhost:8000/api/generate-architecture', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(formData),
      });

      if (!response.ok) {
        throw new Error('Failed to generate architecture');
      }

      const result = await response.json();

      setCurrentEngagement(formData);
      setCurrentArchitecture({
        designName: result.design_name,
        summary: result.summary,
        components: result.components,
        bestPractices: result.ps_best_practices
      });

      setActiveTab('architecture');
    } catch (error) {
      console.error('Error generating architecture:', error);
      // Fallback to mock response if backend is not available
      setCurrentEngagement(formData);
      setCurrentArchitecture({
        designName: `${formData.industry} Lakehouse Platform`,
        summary: `Based on ${formData.customerName}'s requirements in the ${formData.industry} sector, we recommend a modern Lakehouse architecture leveraging Delta Lake for unified batch and streaming data processing. Given the ${formData.dataVolume} data volume and ${formData.dataVelocity} velocity requirements, this architecture will provide the scalability and performance needed while maintaining enterprise-grade governance through Unity Catalog.`,
        components: [
          { name: "Unity Catalog", description: "Centralized governance for data and AI assets", justification: "Essential for enterprise governance" },
          { name: "Delta Lake", description: "ACID transactions with time travel", justification: "Foundation for reliable data lakehouse" },
          { name: "SQL Warehouse", description: "Serverless SQL compute", justification: "Cost-effective scaling for BI workloads" },
          { name: "Databricks Jobs", description: "Orchestrated data pipelines", justification: "Automated ETL with monitoring" }
        ],
        bestPractices: [
          'Implement Medallion architecture (Bronze/Silver/Gold) for data quality progression',
          'Use Unity Catalog for centralized access control and data lineage',
          'Leverage Auto Loader for incremental data ingestion',
          'Configure SQL Warehouses with auto-scaling for cost optimization',
          'Implement Delta Live Tables for declarative ETL pipelines'
        ]
      });
      setActiveTab('architecture');
    } finally {
      setIsGenerating(false);
    }
  };

  const renderContent = () => {
    switch (activeTab) {
      case 'intake':
        return <IntakeView onGenerate={handleGenerate} isGenerating={isGenerating} />;
      case 'architecture':
        return (
          <ArchitectureView
            architecture={currentArchitecture}
            engagement={currentEngagement}
            onStartNew={() => setActiveTab('intake')}
          />
        );
      case 'patterns':
        return <PatternsView />;
      case 'metrics':
        return <MetricsView />;
      default:
        return <IntakeView onGenerate={handleGenerate} isGenerating={isGenerating} />;
    }
  };

  return (
    <div className="app-container">
      <Sidebar activeTab={activeTab} setActiveTab={setActiveTab} />
      <main className="main-content">
        {renderContent()}
      </main>
    </div>
  );
}

export default App;

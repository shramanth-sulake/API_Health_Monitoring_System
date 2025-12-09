import React from 'react';

const StatusCard = ({ api }) => {
    const formatTime = (isoString) => {
        if (!isoString) return 'Never';
        const date = new Date(isoString);
        return date.toLocaleString();
    };

    return (
        <div className="status-card">
            <div className="card-header">
                <h2 className="api-name">{api.name}</h2>
                <span className={`status-badge ${api.status}`}>
                    {api.status}
                </span>
            </div>

            <div className="card-details">
                <div className="detail-row">
                    <span className="detail-label">URL</span>
                    <span className="detail-value url">{api.url}</span>
                </div>

                {api.status_code && (
                    <div className="detail-row">
                        <span className="detail-label">Status Code</span>
                        <span className="detail-value">{api.status_code}</span>
                    </div>
                )}

                {api.response_time_ms !== null && api.response_time_ms !== undefined && (
                    <div className="detail-row">
                        <span className="detail-label">Response Time</span>
                        <span className="detail-value">{api.response_time_ms} ms</span>
                    </div>
                )}

                <div className="detail-row">
                    <span className="detail-label">Last Checked</span>
                    <span className="detail-value">{formatTime(api.last_checked)}</span>
                </div>
            </div>

            {api.error_message && (
                <div className="error-message">
                    <strong>Error:</strong> {api.error_message}
                </div>
            )}
        </div>
    );
};

export default StatusCard;

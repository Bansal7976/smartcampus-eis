function AnomalyBadge({ severity }) {
  const classes = {
    HIGH: 'bg-red-900 text-red-300 border border-red-700',
    MEDIUM: 'bg-amber-900 text-amber-300 border border-amber-700',
    LOW: 'bg-teal-900 text-teal-300 border border-teal-700',
  }
  return <span className={`rounded-full px-2 py-1 text-xs ${classes[severity] || classes.LOW}`}>{severity}</span>
}

export default AnomalyBadge

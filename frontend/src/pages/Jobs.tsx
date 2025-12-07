import JobCard from "../components/JobCard"

export default function Jobs() {
  const jobs = [
    {
      id: 1,
      title: "Desenvolvedor Backend",
      company: "TechCorp",
      location: "Remoto",
      skills: ["Node.js", "AWS", "Microservices"],
    },
    {
      id: 2,
      title: "React Frontend Pleno",
      company: "InnovaSoft",
      location: "São Paulo",
      skills: ["React", "Typescript", "Tailwind"],
    }
  ];

  return (
    <div className="space-y-4">
      <h2 className="text-xl font-semibold mb-4">Vagas Encontradas</h2>

      <div className="grid gap-4">
        {jobs.map(job => <JobCard key={job.id} job={job} />)}
      </div>
    </div>
  );
}

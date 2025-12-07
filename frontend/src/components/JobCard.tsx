import { Card, CardContent, CardHeader, CardTitle } from "./ui/card";

export default function JobCard({ job }: any) {
  return (
    <Card className="p-4 hover:shadow-lg transition rounded-xl border">
      <CardHeader>
        <CardTitle>{job.title}</CardTitle>
      </CardHeader>

      <CardContent>
        <p><strong>Empresa:</strong> {job.company}</p>
        <p><strong>Local:</strong> {job.location}</p>

        {job.salary && (
          <p className="text-green-600 font-semibold mt-2">
            Salário: {job.salary}
          </p>
        )}

        <p className="mt-4 text-sm text-gray-600">
          {job.description}
        </p>
      </CardContent>
    </Card>
  );
}

type RouteContext = { params: Promise<{ path: string[] }> };

export async function POST(request: Request, context: RouteContext) {
  const apiUrl = process.env.QUBIQ_API_URL;
  const internalToken = process.env.QUBIQ_API_TOKEN;

  if (!apiUrl || !internalToken) {
    return Response.json(
      { error: { code: "service_not_configured", message: "The preview service is not configured yet." } },
      { status: 503 },
    );
  }

  const { path } = await context.params;
  const safePath = path.map((segment) => encodeURIComponent(segment)).join("/");
  const baseUrl = apiUrl.endsWith("/") ? apiUrl.slice(0, -1) : apiUrl;
  const upstream = await fetch(`${baseUrl}/api/v1/${safePath}`, {
    method: "POST",
    headers: {
      "Content-Type": request.headers.get("content-type") ?? "application/json",
      "X-QUBIQ-Internal-Token": internalToken,
    },
    body: await request.text(),
    cache: "no-store",
  });

  return new Response(upstream.body, {
    status: upstream.status,
    headers: {
      "Content-Type": upstream.headers.get("content-type") ?? "application/json",
      "Cache-Control": "no-store",
    },
  });
}

import { NextRequest, NextResponse } from "next/server";

export function middleware(request: NextRequest) {
  const expectedUser = process.env.QUBIQ_ACCESS_USERNAME;
  const expectedPassword = process.env.QUBIQ_ACCESS_PASSWORD;

  if (!expectedUser || !expectedPassword) {
    return new NextResponse("Preview access is not configured.", { status: 503 });
  }

  const authorization = request.headers.get("authorization");
  if (authorization?.startsWith("Basic ")) {
    try {
      const decoded = atob(authorization.slice(6));
      const separator = decoded.indexOf(":");
      const username = separator >= 0 ? decoded.slice(0, separator) : "";
      const password = separator >= 0 ? decoded.slice(separator + 1) : "";
      if (username === expectedUser && password === expectedPassword) {
        return NextResponse.next();
      }
    } catch {
      // Invalid Base64 credentials are treated as an authentication failure.
    }
  }

  return new NextResponse("Authentication required.", {
    status: 401,
    headers: { "WWW-Authenticate": 'Basic realm="QUBIQ Preview", charset="UTF-8"' },
  });
}

export const config = {
  matcher: ["/((?!_next/static|_next/image|favicon.ico).*)"],
};

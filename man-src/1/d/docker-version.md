---

title: "docker-version(1)"
name: "docker-version"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-version/"
description: "docker-version – Show the Docker version information"
---

<p>docker-version – Show the Docker version information</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker version [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The version command prints the current version number for all independently versioned Docker components.</p>

  <h2>Display Docker version information</h2>
<p>The default output renders all version information divided into two sections; the &quot;Client&quot; section contains information about the Docker CLI and client components, and the &quot;Server&quot; section contains information about the Docker Engine and components used by the Engine, such as the &quot;Containerd&quot; and &quot;Runc&quot; OCI Runtimes.</p>

<p>The information shown may differ depending on how you installed Docker and what components are in use. The following example shows the output on a macOS machine running Docker Desktop:</p>

<pre>$ docker version
Client: Docker Engine - Community
 Version:           28.5.1
 API version:       1.51
 Go version:        go1.24.8
 Git commit:        e180ab8
 Built:             Wed Oct  8 12:16:17 2025
 OS/Arch:           darwin/arm64
 Context:           desktop-linux
Server: Docker Desktop 4.49.0 (12345)
 Engine:
  Version:          28.5.1
  API version:      1.51 (minimum version 1.24)
  Go version:       go1.24.8
  Git commit:       f8215cc
  Built:            Wed Oct  8 12:18:25 2025
  OS/Arch:          linux/arm64
  Experimental:     false
 containerd:
  Version:          1.7.27
  GitCommit:        05044ec0a9a75232cad458027ca83437aae3f4da
 runc:
  Version:          1.2.5
  GitCommit:        v1.2.5-0-g59923ef
 docker-init:
  Version:          0.19.0
  GitCommit:        de40ad0
</pre>

<p>Get server version:</p>

<pre>$ docker version --format '{{.Server.Version}}'
28.5.1
</pre>

<p>Dump raw data:</p>

<p>To view all available fields, you can use the format <b>{{json .}}</b>.</p>

<pre>$ docker version --format '{{json .}}'
{&quot;Client&quot;:&quot;Version&quot;:&quot;28.5.1&quot;,&quot;ApiVersion&quot;:&quot;1.51&quot;, ...}
</pre>

 <h2>OPTIONS</h2>
<p><b>-f</b>, <b>--format</b>=&quot;&quot; 	Format output using a custom template: 'json': Print in JSON format 'TEMPLATE': Print output using the given Go template. Refer to https://docs.docker.com/go/formatting/ for more information about formatting output with templates</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker/">docker</a>(1)</b></p>

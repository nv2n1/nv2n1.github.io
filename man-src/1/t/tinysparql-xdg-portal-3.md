---
title: "tinysparql-xdg-portal-3(1)"
name: "tinysparql-xdg-portal-3"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tinysparql-xdg-portal-3/"
description: "tinysparql-xdg-portal-3 – Portal to Tracker endpoints"
---

<p>tinysparql-xdg-portal-3 – Portal to Tracker endpoints</p> <h2>SYNOPSIS</h2>
<pre><code>tinysparql-xdg-portal-3 [--version | -v]</code></pre><h2>DESCRIPTION</h2>
<p>This daemon allows access to TinySPARQL endpoints in a controlled manner. By default access to every service is disallowed, services may be whitelisted through additional policy in the <i>.flatpak-info</i> file.</p>
<p>When whitelisting services, the policy may define specific graph names to allow access to, the <i>default</i> keyword to allow access to the default unnamed graph, or <i>*</i> keyword to allow access to all graphs.</p> <h2>CONFIGURATION</h2>
<p>When interacting with sandboxed clients, the service expects the following format in the <i>.flatpak-info</i> file:</p>
 <pre>[Policy Tracker3]
dbus:org.example.SparqlEndpoint1=graphA;graphB;default
dbus:org.example.SparqlEndpoint2=*</pre> <p>This will allow access to the endpoints behind the <b>org.example.SparqlEndpoint1</b> and <b>org.example.SparqlEndpoint2</b> bus names. Only to the <b>graphA</b> and <b>graphB</b> graph IRIs and the default unnamed graph on the first endpoint, and to all graphs in the second.</p>
<p>This policy can be set when building or running the sandboxed application through the --add-policy option. This can be set via <b>finish-args</b> in the flatpak manifest, specified along the build chain in <b><a href="/docs/linux/man/1-flatpak-build-finish/">flatpak-build-finish</a></b>(1), or modified at start time with <b><a href="/docs/linux/man/1-flatpak-run/">flatpak-run</a></b>(1). For example:</p>
 <pre>$ flatpak run \
  --add-policy=Tracker3.dbus:org.example.SparqlEndpoint1=graphA \
  --add-policy=Tracker3.dbus:org.example.SparqlEndpoint1=graphB \
  --add-policy=Tracker3.dbus:org.example.SparqlEndpoint1=default \
  --add-policy=Tracker3.dbus:org.example.SparqlEndpoint2=* \
  org.freedesktop.ExampleSandbox</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak-build-finish/">flatpak-build-finish</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-override/">flatpak-override</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-run/">flatpak-run</a></b>(1)</p>

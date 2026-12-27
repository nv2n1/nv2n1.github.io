---
title: "podman-system-connection-list(1)"
name: "podman-system-connection-list"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-system-connection-list/"
description: "podman-system-connection-list – List the destination for the Podman service(s)"
---

<p>podman-system-connection-list – List the destination for the Podman service(s)</p>
 <h2>SYNOPSIS</h2>
<p>podman system connection list [options]</p><p>podman system connection ls [options]</p><h2>DESCRIPTION</h2>
<p>List ssh destination(s) for podman service(s).</p>
 <h2>OPTIONS</h2> <h3><b>--format</b>, <b>-f</b>=<i>format</i></h3>
<p>Change the default output format. This can be of a supported type like 'json' or a Go template. Valid placeholders for the Go template listed below:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Placeholder</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>.Default</td> <td>Indicates whether connection is the default</td> </tr> <tr> <td>.Identity</td> <td>Path to file containing SSH identity</td> </tr> <tr> <td>.Name</td> <td>Connection Name/Identifier</td> </tr> <tr> <td>.ReadWrite</td> <td>Indicates if this connection can be modified using the system connection commands</td> </tr> <tr> <td>.TLSCA</td> <td>Path to a PEM file containing the certificate authority bundle to verify the server's certificate against.</td> </tr> <tr> <td>.TLSCert</td> <td>Path to a PEM file containing the certificate authority bundle to verify the server's certificate against.</td> </tr> <tr> <td>.TLSKey</td> <td>Path to a PEM file containing the private key matching <b>.TLSCA</b></td> </tr> <tr> <td>.URI</td> <td>URI to podman service. Valid schemes are ssh://[user@]<i>host</i>[:port]<i>Unix domain socket</i>[?secure=True], unix://<i>Unix domain socket</i>, and tcp://localhost[:<i>port</i>]</td> </tr>
</table>
 <h3><b>--quiet</b>, <b>-q</b></h3>
<p>Only show connection names</p>
 <h2>EXAMPLE</h2>
<p>List system connections:</p>

<pre>$ podman system connection list
Name URI                                                      Identity	    Default  ReadWrite
deva ssh://root@example.com:/run/podman/podman.sock           ~/.ssh/id_rsa true     true
devb ssh://user@example.com:/run/user/1000/podman/podman.sock ~/.ssh/id_rsa false    true
</pre>

<p>Show connections in JSON format:</p>

<pre>$ podman system connection list --format json
[
    {
        &quot;Name&quot;: &quot;podman-machine-default&quot;,
        &quot;URI&quot;: &quot;ssh://core@127.0.0.1:53298/run/user/501/podman/podman.sock&quot;,
        &quot;Identity&quot;: &quot;/Users/ragm/.local/share/containers/podman/machine/machine&quot;,
        &quot;IsMachine&quot;: true,
        &quot;Default&quot;: true,
        &quot;ReadWrite&quot;: true
    },
    {
        &quot;Name&quot;: &quot;podman-machine-default-root&quot;,
        &quot;URI&quot;: &quot;ssh://root@127.0.0.1:53298/run/podman/podman.sock&quot;,
        &quot;Identity&quot;: &quot;/Users/ragm/.local/share/containers/podman/machine/machine&quot;,
        &quot;IsMachine&quot;: true,
        &quot;Default&quot;: false,
        &quot;ReadWrite&quot;: true
    }
]
</pre>

<p>Show connection names and URIs:</p>

<pre>$ podman system connection list --format &quot;{{.Name}}\t{{.URI}}&quot;
podman-machine-default	ssh://core@127.0.0.1:53298/run/user/501/podman/podman.sock
podman-machine-default-root	ssh://root@127.0.0.1:53298/run/podman/podman.sock
</pre>

<p>Show all connection details in a comprehensive format:</p>

<pre>$ podman system connection list --format &quot;Name: {{.Name}}\nURI: {{.URI}}\nIdentity: {{.Identity}}\nDefault: {{.Default}}\nReadWrite: {{.ReadWrite}}\n---&quot;
Name: podman-machine-default
URI: ssh://core@127.0.0.1:53298/run/user/501/podman/podman.sock
Identity: /Users/ragm/.local/share/containers/podman/machine/machine
Default: true
ReadWrite: true
---
Name: podman-machine-default-root
URI: ssh://root@127.0.0.1:53298/run/podman/podman.sock
Identity: /Users/ragm/.local/share/containers/podman/machine/machine
Default: false
ReadWrite: true
---
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-system(1)</b>, <b>podman-system-connection(1)</b></p>
 <h2>HISTORY</h2>
<p>July 2020, Originally compiled by Jhon Honce (jhonce at redhat dot com)</p>

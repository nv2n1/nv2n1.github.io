---
title: "podman-system-connection-add(1)"
name: "podman-system-connection-add"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-system-connection-add/"
description: "podman-system-connection-add – Record destination for the Podman service"
---

<p>podman-system-connection-add – Record destination for the Podman service</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman system connection add [options] name destination</code></pre><h2>DESCRIPTION</h2>
<p>Record ssh destination for remote podman service(s). The ssh destination is given as one of: <br/> - [user@]hostname[:port] <br/> - ssh://[user@]hostname[:port] <br/> - unix://path <br/> - tcp://hostname:port</p>

<p>The user is prompted for the remote ssh login password or key file passphrase as required. The <b>ssh-agent</b> is supported if it is running.</p>
 <h2>OPTIONS</h2> <h3><b>--default</b>, <b>-d</b></h3>
<p>Make the new destination the default for this user. The default is <b>false</b>.</p>
 <h3><b>--identity</b>=<i>path</i></h3>
<p>Path to ssh identity file. If the identity file has been encrypted, Podman prompts the user for the passphrase. If no identity file is provided and no user is given, Podman defaults to the user running the podman command. Podman prompts for the login password on the remote server.</p>
 <h3><b>--port</b>, <b>-p</b>=<i>port</i></h3>
<p>Port for ssh destination. The default value is <b>22</b>.</p>
 <h3><b>--socket-path</b>=<i>path</i></h3>
<p>Path to the Podman service unix domain socket on the ssh destination host</p>
 <h3><b>--tls-ca</b>=<i>path</i></h3>
<p>Path to a PEM file containing the certificate authority bundle to verify the server's certificate against.</p>
 <h3><b>--tls-cert</b>=<i>path</i></h3>
<p>Path to a PEM file containing the TLS client certificate to present to the server. <b>--tls-key</b> must also be provided.</p>
 <h3><b>--tls-key</b>=<i>path</i></h3>
<p>Path to a PEM file containing the private key matching <b>--tls-cert</b>. <b>--tls-cert</b> must also be provided.</p>
 <h2>EXAMPLE</h2>
<p>Add a named system connection:</p>

<pre>$ podman system connection add QA podman.example.com
</pre>

<p>Add a system connection using SSH data:</p>

<pre>$ podman system connection add --identity ~/.ssh/dev_rsa production ssh://root@server.example.com:2222
</pre>

<p>Add a named system connection to local Unix domain socket:</p>

<pre>$ podman system connection add testing unix:///run/podman/podman.sock
</pre>

<p>Add a named system connection to local tcp socket:</p>

<pre>$ podman system connection add debug tcp://localhost:8080
</pre>

<p>Add a connection with a custom port:</p>

<pre>$ podman system connection add --port 2222 staging user@staging.example.com
</pre>

<p>Add a connection with a custom socket path:</p>

<pre>$ podman system connection add --socket-path /run/user/1000/podman/podman.sock remote-user user@remote.example.com
</pre>

<p>Add a connection and make it the default:</p>

<pre>$ podman system connection add --default production root@prod.example.com
</pre>

<p>Add a named system connection to remote tcp socket secured via TLS:</p>

<pre>$ podman system connection add secure-debug --tls-cert=tls.crt --tls-key=tls.key --tls-ca=ca.crt tcp://podman.example.com:8443
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-system(1)</b>, <b>podman-system-connection(1)</b></p>
 <h2>HISTORY</h2>
<p>June 2020, Originally compiled by Jhon Honce (jhonce at redhat dot com)</p>

---
title: "podman-system-service(1)"
name: "podman-system-service"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-system-service/"
description: "podman-system-service – Run an API service"
---

<p>podman-system-service – Run an API service</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman system service [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>podman system service</b> command creates a listening service that answers API calls for Podman. The command is available on Linux systems and is usually executed in systemd services. The command is not available when the Podman command is executed directly on a Windows or macOS host or in other situations where the Podman command is accessing a remote Podman API service.</p>

<p>The REST API provided by <b>podman system service</b> is split into two parts: a compatibility layer offering support for the Docker v1.40 API, and a Podman-native Libpod layer. Documentation for the latter is available at <i>https://docs.podman.io/en/latest/_static/api.html</i>. Both APIs are versioned, but the server does not reject requests with an unsupported version set.</p>
 <h3>Run the command in a systemd service</h3>
<p>The command <b>podman system service</b> supports systemd socket activation. When the command is run in a systemd service, the API service can therefore be provided on demand. If the systemd service is not already running, it will be activated as soon as a client connects to the listening socket. Systemd then executes the <b>podman system service</b> command. After some time of inactivity, as defined by the <b>--time</b> option, the command terminates. Systemd sets the <i>podman.service</i> state as inactive. At this point there is no <b>podman system service</b> process running. No unnecessary compute resources are wasted. As soon as another client connects, systemd activates the systemd service again.</p>

<p>The systemd unit files that declares the Podman API service for users are</p>
<ul> <li><i>/usr/lib/systemd/user/podman.service</i></li> <li><i>/usr/lib/systemd/user/podman.socket</i>  </li>
</ul>
<p>In the file <i>podman.socket</i> the path of the listening Unix socket is defined by</p>

<pre>ListenStream=%t/podman/podman.sock
</pre>

<p>The path contains the systemd specifier <b>%t</b> which systemd expands to the value of the environment variable <b>XDG_RUNTIME_DIR</b> (see systemd specifiers in the <b><a href="/docs/linux/man/5-systemd-unit/">systemd.unit</a>(5)</b> man page).</p>

<p>In addition to the systemd user services, there is also a systemd system service <i>podman.service</i>. It runs rootful Podman and is accessed from the Unix socket <i>/run/podman/podman.sock</i>. See the systemd unit files</p>
<ul> <li><i>/usr/lib/systemd/system/podman.service</i></li> <li><i>/usr/lib/systemd/system/podman.socket</i>  </li>
</ul>
<p>The <b>podman system service</b> command does not support more than one listening socket for the API service.</p>

<p>Note: The default systemd unit files (system and user) change the log-level option to <i>info</i> from <i>error</i>. This change provides additional information on each API call.</p>
 <h3>Run the command directly</h3>
<p>To support running an API service without using a systemd service, the command also takes an optional endpoint argument for the API in URI form. For example, <i>unix:///tmp/foobar.sock</i> or <i>tcp://localhost:8080</i>. If no endpoint is provided, defaults is used. The default endpoint for a rootful service is <i>unix:///run/podman/podman.sock</i> and rootless is <i>unix://$XDG_RUNTIME_DIR/podman/podman.sock</i> (for example <i>unix:///run/user/1000/podman/podman.sock</i>)</p>
 <h3>Access the Unix socket from inside a container</h3>
<p>To access the API service inside a container: - mount the socket as a volume - run the container with <b>--security-opt label=disable</b></p>
 <h3>Security</h3>
<p>Please note that the API grants full access to all Podman functionality, and thus allows arbitrary code execution as the user running the API, with no ability to limit or audit this access. The API's security model is built upon access via a Unix socket with access restricted via standard file permissions, ensuring that only the user running the service will be able to access it. TLS can be used to secure this socket by requiring clients to present a certificate signed by a trusted certificate authority (&quot;CA&quot;), as well as to allow the client to verify the identity of the API. We <i>strongly</i> recommend against making the API socket available via the network (IE, bindings the service to a <i>tcp</i> URL) without enabling mutual TLS to authenticate the client. Even access via Localhost carries risks - anyone with access to the system will be able to access the API. If remote access is required, we instead recommend forwarding the API socket via SSH, and limiting access on the remote machine to the greatest extent possible. If a <i>tcp</i> URL must be used without TLS, using the <i>--cors</i> option is recommended to improve security.</p>
 <h2>OPTIONS</h2> <h3><b>--cors</b></h3>
<p>CORS headers to inject to the HTTP response. The default value is empty string which disables CORS headers.</p>
 <h3><b>--help</b>, <b>-h</b></h3>
<p>Print usage statement.</p>
 <h3><b>--time</b>, <b>-t</b></h3>
<p>The time until the session expires in <i>seconds</i>. The default is 5 seconds. A value of <b>0</b> means no timeout, therefore the session does not expire.</p>
 <h3><b>--tls-cert</b>=<i>path</i></h3>
<p>Path to a PEM file containing the TLS certificate to present to clients. <b>--tls-key</b> must also be provided.</p>
 <h3><b>--tls-client-ca</b>=<i>path</i></h3>
<p>Path to a PEM file containing the TLS certificate bundle to validate client connections against. Connections that present no certificate or a certificate not signed by one of these certificates will be rejected.</p>
 <h3><b>--tls-key</b>=<i>path</i></h3>
<p>Path to a PEM file containing the private key matching <b>--tls-cert</b>. <b>--tls-cert</b> must also be provided.</p>

<p>The default timeout can be changed via the <b>service_timeout=VALUE</b> field in containers.conf. See <b>containers.conf(5)</b> for more information.</p>
 <h2>EXAMPLES</h2>
<p>Start the user systemd socket for a rootless service.</p>

<pre>systemctl --user start podman.socket
</pre>

<p>Configure DOCKER_HOST environment variable to point to the Podman socket so that it can be used via Docker API tools like docker-compose.</p>

<pre>$ export DOCKER_HOST=unix://$XDG_RUNTIME_DIR/podman/podman.sock
$ docker-compose up
</pre>

<p>Configure the systemd socket to be automatically started after reboots, and run as the specified user.</p>

<pre>systemctl --user enable podman.socket
loginctl enable-linger &lt;USER&gt;
</pre>

<p>Start the systemd socket for the rootful service.</p>

<pre>sudo systemctl start podman.socket
</pre>

<p>Configure the socket to be automatically started after reboots.</p>

<pre>sudo systemctl enable podman.socket
</pre>

<p>It is possible to run the API without using systemd socket activation. In this case the API will not be available on demand because the command will stay terminated after the inactivity timeout has passed. Run an API with an inactivity timeout of 5 seconds without using socket activation.</p>

<pre>podman system service --time 5
</pre>

<p>The default socket was used as no URI argument was provided.</p>

<p>Run an API service with a custom socket path and no timeout:</p>

<pre>podman system service --time 0 unix:///var/run/mypodman.sock
</pre>

<p>This starts the API service listening on the custom socket <b>/var/run/mypodman.sock</b> with no inactivity timeout (runs indefinitely).</p>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-system-connection(1)</b>, <b>containers.conf(5)</b></p>
 <h2>HISTORY</h2>
<p>January 2020, Originally compiled by Brent Baude <b>&lt;bbaude@redhat.com&gt;</b> November 2020, Updated by Jhon Honce (jhonce at redhat dot com)</p>

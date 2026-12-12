---

title: "docker-latest(1)"
name: "docker-latest"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-latest/"
description: "docker – Docker image and container command line interface"
---

<p> docker &#8211; Docker image and container command line interface </p>
<h2>SYNOPSIS</h2>
<p> <code>docker</code> [OPTIONS] COMMAND [arg&#8230;] </p>
<p> <code>docker</code> daemon [&#8211;help|&#8230;] </p>
<p> <code>docker</code> [&#8211;help|-v|&#8211;version] </p>
<h2>DESCRIPTION</h2>
<p> is a client for interacting with the daemon (see <code><a href="/docs/linux/man/8-dockerd/">dockerd</a>(8)</code>) through the CLI. </p>
<p> The Docker CLI has over 30 commands. The commands are listed below and each has its own man page which explain usage and arguments. </p>
<p> To see the man page for a command run <code>man docker &lt;command&gt;</code>. </p>
<h2>OPTIONS</h2>
<p> <code>--help</code><br/>
&nbsp;&nbsp;Print usage statement </p>
<p> <code>--config</code>=&quot;&quot;<br/>
&nbsp;&nbsp;Specifies the location of the Docker client configuration files. The default is&nbsp;&#8216;~/.docker&#8217;. </p>
<p> <code>-D</code>, <code>--debug</code>=<i>true</i>|<i>false</i><br/>
&nbsp;&nbsp;Enable debug mode. Default is false. </p>
<p> <code>-H</code>, <code>--host</code>=[<i><a href="unix:///var/run/docker.sock">unix:///var/run/docker.sock</a></i>]: <a href="tcp://[host]:[port][path]">tcp://[host]:[port][path]</a> to bind or <a href="unix://[/path/to/socket]">unix://[/path/to/socket]</a> to use.<br/>
&nbsp;&nbsp;The socket(s)&nbsp;to bind to in daemon mode specified using one or more<br/>
&nbsp;&nbsp;<a href="tcp://host:port/path,">tcp://host:port/path,</a>&nbsp;<a href="unix:///path/to/socket,">unix:///path/to/socket,</a>&nbsp;fd://*&nbsp;or fd://socketfd.<br/>
&nbsp;&nbsp;If the tcp port is not specified, then it will default to either 2375 when<br/>
&nbsp;&nbsp;&#8211;tls is off, or 2376 when &#8211;tls is on, or &#8211;tlsverify is specified. </p>
<p> <code>-l</code>, <code>--log-level</code>=&quot;<i>debug</i>|<i>info</i>|<i>warn</i>|<i>error</i>|<i>fatal</i>&quot;<br/>
&nbsp;&nbsp;Set the logging level. Default is info. </p>
<p> <code>--tls</code>=<i>true</i>|<i>false</i><br/>
&nbsp;&nbsp;Use TLS;&nbsp;implied by &#8211;tlsverify. Default is false. </p>
<p> <code>--tlscacert</code>=<i>~/.docker/ca.pem</i><br/>
&nbsp;&nbsp;Trust certs signed only by this CA. </p>
<p> <code>--tlscert</code>=<i>~/.docker/cert.pem</i><br/>
&nbsp;&nbsp;Path to TLS certificate file. </p>
<p> <code>--tlskey</code>=<i>~/.docker/key.pem</i><br/>
&nbsp;&nbsp;Path to TLS key file. </p>
<p> <code>--tlsverify</code>=<i>true</i>|<i>false</i><br/>
&nbsp;&nbsp;Use TLS and verify the remote&nbsp;(daemon: verify client, client: verify daemon).<br/>
&nbsp;&nbsp;Default is false. </p>
<p> <code>-v</code>, <code>--version</code>=<i>true</i>|<i>false</i><br/>
&nbsp;&nbsp;Print version information and quit. Default is false. </p>
<h2>COMMANDS</h2>
<p> <code>attach</code><br/>
&nbsp;&nbsp;Attach to a running container<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-attach/">docker-attach</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>attach</code>&nbsp;command. </p>
<p> <code>build</code><br/>
&nbsp;&nbsp;Build an image from a Dockerfile<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-build/">docker-build</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>build</code>&nbsp;command. </p>
<p> <code>commit</code><br/>
&nbsp;&nbsp;Create a new image from a container&#8217;s changes<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-commit/">docker-commit</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>commit</code>&nbsp;command. </p>
<p> <code>cp</code><br/>
&nbsp;&nbsp;Copy files/folders between a container and the local filesystem<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-cp/">docker-cp</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>cp</code>&nbsp;command. </p>
<p> <code>create</code><br/>
&nbsp;&nbsp;Create a new container<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-create/">docker-create</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>create</code>&nbsp;command. </p>
<p> <code>diff</code><br/>
&nbsp;&nbsp;Inspect changes on a container&#8217;s filesystem<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-diff/">docker-diff</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>diff</code>&nbsp;command. </p>
<p> <code>events</code><br/>
&nbsp;&nbsp;Get real time events from the server<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-events/">docker-events</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>events</code>&nbsp;command. </p>
<p> <code>exec</code><br/>
&nbsp;&nbsp;Run a command in a running container<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-exec/">docker-exec</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>exec</code>&nbsp;command. </p>
<p> <code>export</code><br/>
&nbsp;&nbsp;Stream the contents of a container as a tar archive<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-export/">docker-export</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>export</code>&nbsp;command. </p>
<p> <code>history</code><br/>
&nbsp;&nbsp;Show the history of an image<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-history/">docker-history</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>history</code>&nbsp;command. </p>
<p> <code>images</code><br/>
&nbsp;&nbsp;List images<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-images/">docker-images</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>images</code>&nbsp;command. </p>
<p> <code>import</code><br/>
&nbsp;&nbsp;Create a new filesystem image from the contents of a tarball<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-import/">docker-import</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>import</code>&nbsp;command. </p>
<p> <code>info</code><br/>
&nbsp;&nbsp;Display system-wide information<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-info/">docker-info</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>info</code>&nbsp;command. </p>
<p> <code>inspect</code><br/>
&nbsp;&nbsp;Return low-level information on a container or image<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-inspect/">docker-inspect</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>inspect</code>&nbsp;command. </p>
<p> <code>kill</code><br/>
&nbsp;&nbsp;Kill a running container&nbsp;(which includes the wrapper process and everything inside it)<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-kill/">docker-kill</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>kill</code>&nbsp;command. </p>
<p> <code>load</code><br/>
&nbsp;&nbsp;Load an image from a tar archive<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-load/">docker-load</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>load</code>&nbsp;command. </p>
<p> <code>login</code><br/>
&nbsp;&nbsp;Log in to a Docker Registry<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-login/">docker-login</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>login</code>&nbsp;command. </p>
<p> <code>logout</code><br/>
&nbsp;&nbsp;Log the user out of a Docker Registry<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-logout/">docker-logout</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>logout</code>&nbsp;command. </p>
<p> <code>logs</code><br/>
&nbsp;&nbsp;Fetch the logs of a container<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-logs/">docker-logs</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>logs</code>&nbsp;command. </p>
<p> <code>pause</code><br/>
&nbsp;&nbsp;Pause all processes within a container<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-pause/">docker-pause</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>pause</code>&nbsp;command. </p>
<p> <code>port</code><br/>
&nbsp;&nbsp;Lookup the public-facing port which is NAT-ed to PRIVATE_PORT<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-port/">docker-port</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>port</code>&nbsp;command. </p>
<p> <code>ps</code><br/>
&nbsp;&nbsp;List containers<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-ps/">docker-ps</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>ps</code>&nbsp;command. </p>
<p> <code>pull</code><br/>
&nbsp;&nbsp;Pull an image or a repository from a Docker Registry<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-pull/">docker-pull</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>pull</code>&nbsp;command. </p>
<p> <code>push</code><br/>
&nbsp;&nbsp;Push an image or a repository to a Docker Registry<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-push/">docker-push</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>push</code>&nbsp;command. </p>
<p> <code>rename</code><br/>
&nbsp;&nbsp;Rename a container.<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-rename/">docker-rename</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>rename</code>&nbsp;command. </p>
<p> <code>restart</code><br/>
&nbsp;&nbsp;Restart a container<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-restart/">docker-restart</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>restart</code>&nbsp;command. </p>
<p> <code>rm</code><br/>
&nbsp;&nbsp;Remove one or more containers<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-rm/">docker-rm</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>rm</code>&nbsp;command. </p>
<p> <code>rmi</code><br/>
&nbsp;&nbsp;Remove one or more images<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-rmi/">docker-rmi</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>rmi</code>&nbsp;command. </p>
<p> <code>run</code><br/>
&nbsp;&nbsp;Run a command in a new container<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-run/">docker-run</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>run</code>&nbsp;command. </p>
<p> <code>save</code><br/>
&nbsp;&nbsp;Save an image to a tar archive<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-save/">docker-save</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>save</code>&nbsp;command. </p>
<p> <code>search</code><br/>
&nbsp;&nbsp;Search for an image in the Docker index<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-search/">docker-search</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>search</code>&nbsp;command. </p>
<p> <code>start</code><br/>
&nbsp;&nbsp;Start a container<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-start/">docker-start</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>start</code>&nbsp;command. </p>
<p> <code>stats</code><br/>
&nbsp;&nbsp;Display a live stream of one or more containers&#8217;&nbsp;resource usage statistics<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-stats/">docker-stats</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>stats</code>&nbsp;command. </p>
<p> <code>stop</code><br/>
&nbsp;&nbsp;Stop a container<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-stop/">docker-stop</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>stop</code>&nbsp;command. </p>
<p> <code>tag</code><br/>
&nbsp;&nbsp;Tag an image into a repository<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-tag/">docker-tag</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>tag</code>&nbsp;command. </p>
<p> <code>top</code><br/>
&nbsp;&nbsp;Lookup the running processes of a container<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-top/">docker-top</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>top</code>&nbsp;command. </p>
<p> <code>unpause</code><br/>
&nbsp;&nbsp;Unpause all processes within a container<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-unpause/">docker-unpause</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>unpause</code>&nbsp;command. </p>
<p> <code>version</code><br/>
&nbsp;&nbsp;Show the Docker version information<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-version/">docker-version</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>version</code>&nbsp;command. </p>
<p> <code>wait</code><br/>
&nbsp;&nbsp;Block until a container stops, then print its exit code<br/>
&nbsp;&nbsp;See&nbsp;<code><a href="/docs/linux/man/1-docker-wait/">docker-wait</a>(1)</code>&nbsp;for full documentation on the&nbsp;<code>wait</code>&nbsp;command. </p>
<h2>RUNTIME EXECUTION OPTIONS</h2>
<p> Use the <code>--exec-opt</code> flags to specify options to the execution driver. The following options are available: </p>
<h3>native.cgroupdriver</h3>
<p> Specifies the management of the container&#8217;s cgroups. You can specify cgroupfs or systemd. If you specify systemd and it is not available, the system errors out. </p>
<h3>Client</h3>
<p> For specific client examples please see the man page for the specific Docker command. For example: </p>
<dl>
<dd>
<pre>
man docker-run
</pre>
</dd></dl>
<h2>HISTORY</h2>
<p> April 2014, Originally compiled by William Henry (whenry at redhat dot com) based on docker.com source material and internal work. </p>

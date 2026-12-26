---

title: "docker(1)"
name: "docker"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker/"
description: "docker – Docker image and container command line interface"
---

<p>docker – Docker image and container command line interface</p>

 <h2>SYNOPSIS</h2>
<p>docker [OPTIONS] COMMAND [ARG...]</p><p>docker [--help|-v|--version]</p><h2>DESCRIPTION</h2>
<p><b>docker</b> is a client for interacting with the daemon (see <b><a href="/docs/linux/man/8-dockerd/">dockerd</a>(8)</b>) through the CLI.</p>

<p>The Docker CLI has over 30 commands. The commands are listed below and each has its own man page which explains usage and arguments.</p>

<p>To see the man page for a command run <b>man docker </b>.</p>

 <h2>OPTIONS</h2>
<p><b>--help</b> <br/> Print usage statement</p>

<p><b>--config</b>=&quot;&quot; <br/> Specifies the location of the Docker client configuration files. The default is '~/.docker'.</p>

<p><b>-D</b>, <b>--debug</b>=<i>true</i>|<i>false</i> <br/> Enable debug mode. Default is false.</p>

<p><b>-H</b>, <b>--host</b>=[<i>unix:///var/run/docker.sock</i>]: tcp://[host]:[port][path] to bind or unix://[/path/to/socket] to use. <br/> The socket(s) to bind to in daemon mode specified using one or more <br/> tcp://host:port/path, unix:///path/to/socket, fd://* or fd://socketfd. <br/> If the tcp port is not specified, then it will default to either <b>2375</b> when <br/> <b>--tls</b> is off, or <b>2376</b> when <b>--tls</b> is on, or <b>--tlsverify</b> is specified.</p>

<p><b>-l</b>, <b>--log-level</b>=&quot;<i>debug</i>|<i>info</i>|<i>warn</i>|<i>error</i>|<i>fatal</i>&quot; <br/> Set the logging level. Default is <b>info</b>.</p>

<p><b>--tls</b>=<i>true</i>|<i>false</i> <br/> Use TLS; implied by --tlsverify. Default is false.</p>

<p><b>--tlscacert</b>=<i>~/.docker/ca.pem</i> <br/> Trust certs signed only by this CA.</p>

<p><b>--tlscert</b>=<i>~/.docker/cert.pem</i> <br/> Path to TLS certificate file.</p>

<p><b>--tlskey</b>=<i>~/.docker/key.pem</i> <br/> Path to TLS key file.</p>

<p><b>--tlsverify</b>=<i>true</i>|<i>false</i> <br/> Use TLS and verify the remote (daemon: verify client, client: verify daemon). <br/> Default is false.</p>

<p><b>-v</b>, <b>--version</b>=<i>true</i>|<i>false</i> <br/> Print version information and quit. Default is false.</p>

 <h2>COMMANDS</h2>
<p>Use &quot;docker help&quot; or &quot;docker --help&quot; to get an overview of available commands.</p>

 <h2>EXAMPLES</h2>
<p>For specific client examples see the man page for the specific Docker command. For example:</p>

<pre>man docker-run
</pre>

 <h2>HISTORY</h2>
<p>April 2014, Originally compiled by William Henry (whenry at redhat dot com) based on docker.com source material and internal work.</p>

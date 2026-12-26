---
title: "docker-config-json(5)"
name: "docker-config-json"
section: "5"
letter: "d"
url: "/docs/linux/man/5-docker-config-json/"
description: "HOME/.docker/config.json – Default Docker configuration file"
---

<p>HOME/.docker/config.json – Default Docker configuration file</p>

 <h2>INTRODUCTION</h2>
<p>By default, the Docker command line stores its configuration files in a directory called <b>.docker</b> within your <b>$HOME</b> directory. Docker manages most of the files in the configuration directory and you should not modify them. However, you <i>can modify</i> the <b>config.json</b> file to control certain aspects of how the <b>docker</b> command behaves.</p>

<p>Currently, you can modify the <b>docker</b> command behavior using environment variables or command-line options. You can also use options within <b>config.json</b> to modify some of the same behavior. When using these mechanisms, you must keep in mind the order of precedence among them. Command line options override environment variables and environment variables override properties you specify in a <b>config.json</b> file.</p>

<p>The <b>config.json</b> file stores a JSON encoding of several properties:</p>
<ul> <li>The <b>HttpHeaders</b> property specifies a set of headers to include in all messages sent from the Docker client to the daemon. Docker does not try to interpret or understand these header; it simply puts them into the messages. Docker does not allow these headers to change any headers it sets for itself.</li> <li>The <b>psFormat</b> property specifies the default format for <b>docker ps</b> output. When the <b>--format</b> flag is not provided with the <b>docker ps</b> command, Docker's client uses this property. If this property is not set, the client falls back to the default table format. For a list of supported formatting directives, see <b><a href="/docs/linux/man/1-docker-ps/">docker-ps</a>(1)</b>.</li> <li>The <b>detachKeys</b> property specifies the default key sequence which detaches the container. When the <b>--detach-keys</b> flag is not provide with the <b>docker attach</b>, <b>docker exec</b>, <b>docker run</b> or <b>docker</b> <b>start</b>, Docker's client uses this property. If this property is not set, the client falls back to the default sequence <b>ctrl-p,ctrl-q</b>.</li> <li>The <b>imagesFormat</b> property specifies the default format for <b>docker images</b> output. When the <b>--format</b> flag is not provided with the <b>docker images</b> command, Docker's client uses this property. If this property is not set, the client falls back to the default table format. For a list of supported formatting directives, see <b><a href="/docs/linux/man/1-docker-images/">docker-images</a>(1)</b>.  </li>
</ul>
<p>You can specify a different location for the configuration files via the <b>DOCKER_CONFIG</b> environment variable or the <b>--config</b> command line option. If both are specified, then the <b>--config</b> option overrides the <b>DOCKER_CONFIG</b> environment variable:</p>

<pre>docker --config ~/testconfigs/ ps
</pre>

<p>This command instructs Docker to use the configuration files in the <b>~/testconfigs/</b> directory when running the <b>ps</b> command.</p>
 <h2>Examples</h2>
<p>Following is a sample <b>config.json</b> file:</p>

<pre>{
  &quot;HttpHeaders&quot;: {
    &quot;MyHeader&quot;: &quot;MyValue&quot;
  },
  &quot;psFormat&quot;: &quot;table {{.ID}}\\t{{.Image}}\\t{{.Command}}\\t{{.Labels}}&quot;,
  &quot;imagesFormat&quot;: &quot;table {{.ID}}\\t{{.Repository}}\\t{{.Tag}}\\t{{.CreatedAt}}&quot;,
  &quot;detachKeys&quot;: &quot;ctrl-e,e&quot;
}
</pre>

 <h2>HISTORY</h2>
<p>January 2016, created by Moxiegirl mary@docker.com ⟨mailto:mary@docker.com⟩</p>

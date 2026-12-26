---

title: "docker-login(1)"
name: "docker-login"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docker-login/"
description: "docker-login – Authenticate to a registry"
---

<p>docker-login – Authenticate to a registry</p>

 <h2>SYNOPSIS</h2>
<pre><code>docker login [OPTIONS] [SERVER]</code></pre><h2>DESCRIPTION</h2>
<p>Log in to a Docker Registry located on the specified <b>SERVER</b>. You can specify a URL or a <b>hostname</b> for the <b>SERVER</b> value. If you do not specify a <b>SERVER</b>, the command uses Docker's public registry located at <b>https://registry-1.docker.io/</b> by default. To get a username/password for Docker's public registry, create an account on Docker Hub.</p>

<p><b>docker login</b> requires user to use <b>sudo</b> or be <b>root</b>, except when:</p>
<dl> 
<dt> 1.</dt> 
<dd>connecting to a remote daemon, such as a <b>docker-machine</b> provisioned <b>docker engine</b>.</dd> 
<dt> 2.</dt> 
<dd>user is added to the <b>docker</b> group. This will impact the security of your system; the <b>docker</b> group is <b>root</b> equivalent. See Docker Daemon Attack Surface ⟨https://docs.docker.com/engine/security/#docker-daemon-attack-surface⟩ for details.  </dd>
</dl>
<p>You can log into any public or private repository for which you have credentials. When you log in, the command stores encoded credentials in <b>$HOME/.docker/config.json</b> on Linux or <b>%USERPROFILE%/.docker/config.json</b> on Windows.</p>

  <h2>Login to a registry on your localhost</h2>
<pre># docker login localhost:8080
</pre>

 <h2>See also</h2>
<p><b><a href="/docs/linux/man/1-docker-logout/">docker-logout</a>(1)</b> to log out from a registry.</p>

 <h2>OPTIONS</h2>
<p><b>-p</b>, <b>--password</b>=&quot;&quot; 	Password or Personal Access Token (PAT), or &quot;-&quot; to read from stdin</p>

<p><b>--password-stdin</b>[=false] 	Take the Password or Personal Access Token (PAT) from stdin</p>

<p><b>-u</b>, <b>--username</b>=&quot;&quot; 	Username</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-docker/">docker</a>(1)</b></p>

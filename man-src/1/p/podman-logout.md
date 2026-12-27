---
title: "podman-logout(1)"
name: "podman-logout"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-logout/"
description: "podman-logout – Log out of a container registry"
---

<p>podman-logout – Log out of a container registry</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman logout [options] registry</code></pre><h2>DESCRIPTION</h2>
<p><b>podman logout</b> logs out of a specified registry server by deleting the cached credentials stored in the <b>auth.json</b> file. If the registry is not specified, the first registry under [registries.search] from registries.conf is used. The path of the authentication file can be overridden by the user by setting the <b>authfile</b> flag. The default path used is <b>${XDG_RUNTIME_DIR}/containers/auth.json</b>. For more details about format and configurations of the auth,json file, see containers-auth.json(5) All the cached credentials can be removed by setting the <b>all</b> flag.</p>

<p><b>podman [GLOBAL OPTIONS]</b></p>

<p><b>podman logout [GLOBAL OPTIONS]</b></p>

<p><b>podman logout [OPTIONS] REGISTRY [GLOBAL OPTIONS]</b></p>
 <h2>OPTIONS</h2> <h3><b>--all</b>, <b>-a</b></h3>
<p>Remove the cached credentials for all registries in the auth file</p>
 <h3><b>--authfile</b>=<i>path</i></h3>
<p>Path of the authentication file. Default is <b>${XDG_RUNTIME_DIR}/containers/auth.json</b> on Linux, and <b>$HOME/.config/containers/auth.json</b> on Windows/macOS. The file is created by <b>podman login</b>. If the authorization state is not found there, <b>$HOME/.docker/config.json</b> is checked, which is set using <b>docker login</b>.</p>

<p>Note: There is also the option to override the default path of the authentication file by setting the <b>REGISTRY_AUTH_FILE</b> environment variable. This can be done with <b>export REGISTRY_AUTH_FILE=</b><i>path</i><b></b><i>.</i></p>
 <h3><b>--compat-auth-file</b>=<i>path</i></h3>
<p>Instead of updating the default credentials file, update the one at <i>path</i>, and use a Docker-compatible format.</p>
 <h3><b>--help</b>, <b>-h</b></h3>
<p>Print usage statement</p>
 <h2>EXAMPLES</h2>
<p>Remove login credentials for the docker.io registry from the authentication file:</p>

<pre>$ podman logout docker.io
</pre>

<p>Remove login credentials for the docker.io registry from the authdir/myauths.json file:</p>

<pre>$ podman logout --authfile authdir/myauths.json docker.io
</pre>

<p>Remove login credentials for all registries:</p>

<pre>$ podman logout --all
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-login(1)</b>, <b>containers-auth.json(5)</b></p>
 <h2>HISTORY</h2>
<p>August 2017, Originally compiled by Urvashi Mohnani umohnani@redhat.com ⟨mailto:umohnani@redhat.com⟩</p>

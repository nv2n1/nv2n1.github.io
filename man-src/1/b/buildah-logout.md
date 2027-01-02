---
title: "buildah-logout(1)"
name: "buildah-logout"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildah-logout/"
description: "buildah-logout – Logout of a container registry"
---

<p>buildah-logout – Logout of a container registry</p>
 <h2>SYNOPSIS</h2>
<pre><code>buildah logout [options] registry</code></pre><h2>DESCRIPTION</h2>
<p><b>buildah logout</b> logs out of a specified registry server by deleting the cached credentials stored in the <b>auth.json</b> file. The path of the authentication file can be overridden by the user by setting the <b>authfile</b> flag. The default path used is <b>${XDG_RUNTIME_DIR}/containers/auth.json</b>. See <a href="/docs/linux/man/5-containers-auth-json/">containers-auth.json</a>(5) for more information. All the cached credentials can be removed by setting the <b>all</b> flag.</p>

<p><b>buildah [GLOBAL OPTIONS]</b></p>

<p><b>buildah logout [GLOBAL OPTIONS]</b></p>

<p><b>buildah logout [OPTIONS] REGISTRY [GLOBAL OPTIONS]</b></p>
 <h2>OPTIONS</h2>
<p><b>--all</b>, <b>-a</b></p>

<p>Remove the cached credentials for all registries in the auth file</p>

<p><b>--authfile</b></p>

<p>Path of the authentication file. Default is ${XDG_RUNTIME_DIR}/containers/auth.json. See <a href="/docs/linux/man/5-containers-auth-json/">containers-auth.json</a>(5) for more information.</p>

<p>Note: You can also override the default path of the authentication file by setting the REGISTRY_AUTH_FILE environment variable. <b>export REGISTRY_AUTH_FILE=path</b></p>

<p><b>--compat-auth-file</b>=<i>path</i></p>

<p>Instead of updating the default credentials file, update the one at <i>path</i>, and use a Docker-compatible format.</p>

<p><b>--help</b>, <b>-h</b></p>

<p>Print usage statement</p>
 <h2>EXAMPLES</h2>
<pre>$ buildah logout quay.io
Removed login credentials for quay.io
</pre>

<pre>$ buildah logout --authfile authdir/myauths.json quay.io
Removed login credentials for quay.io
</pre>

<pre>$ buildah logout --all
Remove login credentials for all registries
</pre>
 <h2>SEE ALSO</h2>
<p>buildah(1), buildah-login(1), <a href="/docs/linux/man/5-containers-auth-json/">containers-auth.json</a>(5)</p>

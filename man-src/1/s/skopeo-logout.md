---
title: "skopeo-logout(1)"
name: "skopeo-logout"
section: "1"
letter: "s"
url: "/docs/linux/man/1-skopeo-logout/"
description: "skopeo-logout – Logout of a container registry."
---

<p>skopeo-logout – Logout of a container registry.</p>
 <h2>SYNOPSIS</h2>
<pre><code>skopeo logout [options] registry</code></pre><h2>DESCRIPTION</h2>
<p><b>skopeo logout</b> logs out of a specified registry server by deleting the cached credentials stored in the <b>auth.json</b> file. The path of the credentials file can be overridden by the user by setting the <b>authfile</b> flag. All the cached credentials can be removed by setting the <b>all</b> flag.</p>
 <h2>OPTIONS</h2>
<p>See also <a href="/docs/linux/man/1-skopeo/">skopeo</a>(1) for options placed before the subcommand name.</p>

<p><b>--authfile</b>=<i>path</i></p>

<p>Path of the managed registry credentials file. On Linux, the default is ${XDG_RUNTIME_DIR}/containers/auth.json. See <b><a href="/docs/linux/man/5-containers-auth-json/">containers-auth.json</a></b>(5) for more details about the default on other platforms.</p>

<p>The default value of this option is read from the <b>REGISTRY\_AUTH\_FILE</b> environment variable.</p>

<p><b>--compat-auth-file</b>=<i>path</i></p>

<p>Instead of updating the default credentials file, update the one at <i>path</i>, and use a Docker-compatible format.</p>

<p><b>--all</b>, <b>-a</b></p>

<p>Remove the cached credentials for all registries in the auth file</p>

<p><b>--help</b>, <b>-h</b></p>

<p>Print usage statement</p>

<p><b>--tls-verify</b>=<i>bool</i></p>

<p>Require HTTPS and verify certificates when talking to the container registry or daemon. Default to registry.conf setting.</p>
 <h2>EXAMPLES</h2>
<pre>$ skopeo logout docker.io
Remove login credentials for docker.io
</pre>

<pre>$ skopeo logout --authfile authdir/myauths.json docker.io
Remove login credentials for docker.io
</pre>

<pre>$ skopeo logout --all
Remove login credentials for all registries
</pre>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-skopeo/">skopeo</a>(1), skopeo-login(1), <a href="/docs/linux/man/5-containers-auth-json/">containers-auth.json</a>(5)</p>
 <h2>HISTORY</h2>
<p>May 2020, Originally compiled by Qi Wang qiwan@redhat.com ⟨mailto:qiwan@redhat.com⟩</p>

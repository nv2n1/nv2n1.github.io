---
title: "skopeo-login(1)"
name: "skopeo-login"
section: "1"
letter: "s"
url: "/docs/linux/man/1-skopeo-login/"
description: "skopeo-login – Login to a container registry."
---

<p>skopeo-login – Login to a container registry.</p>
 <h2>SYNOPSIS</h2>
<pre><code>skopeo login [options] registry</code></pre><h2>DESCRIPTION</h2>
<p><b>skopeo login</b> logs into a specified registry server with the correct username and password. <b>skopeo login</b> reads in the username and password from STDIN. The username and password can also be set using the <b>username</b> and <b>password</b> flags. The path of the credentials file can be specified by the user by setting the <b>authfile</b> flag.</p>
 <h2>OPTIONS</h2>
<p>See also <a href="/docs/linux/man/1-skopeo/">skopeo</a>(1) for options placed before the subcommand name.</p>

<p><b>--password</b>, <b>-p</b>=<i>password</i></p>

<p>Password for registry</p>

<p><b>--password-stdin</b></p>

<p>Take the password from stdin</p>

<p><b>--username</b>, <b>-u</b>=<i>username</i></p>

<p>Username for registry</p>

<p><b>--authfile</b>=<i>path</i></p>

<p>Path of the managed registry credentials file. On Linux, the default is ${XDG_RUNTIME_DIR}/containers/auth.json. See <b><a href="/docs/linux/man/5-containers-auth-json/">containers-auth.json</a></b>(5) for more details about the default on other platforms.</p>

<p>The default value of this option is read from the <b>REGISTRY\_AUTH\_FILE</b> environment variable.</p>

<p><b>--compat-auth-file</b>=<i>path</i></p>

<p>Instead of updating the default credentials file, update the one at <i>path</i>, and use a Docker-compatible format.</p>

<p><b>--get-login</b></p>

<p>Return the logged-in user for the registry. Return error if no login is found.</p>

<p><b>--cert-dir</b>=<i>path</i></p>

<p>Use certificates at <i>path</i> (*.crt, *.cert, *.key) to connect to the registry. Default certificates directory is <i>/etc/containers/certs.d</i>.</p>

<p><b>--help</b>, <b>-h</b></p>

<p>Print usage statement</p>

<p><b>--tls-verify</b>=<i>bool</i></p>

<p>Require HTTPS and verify certificates when talking to the container registry or daemon. Default to registry.conf setting.</p>

<p><b>--verbose</b>, <b>-v</b></p>

<p>Write more detailed information to stdout</p>
 <h2>EXAMPLES</h2>
<pre>$ skopeo login docker.io
Username: testuser
Password:
Login Succeeded!
</pre>

<pre>$ skopeo login -u testuser -p testpassword localhost:5000
Login Succeeded!
</pre>

<pre>$ skopeo login --authfile authdir/myauths.json docker.io
Username: testuser
Password:
Login Succeeded!
</pre>

<pre>$ skopeo login --tls-verify=false -u test -p test localhost:5000
Login Succeeded!
</pre>

<pre>$ skopeo login --cert-dir /etc/containers/certs.d/ -u foo -p bar localhost:5000
Login Succeeded!
</pre>

<pre>$ skopeo login -u testuser  --password-stdin &lt; testpassword.txt docker.io
Login Succeeded!
</pre>

<pre>$ echo $testpassword | skopeo login -u testuser --password-stdin docker.io
Login Succeeded!
</pre>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-skopeo/">skopeo</a>(1), skopeo-logout(1), <a href="/docs/linux/man/5-containers-auth-json/">containers-auth.json</a>(5), <a href="/docs/linux/man/5-containers-registries-conf/">containers-registries.conf</a>(5), containers-certs.d.5.md</p>
 <h2>HISTORY</h2>
<p>May 2020, Originally compiled by Qi Wang qiwan@redhat.com ⟨mailto:qiwan@redhat.com⟩</p>

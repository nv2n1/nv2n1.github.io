---
title: "buildah-login(1)"
name: "buildah-login"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildah-login/"
description: "buildah-login – Login to a container registry"
---

<p>buildah-login – Login to a container registry</p>
 <h2>SYNOPSIS</h2>
<pre><code>buildah login [options] registry</code></pre><h2>DESCRIPTION</h2>
<p><b>buildah login</b> logs into a specified registry server with the correct username and password. <b>buildah login</b> reads in the username and password from STDIN. The username and password can also be set using the <b>username</b> and <b>password</b> flags. The path of the authentication file can be specified by the user by setting the <b>authfile</b> flag. The default path used is <b>${XDG_RUNTIME_DIR}/containers/auth.json</b>. If XDG_RUNTIME_DIR is not set, the default is /run/user/$UID/containers/auth.json.</p>

<p><b>buildah [GLOBAL OPTIONS]</b></p>

<p><b>buildah login [GLOBAL OPTIONS]</b></p>

<p><b>buildah login [OPTIONS] REGISTRY [GLOBAL OPTIONS]</b></p>
 <h2>OPTIONS</h2>
<p><b>--authfile</b></p>

<p>Path of the authentication file. Default is ${XDG_RUNTIME_DIR}/containers/auth.json. See <a href="/docs/linux/man/5-containers-auth-json/">containers-auth.json</a>(5) for more information. This file is created using <b>buildah login</b>.</p>

<p>Note: You can also override the default path of the authentication file by setting the REGISTRY_AUTH_FILE environment variable. <b>export REGISTRY_AUTH_FILE=path</b></p>

<p><b>--cert-dir</b> <i>path</i></p>

<p>Use certificates at <i>path</i> (*.crt, *.cert, *.key) to connect to the registry. The default certificates directory is <i>/etc/containers/certs.d</i>.</p>

<p><b>--compat-auth-file</b>=<i>path</i></p>

<p>Instead of updating the default credentials file, update the one at <i>path</i>, and use a Docker-compatible format.</p>

<p><b>--get-login</b></p>

<p>Return the logged-in user for the registry. Return error if no login is found.</p>

<p><b>--help</b>, <b>-h</b></p>

<p>Print usage statement</p>

<p><b>--password</b>, <b>-p</b></p>

<p>Password for registry</p>

<p><b>--password-stdin</b></p>

<p>Take the password from stdin</p>

<p><b>--tls-verify</b></p>

<p>Require HTTPS and verification of certificates when talking to container registries (default: true). If explicitly set to true, then TLS verification will be used. If set to false, then TLS verification will not be used. If not specified, TLS verification will be used unless the target registry is listed as an insecure registry in registries.conf. TLS verification cannot be used when talking to an insecure registry.</p>

<p><b>--username</b>, <b>-u</b></p>

<p>Username for registry</p>

<p><b>--verbose</b>, <b>-v</b></p>

<p>print detailed information about credential store</p>
 <h2>EXAMPLES</h2>
<pre>$ buildah login quay.io
Username: qiwanredhat
Password:
Login Succeeded!
</pre>

<pre>$ buildah login -u testuser -p testpassword localhost:5000
Login Succeeded!
</pre>

<pre>$ buildah login --authfile ./auth.json quay.io
Username: qiwanredhat
Password:
Login Succeeded!
</pre>

<pre>$ buildah login --tls-verify=false -u test -p test localhost:5000
Login Succeeded!
</pre>

<pre>$ buildah login --cert-dir /etc/containers/certs.d/ -u foo -p bar localhost:5000
Login Succeeded!
</pre>

<pre>$ buildah login -u testuser  --password-stdin &lt; pw.txt quay.io
Login Succeeded!
</pre>

<pre>$ echo $testpassword | buildah login -u testuser --password-stdin quay.io
Login Succeeded!
</pre>
 <h2>SEE ALSO</h2>
<p>buildah(1), buildah-logout(1), <a href="/docs/linux/man/5-containers-auth-json/">containers-auth.json</a>(5)</p>

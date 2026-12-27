---
title: "podman-login(1)"
name: "podman-login"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-login/"
description: "podman-login – Log in to a container registry"
---

<p>podman-login – Log in to a container registry</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman login [options] [registry]</code></pre><h2>DESCRIPTION</h2>
<p><b>podman login</b> logs into a specified registry server with the correct username and password. If the registry is not specified, the first registry under [registries.search] from registries.conf is used. <b>podman login</b> reads in the username and password from STDIN. The username and password can also be set using the <b>username</b> and <b>password</b> flags. The path of the authentication file can be specified by the user by setting the <b>authfile</b> flag. The default path for reading and writing credentials is <b>${XDG_RUNTIME_DIR}/containers/auth.json</b>. Podman uses existing credentials if the user does not pass in a username. Podman first searches for the username and password in the <b>${XDG_RUNTIME_DIR}/containers/auth.json</b>, if they are not valid, Podman then uses any existing credentials found in <b>$HOME/.docker/config.json</b>. If those credentials are not present, Podman creates <b>${XDG_RUNTIME_DIR}/containers/auth.json</b> (if the file does not exist) and then stores the username and password from STDIN as a base64 encoded string in it. For more details about format and configurations of the auth.json file, see containers-auth.json(5)</p>

<p><b>podman [GLOBAL OPTIONS]</b></p>

<p><b>podman login [GLOBAL OPTIONS]</b></p>

<p><b>podman login [OPTIONS] [REGISTRY] [GLOBAL OPTIONS]</b></p>
 <h2>OPTIONS</h2> <h3><b>--authfile</b>=<i>path</i></h3>
<p>Path of the authentication file. Default is <b>${XDG_RUNTIME_DIR}/containers/auth.json</b> on Linux, and <b>$HOME/.config/containers/auth.json</b> on Windows/macOS. The file is created by <b>podman login</b>. If the authorization state is not found there, <b>$HOME/.docker/config.json</b> is checked, which is set using <b>docker login</b>.</p>

<p>Note: There is also the option to override the default path of the authentication file by setting the <b>REGISTRY_AUTH_FILE</b> environment variable. This can be done with <b>export REGISTRY_AUTH_FILE=</b><i>path</i><b></b><i>.</i></p>
 <h3><b>--cert-dir</b>=<i>path</i></h3>
<p>Use certificates at <i>path</i> (*.crt, *.cert, *.key) to connect to the registry. (Default: /etc/containers/certs.d) For details, see <b>containers-certs.d(5)</b>. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--compat-auth-file</b>=<i>path</i></h3>
<p>Instead of updating the default credentials file, update the one at <i>path</i>, and use a Docker-compatible format.</p>
 <h3><b>--get-login</b></h3>
<p>Return the logged-in user for the registry. Return error if no login is found.</p>
 <h3><b>--help</b>, <b>-h</b></h3>
<p>Print usage statement</p>
 <h3><b>--password</b>, <b>-p</b>=<i>password</i></h3>
<p>Password for registry</p>
 <h3><b>--password-stdin</b></h3>
<p>Take the password from stdin</p>
 <h3><b>--secret</b>=<i>name</i></h3>
<p>Read the password for the registry from the podman secret <b>name</b>. If --username is not specified --username=<b>name</b> is used.</p>
 <h3><b>--tls-verify</b></h3>
<p>Require HTTPS and verify certificates when contacting registries (default: <b>true</b>). If explicitly set to <b>true</b>, TLS verification is used. If set to <b>false</b>, TLS verification is not used. If not specified, TLS verification is used unless the target registry is listed as an insecure registry in <b>containers-registries.conf(5)</b></p>
 <h3><b>--username</b>, <b>-u</b>=<i>username</i></h3>
<p>Username for registry</p>
 <h3><b>--verbose</b>, <b>-v</b></h3>
<p>print detailed information about credential store</p>
 <h2>EXAMPLES</h2>
<p>Add login credentials for specified registry to default authentication file; note that unlike the <b>docker</b> default, the default credentials are under <b>$XDG_RUNTIME_DIR</b> which is a subdirectory of <b>/run</b> (an emphemeral directory) and hence do not persist across reboot.</p>

<pre>$ podman login quay.io
Username: umohnani
Password:
Login Succeeded!
</pre>

<p>To explicitly preserve credentials across reboot, you will need to specify the default persistent path:</p>

<pre>$ podman login --authfile ~/.config/containers/auth.json quay.io
Username: umohnani
Password:
Login Succeeded!
</pre>

<p>Add login credentials using specified username and password for local registry to default authentication file.</p>

<pre>$ podman login -u testuser -p testpassword localhost:5000
Login Succeeded!
</pre>

<p>Add login credentials for alternate authfile path for the specified registry.</p>

<pre>$ podman login --authfile authdir/myauths.json quay.io
Username: umohnani
Password:
Login Succeeded!
</pre>

<p>Add login credentials using a Podman secret for the password.</p>

<pre>$ echo -n MySecret! | podman secret create secretname -
a0ad54df3c97cf89d5ca6193c
$ podman login --secret secretname -u testuser quay.io
Login Succeeded!
</pre>

<p>Add login credentials for user test with password test to localhost:5000 registry disabling tls verification requirement.</p>

<pre>$ podman login --tls-verify=false -u test -p test localhost:5000
Login Succeeded!
</pre>

<p>Add login credentials for user foo with password bar to localhost:5000 registry using the certificate directory /etc/containers/certs.d.</p>

<pre>$ podman login --cert-dir /etc/containers/certs.d/ -u foo -p bar localhost:5000
Login Succeeded!
</pre>

<p>Add login credentials for specified registries to default authentication file for given user with password information provided via stdin from a file on disk.</p>

<pre>$ podman login -u testuser  --password-stdin &lt; testpassword.txt docker.io
Login Succeeded!
</pre>

<p>Add login credentials for specified registry to default authentication file for given user with password information provided via stdin from a pipe.</p>

<pre>$ echo $testpassword | podman login -u testuser --password-stdin quay.io
Login Succeeded!
</pre>

<p>Add login credentials for specified registry to default authentication file in verbose mode.</p>

<pre>$ podman login quay.io --verbose
Username: myusername
Password:
Used: /run/user/1000/containers/auth.json
Login Succeeded!
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-logout(1)</b>, <b>containers-auth.json(5)</b>, <b>containers-certs.d(5)</b>, <b>containers-registries.conf(5)</b>, <b>podman-secret(1)</b>, <b>podman-secret-create(1)</b></p>
 <h2>HISTORY</h2>
<p>August 2017, Originally compiled by Urvashi Mohnani umohnani@redhat.com ⟨mailto:umohnani@redhat.com⟩</p>

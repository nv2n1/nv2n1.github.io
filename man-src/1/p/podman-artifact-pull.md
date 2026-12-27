---
title: "podman-artifact-pull(1)"
name: "podman-artifact-pull"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-artifact-pull/"
description: "podman-artifact-pull – Pulls an artifact from a registry and stores it locally"
---

<p>podman-artifact-pull – Pulls an artifact from a registry and stores it locally</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman artifact pull [options] source</code></pre><h2>DESCRIPTION</h2>
<p>podman artifact pull copies an artifact from a registry onto the local machine.</p>
 <h2>SOURCE</h2>
<p>SOURCE is the location from which the artifact image is obtained.</p>

<pre># Pull from a registry
$ podman artifact pull quay.io/foobar/artifact:special
</pre>
 <h2>OPTIONS</h2> <h3><b>--authfile</b>=<i>path</i></h3>
<p>Path of the authentication file. Default is <b>${XDG_RUNTIME_DIR}/containers/auth.json</b> on Linux, and <b>$HOME/.config/containers/auth.json</b> on Windows/macOS. The file is created by <b>podman login</b>. If the authorization state is not found there, <b>$HOME/.docker/config.json</b> is checked, which is set using <b>docker login</b>.</p>

<p>Note: There is also the option to override the default path of the authentication file by setting the <b>REGISTRY_AUTH_FILE</b> environment variable. This can be done with <b>export REGISTRY_AUTH_FILE=</b><i>path</i><b></b><i>.</i></p>
 <h3><b>--cert-dir</b>=<i>path</i></h3>
<p>Use certificates at <i>path</i> (*.crt, *.cert, *.key) to connect to the registry. (Default: /etc/containers/certs.d) For details, see <b>containers-certs.d(5)</b>. (This option is not available with the remote Podman client, including Mac and Windows (excluding WSL2) machines)</p>
 <h3><b>--creds</b>=<i>[username[:password]]</i></h3>
<p>The [username[:password]] to use to authenticate with the registry, if required. If one or both values are not supplied, a command line prompt appears and the value can be entered. The password is entered without echo.</p>

<p>Note that the specified credentials are only used to authenticate against target registries. They are not used for mirrors or when the registry gets rewritten (see <b>containers-registries.conf(5)</b>); to authenticate against those consider using a <b>containers-auth.json(5)</b> file.</p>
 <h3><b>--decryption-key</b>=<i>key[:passphrase]</i></h3>
<p>The [key[:passphrase]] to be used for decryption of images. Key can point to keys and/or certificates. Decryption is tried with all keys. If the key is protected by a passphrase, it is required to be passed in the argument and omitted otherwise.</p>
 <h3><b>--help</b>, <b>-h</b></h3>
<p>Print the usage statement.</p>
 <h3><b>--quiet</b>, <b>-q</b></h3>
<p>Suppress output information when pulling images</p>
 <h3><b>--retry</b>=<i>attempts</i></h3>
<p>Number of times to retry pulling or pushing images between the registry and local storage in case of failure. Default is <b>3</b>.</p>
 <h3><b>--retry-delay</b>=<i>duration</i></h3>
<p>Duration of delay between retry attempts when pulling or pushing images between the registry and local storage in case of failure. The default is to start at two seconds and then exponentially back off. The delay is used when this value is set, and no exponential back off occurs.</p>
 <h3><b>--tls-verify</b></h3>
<p>Require HTTPS and verify certificates when contacting registries (default: <b>true</b>). If explicitly set to <b>true</b>, TLS verification is used. If set to <b>false</b>, TLS verification is not used. If not specified, TLS verification is used unless the target registry is listed as an insecure registry in <b>containers-registries.conf(5)</b></p>
  <h2>EXAMPLES</h2>
<p>Pull an artifact from a registry</p>

<pre>podman artifact pull quay.io/baude/artifact:josey
Getting image source signatures
Copying blob e741c35a27bb done   |
Copying config 44136fa355 done   |
Writing manifest to image destination
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-artifact(1)</b>, <b>podman-login(1)</b>, <b>containers-certs.d(5)</b></p>
 <h3>Troubleshooting</h3>
<p>See podman-troubleshooting(7) for solutions to common issues.</p>
 <h2>HISTORY</h2>
<p>Jan 2025, Originally compiled by Brent Baude bbaude@redhat.com ⟨mailto:bbaude@redhat.com⟩</p>

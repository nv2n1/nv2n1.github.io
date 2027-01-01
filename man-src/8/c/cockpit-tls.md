---
title: "cockpit-tls(8)"
name: "cockpit-tls"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cockpit-tls/"
description: "cockpit-tls – TLS proxy for Cockpit web service"
---

<p>cockpit-tls – TLS proxy for Cockpit web service</p> <h2>SYNOPSIS</h2>
<pre><code>cockpit-tls [--help] [--port PORT] [--no-tls] [--idle-timeout SECONDS]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cockpit-tls</b> program is a TLS terminating HTTP proxy for <b><a href="/docs/linux/man/8-cockpit-ws/">cockpit-ws</a></b>(8). It manages a set of isolated cockpit-ws instances, one per TLS client certificate, plus one for TLS without a client certificate, and one for unencrypted HTTP. With that, one session cannot tamper with another one through possible security vulnerability exploits.</p>
<p>Users or administrators should never need to start this program as it automatically started by <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) via socket activation.</p> <h2>TRANSPORT SECURITY</h2>
<p>To specify the TLS certificate the web service should use, simply drop a file with the extension <b>.cert</b> in the <b>/etc/cockpit/ws-certs.d</b> directory, or below <b>$XDG_CONFIG_DIRS</b> if set (see <b><a href="/docs/linux/man/5-cockpit-conf/">cockpit.conf</a></b>(5)). If there are multiple files in this directory, then the highest priority one is chosen after sorting.</p>
<p>The <b>.cert</b> file should contain at least two OpenSSL style PEM blocks. First one or more BEGIN CERTIFICATE blocks for the server certificate and intermediate certificate authorities and a second one containing a BEGIN PRIVATE KEY or similar. The key must not be encrypted.</p>
<p>If there is no TLS certificate, a self-signed certificate is automatically generated using <b>sscg</b> (if available) or <b>openssl</b> and stored in the <b>0-self-signed.cert</b> file.</p>
<p>When enrolling into a FreeIPA domain, an SSL certificate is requested from the IPA server and stored in <b>10-ipa.cert</b>.</p>
<p>To check which certificate <b>cockpit-ws</b> will use, run the following command.</p>
 <pre>$ sudo /usr/libexec/cockpit-certificate-ensure --check</pre> <p>Or, on Debian-based systems:</p>
 <pre>$ sudo /usr/lib/cockpit/cockpit-certificate-ensure --check</pre> <p>If using <b>certmonger</b> to manage certificates, following command can be used to generate a certificate/key pair:</p>
 <pre>CERT_FILE=/etc/cockpit/ws-certs.d/50-certmonger.crt
KEY_FILE=/etc/cockpit/ws-certs.d/50-certmonger.key
getcert request -f ${CERT_FILE} -k ${KEY_FILE} -D $(hostname --fqdn)</pre> <h2>OPTIONS</h2>
<p><b>--help</b></p>
<p>Show help options.</p>
<p><b>--port</b> <i>PORT</i></p>
<p>Serve HTTP requests on <i>PORT</i> instead of port 9090. Usually Cockpit is started on demand by <b>systemd</b> socket activation, and this option has no effect. Update the <b>ListenStream</b> directive <b>cockpit.socket</b> file in the usual <b>systemd</b> manner.</p>
<p><b>--no-tls</b></p>
<p>Don’t use TLS. Certificates will not be read, and https connections denied. Then <b>cockpit-tls</b> will only manage a single cockpit-ws instance, and thus not do anything different than running <b>cockpit-ws --no-tls</b> directly. Only use this for debugging or testing.</p>
<p><b>--idle-timeout</b> <i>SECONDS</i></p>
<p>If greater than 0, exit if no connections have happened for the given number of seconds, i. e. the server is idle. If not given, the default is 90.</p> <h2>ENVIRONMENT</h2>
<p>The <b>cockpit-tls</b> program expects the <b>RUNTIME_DIRECTORY</b> environment variable to be set to an empty directory (preferably in <b>/run/</b>) that is only accessible by the system user under which it is running. This contains the Unix sockets for communicating with the <b>cockpit-ws</b> instances, and in the future, state information about client certificates. This variable is normally set by the <b>cockpit.service</b> systemd unit.</p>
<p>In addition, <b>cockpit-tls</b> will use the <b>XDG_CONFIG_DIRS</b> environment variable from the <i>XDG</i> &lt;https://specifications.freedesktop.org/basedir-spec/basedir-spec-latest.html&gt; basedir spec&quot; to find its certificates and the <b><a href="/docs/linux/man/5-cockpit-conf/">cockpit.conf</a></b>(5) configuration file.</p> <h2>BUGS</h2>
<p>Please send bug reports to either the distribution bug tracker or the <i>upstream bug tracker</i> &lt;https://github.com/cockpit-project/cockpit/issues/new&gt;.</p> <h2>AUTHOR</h2>
<p>Cockpit has been written by many <i>contributors</i> &lt;https://github.com/cockpit-project/cockpit&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-cockpit-ws/">cockpit-ws</a></b>(8) , <b><a href="/docs/linux/man/5-cockpit-conf/">cockpit.conf</a></b>(5) , <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1)</p>

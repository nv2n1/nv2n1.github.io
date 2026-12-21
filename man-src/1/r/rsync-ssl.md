---

title: "rsync-ssl(1)"
name: "rsync-ssl"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rsync-ssl/"
description: "rsync-ssl – a helper script for connecting to an ssl rsync daemon"
---

<p>rsync-ssl – a helper script for connecting to an ssl rsync daemon</p> <h2>SYNOPSIS</h2>
<pre><code>rsync-ssl [--type=SSL_TYPE] RSYNC_ARGS</code></pre><p>The online version of this manpage (that includes cross-linking of topics) is available at https://download.samba.org/pub/rsync/rsync-ssl.1.</p><h2>DESCRIPTION</h2>
<p>The rsync-ssl script helps you to run an rsync copy to/from an rsync daemon that requires ssl connections.</p>
<p>The script requires that you specify an rsync-daemon arg in the style of either <b>hostname::</b> (with 2 colons) or <b>rsync://hostname/</b>. The default port used for connecting is 874 (one higher than the normal 873) unless overridden in the environment. You can specify an overriding port via <b>--port</b> or by including it in the normal spot in the URL format, though both of those require your rsync version to be at least 3.2.0.</p> <h2>OPTIONS</h2>
<p>If an arg is a <b>--type=SSL_TYPE</b> option, the script will only use that particular program to open an ssl connection instead of trying to find an openssl or stunnel executable via a simple heuristic (assuming that the <b>RSYNC_SSL_TYPE</b> environment variable is not set as well -- see below). This option must specify one of <b>openssl</b> or <b>stunnel</b>. The equal sign is required for this particular option. The wrapper's option scan stops at a <b>--</b> argument: the <b>--</b> and everything after it are passed through to rsync unchanged, so a <b>--type=...</b> token after a <b>--</b> is not consumed by the wrapper.</p>
<p>All the other options are passed through to the rsync command, so consult the <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1) manpage for more information on how it works.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The ssl helper scripts are affected by the following environment variables:</p>
<dl> 
<dt><b>RSYNC_SSL_TYPE</b></dt> 
<dd>Specifies the program type that should be used to open the ssl connection. It must be one of <b>openssl</b> or <b>stunnel</b>. The <b>--type=SSL_TYPE</b> option overrides this, when specified.</dd> 
<dt><b>RSYNC_SSL_PORT</b></dt> 
<dd>If specified, the value is the port number that is used as the default when the user does not specify a port in their rsync command. When not specified, the default port number is 874. (Note that older rsync versions (prior to 3.2.0) did not communicate an overriding port number value to the helper script.)</dd> 
<dt><b>RSYNC_SSL_CERT</b></dt> 
<dd>If specified, the value is a filename that contains a certificate to use for the connection.</dd> 
<dt><b>RSYNC_SSL_KEY</b></dt> 
<dd>If specified, the value is a filename that contains a key for the provided certificate to use for the connection.</dd> 
<dt><b>RSYNC_SSL_CA_CERT</b></dt> 
<dd>If specified, the value is a filename that contains a certificate authority certificate that is used to validate the connection. When set, the server certificate is verified against this CA <b>and</b> its name is checked against the host you are connecting to (the chain and the identity), for all of the openssl, gnutls, and stunnel backends. Set it to an empty string to disable certificate validation entirely (an encrypt-only connection).</dd> 
<dt><b>RSYNC_SSL_ALLOW_INSECURE_STUNNEL</b></dt> 
<dd>Set to <b>1</b> to allow the stunnel backend to run without a CA certificate (and thus with no server-certificate validation at all). Without this, stunnel mode refuses to start unless <b>RSYNC_SSL_CA_CERT</b> is set, since an unvalidated TLS connection can be silently man-in-the-middled.</dd> 
<dt><b>RSYNC_SSL_SKIP_HOSTNAME_CHECK</b></dt> 
<dd>Set to <b>1</b> to verify the certificate <b>chain</b> but skip the <b>hostname</b> (identity) check, for the openssl and stunnel backends. Use this only when the server certificate legitimately cannot match the host you connect to -- for example connecting by bare IP address, or to a server whose internal-CA certificate carries a different name. The CA chain is still validated, so this is much narrower than disabling validation with an empty <b>RSYNC_SSL_CA_CERT</b>.</dd> 
<dt><b>RSYNC_SSL_OPENSSL</b></dt> 
<dd>Specifies the openssl executable to run when the connection type is set to openssl. If unspecified, the $PATH is searched for &quot;openssl&quot;.</dd> 
<dt><b>RSYNC_SSL_GNUTLS</b></dt> 
<dd>Specifies the gnutls-cli executable to run when the connection type is set to gnutls. If unspecified, the $PATH is searched for &quot;gnutls-cli&quot;.</dd> 
<dt><b>RSYNC_SSL_STUNNEL</b></dt> 
<dd>Specifies the stunnel executable to run when the connection type is set to stunnel. If unspecified, the $PATH is searched first for &quot;stunnel4&quot; and then for &quot;stunnel&quot;.</dd>
</dl> <h2>EXAMPLES</h2> 
<pre>rsync-ssl -aiv example.com::mod/ dest</pre> 
<pre>rsync-ssl --type=openssl -aiv example.com::mod/ dest</pre> 
<pre>rsync-ssl -aiv --port 9874 example.com::mod/ dest</pre> 
<pre>rsync-ssl -aiv rsync://example.com:9874/mod/ dest</pre> <h2>THE SERVER SIDE</h2>
<p>For help setting up an SSL/TLS supporting rsync, see the instructions in rsyncd.conf.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1), <b>rsyncd.conf</b>(5)</p> <h2>CAVEATS</h2>
<p>The stunnel backend requires stunnel 4 or newer. It also requires <b>RSYNC_SSL_CA_CERT</b> unless <b>RSYNC_SSL_ALLOW_INSECURE_STUNNEL=1</b> explicitly opts out of server-certificate validation.</p>
<p>This script also supports a <b>--type=gnutls</b> option, but at the time of this release the gnutls-cli command was dropping output, making it unusable. If that bug has been fixed in your version, feel free to put gnutls into an exported RSYNC_SSL_TYPE environment variable to make its use the default.</p> <h2>BUGS</h2>
<p>Please report bugs! See the web site at <a href="https://rsync.samba.org/">https://rsync.samba.org/</a>.</p> <h2>VERSION</h2>
<p>This manpage is current for version 3.5.2 of rsync.</p> <h2>CREDITS</h2>
<p>Rsync is distributed under the GNU General Public License. See the file COPYING for details.</p>
<p>A web site is available at <a href="https://rsync.samba.org/">https://rsync.samba.org/</a>. The site includes an FAQ-O-Matic which may cover questions unanswered by this manual page.</p> <h2>AUTHOR</h2>
<p>This manpage was written by Wayne Davison.</p>
<p>Mailing lists for support and development are available at <a href="https://lists.samba.org/">https://lists.samba.org/</a>.</p>

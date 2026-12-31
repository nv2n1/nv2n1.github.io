---

title: "grid-ca-sign(1)"
name: "grid-ca-sign"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grid-ca-sign/"
description: "grid-ca-sign – Sign a certificate with a SimpleCA for use on a grid"
---

<p>grid-ca-sign – Sign a certificate with a SimpleCA for use on a grid</p> <h2>SYNOPSIS</h2>
<p>grid-ca-sign -in REQUEST -out CERTIFICATE [OPTIONS]</p><p>grid-ca-sign [ -help | -h | -usage | -version | -versions ]</p><h2>DESCRIPTION</h2>
<p>The <b>grid-ca-sign</b> program signs a certificate based on a request file with a CA certificate created by <b>grid-ca-create</b>. The new certificate is written to a file. If the CA has already signed a certificate with the same subject name as contained in the certificate request, it will refuse to sign the new request unless the <i>-force</i> option is provided on the command-line.</p>
<p>If run as a privileged user, <b>grid-ca-sign</b> uses the CA certificate and sign the certificate. For a non-privileged user, <b>grid-ca-sign</b> uses the CA certificate and configuration located in $HOME/.globus/simpleCA. The <b>grid-ca-sign</b> program an use a different CA configuration and certificate by using the <i>-dir</i> option.</p> <h2>OPTIONS</h2>
<p>The full set of command-line options to <b>grid-ca-sign</b> follows. In addition to these, unknown options will be passed to the <b>openssl</b> command when creating the self-signed certificate.</p>
<p><b>-help, -h, -usage</b></p>
<p>Display the command-line options to <b>grid-ca-sign</b> and exit.</p>
<p><b>-version, -versions</b></p>
<p>Display the version number of the <b>grid-ca-sign</b> command. The second form includes details about the package containing <b>grid-ca-sign</b>.</p>
<p><b>-in </b><b></b><i>REQUEST</i></p>
<p>Sign the request contained in the <i>REQUEST</i> file.</p>
<p><b>-out </b><b></b><i>CERTIFICATE</i></p>
<p>Write the signed request to the <i>CERTIFICATE</i> file.</p>
<p><b>-force</b></p>
<p>Revoke any previously issued certificate with the same subject name as in the certificate request and issue a new certificate. Otherwise, <b>grid-ca-sign</b> will refuse to sign the request.</p>
<p><b>-dir </b><b></b><i>DIRECTORY</i></p>
<p>Sign the certificate using the Simple CA certificate and configuration located in <i>DIRECTORY</i> instead of the default.</p>
<p><b>-openssl-help</b></p>
<p>Print the command-line options available for the <b>openssl ca</b> command.</p> <h2>EXAMPLES</h2>
<p>Sign a certificate request using the simple CA in $HOME/SimpleCA'</p>
 <pre>% *grid-ca-sign* \
    -in usercert_request.pem \
    -out usercert.pem \
    -dir $HOME/SimpleCA</pre>  <pre>To sign the request please enter the password for the CA key:</pre>  <pre>The new signed certificate is at: /home/juser/.globus/simpleCA/newcerts/01.pem</pre> <h2>ENVIRONMENT</h2>
<p>The following environment variables affect the execution of <b>grid-ca-sign</b>:</p>
<p>GLOBUS_LOCATION</p>
<p>Non-standard installation path of the Grid Community Toolkit.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-grid-cert-request/">grid-cert-request</a>(1), <a href="/docs/linux/man/1-grid-ca-create/">grid-ca-create</a>(1), grid-default-ca(1), <a href="/docs/linux/man/1-grid-ca-package/">grid-ca-package</a>(1)</p> <h2>AUTHOR</h2>
<p>Copyright © 1999-2014 University of Chicago</p>

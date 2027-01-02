---
title: "couriertls(1)"
name: "couriertls"
section: "1"
letter: "c"
url: "/docs/linux/man/1-couriertls/"
description: "couriertls – the Courier mail server TLS/SSL protocol wrapper"
---

<p>couriertls – the Courier mail server TLS/SSL protocol wrapper</p> <h2>SYNOPSIS</h2>
<pre><code>couriertls [option...] {program} {arg...}</code></pre><h2>DESCRIPTION</h2>
<p>The <b>couriertls</b> program is used by applications to encrypt a network connection using SSL/TLS, without having the application deal with the gory details of SSL/TLS. <b>couriertls</b> is used by the Courier mail server IMAP, POP3 and ESMTP servers.</p>
<p><b>couriertls</b> is not usually run directly from the commandline. An application typically creates a network connection, then runs <b>couriertls</b> with appropriate options to encrypt the network connection with SSL/TLS.</p> <h2>OPTIONS</h2>
<p>-host=<i>host</i>, -port=<i>port</i></p>
<p>These options are used instead of <b>-remotefd</b>, mostly for debugging purposes. <b>couriertls</b> connects to the specified server and immediately starts SSL/TLS negotation when the connection is established.</p>
<p>-localfd=<i>n</i></p>
<p>Read and write data to encrypt via SSL/TLS from file descriptor <i>n</i>.</p>
<p>-statusfd=<i>n</i></p>
<p>Write SSL negotiation status to file descriptor <i>n</i>, then close this file descriptor. If SSL starts succesfully, reading on <i>n</i> gets an immediate EOF. Otherwise, a single line of text - the error message - is read; the file descriptor is closed; and <b>couriertls</b> terminates.</p>
<p>-printx509=<i>n</i></p>
<p>Print the x509 certificate on file descriptor <i>n</i> then close it. The x509 certificate is printed before SSL/TLS encryption starts. The application may immediately read the certificate after running <b>couriertls</b>, until the file descriptor is closed.</p>
<p>-remotefd=<i>n</i></p>
<p>File descriptor <i>n</i> is the network connection where SSL/TLS encryption is to be used.</p>
<p>-server</p>
<p>Negotiate server side of the SSL/TLS connection. If this option is not used the client side of the SSL/TLS connection is negotiated.</p>
<p>-tcpd</p>
<p><b>couriertls</b> is being called from <b>couriertcpd</b>, and the remote socket is present on descriptors 0 and 1. <b>-tcpd</b> means, basically, the same as <b>-remotefd=0</b>, but <b>couriertls</b> closes file descriptor 1, and redirects file descriptor 1 to file descriptor 2.</p>
<p>-user=<i>username</i></p>
<p>Used when <b>couriertls</b> needs to get started as root and fork off a root child process (see below), before dropping root and running as the specified user.</p>
<p>-verify=<i>domain</i></p>
<p>Verify that <i>domain</i> is set in the CN field of the trusted X.509 certificate presented by the SSL/TLS peer. TLS_TRUSTCERTS must be initialized (see below), and the certificate must be signed by one of the trusted certificates. The CN field can contain a wildcard: CN=*.example will match <b>-verify=foo.example.com</b>. For SSL/TLS clients, <b>TLS_VERIFYPEER</b> must be set to PEER (see below).</p>
<p>-protocol=<i>proto</i></p>
<p>Send <i>proto</i> protocol commands before enabling SSL/TLS on the remote connection. <i>proto</i> is either &quot;smtp&quot; or &quot;imap&quot;. This is a debugging option that can be used to troubleshoot SSL/TLS with a remote IMAP or SMTP server.</p>
<p>If the <b>-remotefd=</b><b></b><i>n</i> option is not specified, the rest of the command line specifies the program to run -- and its arguments -- whose standard input and output is encrypted via SSL/TLS over the network connection. This is done before the <b>-user</b> option drops root and <b>couriertls</b> continues to run as the indicated user. If the program is not specified, the standard input and output of <b>couriertls</b> itself is encrypted.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>couriertls</b> reads the following environment variables in order to configure the SSL/TLS protocol:</p>
<p>TLS_PROTOCOL=<i>proto</i></p>
<p>Set the protocol version. This is used when <b>couriertls</b> is compiled with OpenSSL. This is ignored when <b>couriertls</b> is compiled with GnuTLS. The possible options are:</p><p>TLS1 or TLSv1</p>
<p>The default setting selects TLS protocol version 1 or higher.</p>
<p>TLSv1.1 or TLSv1.1+</p>
<p>The default setting selects TLS protocol version 1.1 or higher, the connection fails if the TLS peer does not implement at least version 1.1.</p>
<p>TLSv1.2 or TLSv1.2+</p>
<p>The default setting selects TLS protocol version 1.2 or higher, the connection fails if the TLS peer does not implement at least version 1.2</p>
<p>TLSv1.1++ or TLSv1.2++</p>
<p>The additional “+” disables protocol renegotiation, and selects server cipher preference (TLSv1.2++ only, uses <b>TLS_CIPHER_LIST</b>).</p> <p>TLS_CIPHER_LIST=<i>cipherlist</i></p>
<p>Sets the list of protocol ciphers to be used. See OpenSSL's documentation for more information.</p>
<p>TLS_TIMEOUT=<i>seconds</i></p>
<p>Currently not implemented, and reserved for future use. This is supposed to be an inactivity timeout, but it's not yet implemented.</p>
<p>TLS_DHCERTFILE=<i>filename</i></p>
<p>PEM file that stores our Diffie-Hellman cipher pair. When OpenSSL is compiled to use Diffie-Hellman ciphers instead of RSA you must generate a DH pair that will be used. In most situations the DH pair is to be treated as confidential, and <i>filename</i> must not be world-readable.</p>
<p>TLS_CERTFILE=<i>filename</i></p>
<p>The certificate to use. <b>TLS_CERTFILE</b> is required for SSL/TLS servers, and is optional for SSL/TLS clients. <i>filename</i> must not be world-readable.</p>
<p>TLS_PRIVATE_KEYFILE=<i>filename</i></p>
<p>SSL/TLS private key for decrypting client data. <b>TLS_PRIVATE_KEY</b> is optional because &lt;term&gt;TLS_CERTFILE&lt;/term&gt; is generated including cert and private key both. <i>filename</i> must not be world-readable, and must be accessible without a pass-phrase, i.e. it must not be encrypted.</p>
<p>TLS_TRUSTCERTS=<i>pathname</i></p>
<p>Load trusted root certificates from <i>pathname</i>. <i>pathname</i> can be a file or a directory. If a file, the file should contain a list of trusted certificates, in PEM format. If a directory, the directory should contain the trusted certificates, in PEM format, one per file and hashed using OpenSSL's <b>c_rehash</b> script. <b>TLS_TRUSTCERTS</b> is used by SSL/TLS clients (by specifying the <b>-domain</b> option) and by SSL/TLS servers (<b>TLS_VERIFYPEER</b> is set to PEER or REQUIREPEER).</p>
<p>TLS_VERIFYPEER=<i>level</i></p>
<p>Whether to verify peer's X.509 certificate. The exact meaning of this option depends upon whether <b>couriertls</b> is used in the client or server mode. In server mode: NONE - do not request an X.509 certificate from the client; PEER - request an optional X.509 certificate from the client, if the client returns one, the SSL/TLS connection is shut down unless the certificate is signed by a trusted certificate authority (see TLS_TRUSTCERTS); REQUIREPEER - same as PEER, except that the SSL/TLS connects is also shut down if the client does not return the optional X.509 certificate. In client mode: NONE - ignore the server's X.509 certificate; PEER - verify the server's X.509 certificate according to the <b>-domain</b> option, (see above).</p>
<p>TLS_CACHEFILE=<i>filename</i></p>
<p><i>filename</i> is the name of the file where TLS sessions are saved. The <i>filename</i> gets created if it does not exist. <b>TLS_CACHEFILE</b>s are optional, and result in slight performance improvements with session-aware TLS clients.</p>
<p>TLS_CACHESIZE=<i>n</i></p>
<p><i>n</i> is the size of the <b>TLS_CACHEFILE</b> in bytes. Larger cache files allow more SSL/TLS sessions to be saved, and SSL/TLS sessions are saved. The <i>filename</i> gets created if it does not exist. The minimum <b>TLS_CACHESIZE</b> is 16384.</p> <h2>SEE ALSO</h2>
<p><b></b><b>couriertcpd</b>(1)[1], <b></b><b>courier</b>(8)[2].</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b>couriertcpd</b>(1)</dd>
</dl>
<p>http://www.courier-mta.org/couriertcpd.html</p>
<dl> 
<dt> 2.</dt> 
<dd><b>courier</b>(8)</dd>
</dl>
<p>http://www.courier-mta.org/courier.html</p>

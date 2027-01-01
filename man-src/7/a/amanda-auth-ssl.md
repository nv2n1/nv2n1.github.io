---
title: "amanda-auth-ssl(7)"
name: "amanda-auth-ssl"
section: "7"
letter: "a"
url: "/docs/linux/man/7-amanda-auth-ssl/"
description: "amanda-auth-ssl – SSL Communication/Authentication methods between Amanda server and client"
---

<p>amanda-auth-ssl – SSL Communication/Authentication methods between Amanda server and client</p> <h2>DESCRIPTION</h2>
<p>This authenticate method use ssl certificate to authenticate host, all transfer over the network is encrypted.</p>
<p>Each amanda client/server must have its own certificate signed by the amanda CA certificate.</p> <h2>COMPILATION AND GENERAL INFORMATION</h2>
<p>Amanda must be configure with --with-ssl-security</p> <h2>SERVER/CLIENT CONFIGURATION</h2>
<p>In <b>amanda.conf</b> and <b>amanda-client.conf</b>.</p>
<p><b>ssl-dir</b></p>
<p>The directoty where amanda store all the certificates. A good value is <b>~/amanda-ssl</b>.</p>
<p><b>ssl-check-certificate-host</b></p>
<p>Check the peer hostname match the certificate host name.</p>
<p><b>ssl-check-fingerprint</b></p>
<p>Check the fingerprint of the certificate is the same as the fingerprint we already have for that host.</p>
<p><b>ssl-check-host</b></p>
<p>Do the bsd check, dns name of peer IP is the hostname we connect to.</p> <h2>FILESYSTEM LAYOUT FOR CERTIFICATES</h2>
<pre>$SSL_DIR/CA/crt.pem                   # CA certificate that signed
                                        all certificates.
$SSL_DIR/CA/private/key.pem           # CA private key
                                        (on server only)
$SSL_DIR/me/crt.pem                   # public certificate of the host
$SSL_DIR/me/private/key.pem           # private key of the host
$SSL_DIR/me/fingerprint               # fingerprint of my certificate
$SSL_DIR/remote/HOSTNAME/fingerprint  # fingerprint of the HOSTNAME
                                        certificate</pre>
<p>On the <b>HOSTNAME</b> host, <b>$SSL_DIR/remote/HOSTNAME</b> is a symbolic link to <b>../me</b>.</p> <h2>PROGRAM TO HELP CONFIGURATION</h2>
<p>The <b>amssl</b> program is a tool to manage the certificate.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5), <b><a href="/docs/linux/man/5-amanda-client-conf/">amanda-client.conf</a></b>(5), <b><a href="/docs/linux/man/5-disklist/">disklist</a></b>(5), <b><a href="/docs/linux/man/8-amdump/">amdump</a></b>(8), <b><a href="/docs/linux/man/8-amrecover/">amrecover</a></b>(8), <b>amssl</b>(8), <b><a href="/docs/linux/man/7-amanda-auth/">amanda-auth</a></b>(7)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHORS</h2>
<p><b>Jean-Louis Martineau</b> &lt;martineau@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
<p><b>Dustin J. Mitchell</b> &lt;dustin@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
<p><b>Paul Yeatman</b> &lt;pyeatman@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>

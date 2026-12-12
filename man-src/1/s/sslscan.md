---

title: "sslscan(1)"
name: "sslscan"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sslscan/"
description: "sslscan – Fast SSL/TLS scanner"
---

<p> sslscan &#8211; Fast SSL/TLS scanner</p>
<h2>SYNOPSIS</h2>
<p> <code>sslscan</code> [<i>options</i>]<i> [host:port | host]</i></p>
<h2>DESCRIPTION</h2>
<p> This manual page documents briefly the <code>sslscan</code> command </p>
<p> <code>sslscan</code> queries SSL/TLS services, such as HTTPS, in order to determine the ciphers that are supported.<br/>
 SSLScan is designed to be easy, lean and fast. The output includes preferred ciphers of the SSL/TLS service,<br/>
 the certificate and output is in text and XML formats. It is TLS SNI aware when used with a supported version of OpenSSL.</p>
<h2>OPTIONS</h2>
<dl>
<dt><code>--help</code></dt>
<dd>
 Show summary of options.</dd>
<dt><code>--version</code></dt>
<dd> Show version of program.</dd>
<dt><code>--targets=&lt;file&gt;</code></dt>
<dd> A file containing a list of hosts to check. Hosts can be supplied with ports (i.e. host:port). One target per line.</dd>
<dt><code>--no-failed</code></dt>
<dd> List only accepted ciphers (default is to listing all ciphers).</dd>
<dt><code>--ssl2</code></dt>
<dd>
 Only check SSLv2 ciphers.</dd>
<dt><code>--ssl3</code></dt>
<dd>
 Only check SSLv3 ciphers.</dd>
<dt><code>--tls1</code></dt>
<dd>
 Only check TLSv1 ciphers.</dd>
<dt><code>--tls11</code></dt>
<dd>
 Only check TLSv11 ciphers.</dd>
<dt><code>--tls12</code></dt>
<dd>
 Only check TLSv12 ciphers.</dd>
<dt><code>--pk=&lt;file&gt;</code></dt>
<dd> A file containing the private key or a PKCS#12 file containing a private key/certificate pair (as produced by MSIE and Netscape).</dd>
<dt><code>--pkpass=&lt;password&gt;</code></dt>
<dd> The password for the private key or PKCS#12 file.</dd>
<dt><code>--certs=&lt;file&gt;</code></dt>
<dd> A file containing PEM/ASN1 formatted client certificates.</dd>
<dt><code>--renegotiation</code></dt>
<dd> Attempt TLS renegotiation</dd>
<dt><code>--starttls-ftp</code></dt>
<dd> STARTTLS setup for FTP</dd>
<dt><code>--starttls-imap</code></dt>
<dd> STARTTLS setup for IMAP</dd>
<dt><code>--starttls-pop3</code></dt>
<dd> STARTTLS setup for POP3</dd>
<dt><code>--starttls-smtp</code></dt>
<dd> STARTTLS setup for SMTP</dd>
<dt><code>--starttls-xmpp</code></dt>
<dd> STARTTLS setup for XMPP</dd>
<dt><code>--html</code></dt>
<dd> Makes a HTML request after a successful connection and returns the server response code.</dd>
<dt><code>--bugs</code></dt>
<dd> Enables workarounds for SSL bugs.</dd>
<dt><code>--xml=&lt;file&gt;</code></dt>
<dd> Output results to an XML file.
</dd></dl>
<h2>AUTHOR</h2>
<p> sslscan was originally written by Ian Ventura-Whiting &lt;fizz [at] titania.co.uk&gt;. sslscan was extended by Jacob Appelbaum &lt;jacob [at] appelbaum.net&gt;.<br/>
 This manual page was originally written by Marvin Stark &lt;marv [at] der-marv.de&gt;. </p>

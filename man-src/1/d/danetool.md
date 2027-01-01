---
title: "danetool(1)"
name: "danetool"
section: "1"
letter: "d"
url: "/docs/linux/man/1-danetool/"
description: "danetool – GnuTLS DANE tool"
---

<p><b>danetool</b> - GnuTLS DANE tool</p> <h2>SYNOPSIS</h2>
<p>danetool [-flags] [-flag [value]] [--option-name[[=| ]value]]</p><p>All arguments must be options.</p><h2>DESCRIPTION</h2>
<p>Tool to generate and check DNS resource records for the DANE protocol.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b> <i>num</i>, <b>--debug</b>=<i>num</i></dt> 
<dd>Enable debugging. This option takes an integer number as its argument. The value of <i>num</i> is constrained to being: <br/> <pre>in the range 0 through 9999</pre> <p>Specifies the debug level.</p> </dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>More verbose output.  </dd> 
<dt><b>--outfile</b>=<i>str</i></dt> 
<dd>Output file.  </dd> 
<dt><b>--load-pubkey</b>=<i>str</i></dt> 
<dd>Loads a public key file. <p>This can be either a file or a PKCS #11 URL</p> </dd> 
<dt><b>--load-certificate</b>=<i>str</i></dt> 
<dd>Loads a certificate file. <p>This can be either a file or a PKCS #11 URL</p> </dd> 
<dt><b>--dlv</b>=<i>str</i></dt> 
<dd>Sets a DLV file. <p>This sets a DLV file to be used for DNSSEC verification.</p> </dd> 
<dt><b>--hash</b>=<i>str</i></dt> 
<dd>Hash algorithm to use for signing. <p>Available hash functions are SHA1, RMD160, SHA256, SHA384, SHA512.</p> </dd> 
<dt><b>--check</b>=<i>str</i></dt> 
<dd>Check a host's DANE TLSA entry. <p>Obtains the DANE TLSA entry from the given hostname and prints information. Note that the actual certificate of the host can be provided using --load-certificate, otherwise danetool will connect to the server to obtain it. The exit code on verification success will be zero.</p> </dd> 
<dt><b>--check-ee</b></dt> 
<dd>Check only the end-entity's certificate. <p>Checks the end-entity's certificate only. Trust anchors or CAs are not considered.</p> </dd> 
<dt><b>--check-ca</b></dt> 
<dd>Check only the CA's certificate. <p>Checks the trust anchor's and CA's certificate only. End-entities are not considered.</p> </dd> 
<dt><b>--tlsa-rr</b></dt> 
<dd>Print the DANE RR data on a certificate or public key. This option must appear in combination with the following options: host. <p>This command prints the DANE RR data needed to enable DANE on a DNS server.</p> </dd> 
<dt><b>--host</b>=<i>hostname</i></dt> 
<dd>Specify the hostname to be used in the DANE RR. <p>This command sets the hostname for the DANE RR.</p> </dd> 
<dt><b>--proto</b>=<i>protocol</i></dt> 
<dd>The protocol set for DANE data (tcp, udp etc.). <p>This command specifies the protocol for the service set in the DANE data.</p> </dd> 
<dt><b>--port</b>=<i>str</i></dt> 
<dd>The port or service to connect to, for DANE data.  </dd> 
<dt><b>--app-proto</b></dt> 
<dd>This is an alias for the <i>--starttls-proto</i> option.</dd> 
<dt><b>--starttls-proto</b>=<i>str</i></dt> 
<dd>The application protocol to be used to obtain the server's certificate (https, ftp, smtp, imap, ldap, xmpp, lmtp, pop3, nntp, sieve, postgres). <p>When the server's certificate isn't provided danetool will connect to the server to obtain the certificate. In that case it is required to know the protocol to talk with the server prior to initiating the TLS handshake.</p> </dd> 
<dt><b>--ca</b></dt> 
<dd>Whether the provided certificate or public key is a Certificate Authority. <p>Marks the DANE RR as a CA certificate if specified.</p> </dd> 
<dt><b>--x509</b></dt> 
<dd>Use the hash of the X.509 certificate, rather than the public key. <p>This option forces the generated record to contain the hash of the full X.509 certificate. By default only the hash of the public key is used.</p> </dd> 
<dt><b>--local</b></dt> 
<dd>This is an alias for the <i>--domain</i> option.</dd> 
<dt><b>--domain</b>, <b>--no-domain</b></dt> 
<dd>The provided certificate or public key is issued by the local domain. The <i>no-domain</i> form will disable the option. This option is enabled by default. <p>DANE distinguishes certificates and public keys offered via the DNSSEC to trusted and local entities. This flag indicates that this is a domain-issued certificate, meaning that there could be no CA involved.</p> </dd> 
<dt><b>--local-dns</b>, <b>--no-local-dns</b></dt> 
<dd>Use the local DNS server for DNSSEC resolving. The <i>no-local-dns</i> form will disable the option. <p>This option will use the local DNS server for DNSSEC. This is disabled by default due to many servers not allowing DNSSEC.</p> </dd> 
<dt><b>--insecure</b></dt> 
<dd>Do not verify any DNSSEC signature. <p>Ignores any DNSSEC signature verification results.</p> </dd> 
<dt><b>--inder</b>, <b>--no-inder</b></dt> 
<dd>Use DER format for input certificates and private keys. The <i>no-inder</i> form will disable the option. <p>The input files will be assumed to be in DER or RAW format. Unlike options that in PEM input would allow multiple input data (e.g. multiple certificates), when reading in DER format a single data structure is read.</p> </dd> 
<dt><b>--inraw</b></dt> 
<dd>This is an alias for the <i>--inder</i> option.</dd> 
<dt><b>--print-raw</b>, <b>--no-print-raw</b></dt> 
<dd>Print the received DANE data in raw format. The <i>no-print-raw</i> form will disable the option. <p>This option will print the received DANE data.</p> </dd> 
<dt><b>--quiet</b></dt> 
<dd>Suppress several informational messages. <p>In that case on the exit code can be used as an indication of verification success</p> </dd> 
<dt><b>-v</b> <i>arg</i>, <b>--version</b>=<i>arg</i></dt> 
<dd>Output version of program and exit. The default mode is `v', a simple version. The `c' mode will print copyright information and `n' will print the full copyright notice.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display usage information and exit.</dd> 
<dt><b>-!</b>, <b>--more-help</b></dt> 
<dd>Pass the extended usage information through a pager.   </dd>
</dl> <h2>EXAMPLES</h2>
<p><b>DANE TLSA RR generation</b></p>
<p>To create a DANE TLSA resource record for a certificate (or public key) that was issued locally and may or may not be signed by a CA use the following command. <br/> <br/>
</p>
<pre>$ danetool --tlsa-rr --host www.example.com --load-certificate cert.pem
</pre>
<p>To create a DANE TLSA resource record for a CA signed certificate, which will be marked as such use the following command. <br/> <br/>
</p>
<pre>$ danetool --tlsa-rr --host www.example.com --load-certificate cert.pem   --no-domain
</pre>
<p>The former is useful to add in your DNS entry even if your certificate is signed by a CA. That way even users who do not trust your CA will be able to verify your certificate using DANE.</p>
<p>In order to create a record for the CA signer of your certificate use the following. <br/> <br/>
</p>
<pre>$ danetool --tlsa-rr --host www.example.com --load-certificate cert.pem   --ca --no-domain
</pre>
<p>To read a server's DANE TLSA entry, use: <br/> <br/>
</p>
<pre>$ danetool --check www.example.com --proto tcp --port 443
</pre>
<p>To verify an HTTPS server's DANE TLSA entry, use: <br/> <br/>
</p>
<pre>$ danetool --check www.example.com --proto tcp --port 443 --load-certificate chain.pem
</pre>
<p>To verify an SMTP server's DANE TLSA entry, use: <br/> <br/>
</p>
<pre>$ danetool --check www.example.com --proto tcp --starttls-proto=smtp --load-certificate chain.pem
</pre> <h2>EXIT STATUS</h2>
<p>One of the following exit values will be returned:</p>
<dl> 
<dt>0 (EXIT_SUCCESS)</dt> 
<dd>Successful program execution.</dd> 
<dt>1 (EXIT_FAILURE)</dt> 
<dd>The operation failed or the command syntax was not valid.</dd>
</dl> <h2>SEE ALSO</h2>
<p>certtool (1)</p>  <h2>COPYRIGHT</h2>
<p>Copyright (C) 2020-2023 Free Software Foundation, and others all rights reserved. This program is released under the terms of the GNU General Public License, version 3 or later</p> <h2>BUGS</h2>
<p>Please send bug reports to: bugs@gnutls.org</p>

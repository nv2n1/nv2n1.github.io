---
title: "gnutls-cli-debug(1)"
name: "gnutls-cli-debug"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnutls-cli-debug/"
description: "gnutls-cli-debug – GnuTLS debug client"
---

<p><b>gnutls-cli-debug</b> - GnuTLS debug client</p> <h2>SYNOPSIS</h2>
<p>gnutls-cli-debug [-flags] [-flag [value]] [--option-name[[=| ]value]] [hostname]</p><p>Operands and options may be intermixed. They will be reordered.</p><h2>DESCRIPTION</h2>
<p>TLS debug client. It sets up multiple TLS connections to a server and queries its capabilities. It was created to assist in debugging GnuTLS, but it might be useful to extract a TLS server's capabilities. It connects to a TLS server, performs tests and print the server's capabilities. If called with the `-V' parameter more checks will be performed. Can be used to check for servers with special needs or bugs.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b> <i>num</i>, <b>--debug</b>=<i>num</i></dt> 
<dd>Enable debugging. This option takes an integer number as its argument. The value of <i>num</i> is constrained to being: <br/> <pre>in the range 0 through 9999</pre> <p>Specifies the debug level.</p> </dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>More verbose output.  </dd> 
<dt><b>-p</b> <i>num</i>, <b>--port</b>=<i>num</i></dt> 
<dd>The port to connect to. This option takes an integer number as its argument. The value of <i>num</i> is constrained to being: <br/> <pre>in the range 0 through 65536</pre>  </dd> 
<dt><b>--app-proto</b></dt> 
<dd>This is an alias for the <i>--starttls-proto</i> option.</dd> 
<dt><b>--starttls-proto</b>=<i>str</i></dt> 
<dd>The application protocol to be used to obtain the server's certificate (https, ftp, smtp, imap, ldap, xmpp, lmtp, pop3, nntp, sieve, postgres). <p>Specify the application layer protocol for STARTTLS. If the protocol is supported, gnutls-cli will proceed to the TLS negotiation.</p> </dd> 
<dt><b>--attime</b>=<i>timestamp</i></dt> 
<dd>Perform validation at the timestamp instead of the system time. <p>timestamp is an instance in time encoded as Unix time or in a human <br/> readable timestring such as &quot;29 Feb 2004&quot;, &quot;2004-02-29&quot;. Full documentation available at &lt;https://www.gnu.org/software/coreutils/manual/html_node/Date-input-formats.html&gt; or locally via info '(coreutils) date invocation'.</p> </dd> 
<dt><b>-v</b> <i>arg</i>, <b>--version</b>=<i>arg</i></dt> 
<dd>Output version of program and exit. The default mode is `v', a simple version. The `c' mode will print copyright information and `n' will print the full copyright notice.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display usage information and exit.</dd> 
<dt><b>-!</b>, <b>--more-help</b></dt> 
<dd>Pass the extended usage information through a pager.   </dd>
</dl> <h2>EXAMPLES</h2><pre>$ gnutls-cli-debug localhost
GnuTLS debug client 3.5.0
Checking localhost:443
                             for SSL 3.0 (RFC6101) support... yes
                        whether we need to disable TLS 1.2... no
                        whether we need to disable TLS 1.1... no
                        whether we need to disable TLS 1.0... no
                        whether %NO_EXTENSIONS is required... no
                               whether %COMPAT is required... no
                             for TLS 1.0 (RFC2246) support... yes
                             for TLS 1.1 (RFC4346) support... yes
                             for TLS 1.2 (RFC5246) support... yes
                                  fallback from TLS 1.6 to... TLS1.2
                        for RFC7507 inappropriate fallback... yes
                                     for HTTPS server name... Local
                               for certificate chain order... sorted
                  for safe renegotiation (RFC5746) support... yes
                     for Safe renegotiation support (SCSV)... no
                    for encrypt-then-MAC (RFC7366) support... no
                   for ext master secret (RFC7627) support... no
                           for heartbeat (RFC6520) support... no
                       for version rollback bug in RSA PMS... dunno
                  for version rollback bug in Client Hello... no
            whether the server ignores the RSA PMS version... yes
whether small records (512 bytes) are tolerated on handshake... yes
    whether cipher suites not in SSL 3.0 spec are accepted... yes
whether a bogus TLS record version in the client hello is accepted... yes
         whether the server understands TLS closure alerts... partially
            whether the server supports session resumption... yes
                      for anonymous authentication support... no
                      for ephemeral Diffie-Hellman support... no
                   for ephemeral EC Diffie-Hellman support... yes
                    ephemeral EC Diffie-Hellman group info... SECP256R1
                  for AES-128-GCM cipher (RFC5288) support... yes
                  for AES-128-CCM cipher (RFC6655) support... no
                for AES-128-CCM-8 cipher (RFC6655) support... no
                  for AES-128-CBC cipher (RFC3268) support... yes
             for CAMELLIA-128-GCM cipher (RFC6367) support... no
             for CAMELLIA-128-CBC cipher (RFC5932) support... no
                     for 3DES-CBC cipher (RFC2246) support... yes
                  for ARCFOUR 128 cipher (RFC2246) support... yes
                                       for MD5 MAC support... yes
                                      for SHA1 MAC support... yes
                                    for SHA256 MAC support... yes
                              for ZLIB compression support... no
                     for max record size (RFC6066) support... no
                for OCSP status response (RFC6066) support... no
              for OpenPGP authentication (RFC6091) support... no
</pre>
<p>You could also use the client to debug services with starttls capability. <br/> <br/>
</p>
<pre>$ gnutls-cli-debug --starttls-proto smtp --port 25 localhost
</pre> <h2>EXIT STATUS</h2>
<p>One of the following exit values will be returned:</p>
<dl> 
<dt>0 (EXIT_SUCCESS)</dt> 
<dd>Successful program execution.</dd> 
<dt>1 (EXIT_FAILURE)</dt> 
<dd>The operation failed or the command syntax was not valid.</dd>
</dl> <h2>SEE ALSO</h2>
<p>gnutls-cli(1), gnutls-serv(1)</p>  <h2>COPYRIGHT</h2>
<p>Copyright (C) 2020-2023 Free Software Foundation, and others all rights reserved. This program is released under the terms of the GNU General Public License, version 3 or later</p> <h2>BUGS</h2>
<p>Please send bug reports to: bugs@gnutls.org</p>

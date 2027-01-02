---
title: "check_ssl_cert(1)"
name: "check_ssl_cert"
section: "1"
letter: "c"
url: "/docs/linux/man/1-check_ssl_cert/"
description: "check_ssl_cert – checks the validity of X.509 certificates"
---

<p>check_ssl_cert – checks the validity of X.509 certificates</p> <h2>SYNOPSIS</h2>
<pre><code>check_ssl_cert -H host [OPTIONS]
check_ssl_cert -f file [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>check_ssl_cert</b> A shell script (that can be used as a Nagios/Icinga plugin) to check an SSL/TLS connection</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><b>-f,--file</b> file</dt> 
<dd>Local file path or URI. With -f you can not only pass a x509 certificate file but also a certificate revocation list (CRL) to check the validity period or a Java KeyStore file</dd> 
<dt><b>-H,--host</b> host</dt> 
<dd>server</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-A,--noauth</b></dt> 
<dd>Ignore authority warnings (expiration only)</dd> 
<dt><b> --all</b></dt> 
<dd>Enable all the possible optional checks at the maximum level</dd> 
<dt><b> --all-local</b></dt> 
<dd>Enable all the possible optional checks at the maximum level (without SSL-Labs)</dd> 
<dt><b> --allow-empty-san</b></dt> 
<dd>Allow certificates without Subject Alternative Names (SANs)</dd> 
<dt><b>-C,--clientcert</b> path</dt> 
<dd>Use client certificate to authenticate</dd> 
<dt><b>-c,--critical</b> days</dt> 
<dd>Minimum number of days a certificate has to be valid to issue a critical status. Can be a floating point number, e.g., 0.5. Default: 15</dd> 
<dt><b> --check-chain</b></dt> 
<dd>The certificate chain cannot contain double or root certificates</dd> 
<dt><b> --check-ciphers</b> grade</dt> 
<dd>Check the offered ciphers</dd> 
<dt><b> --check-ciphers-warnings</b></dt> 
<dd>Critical if nmap reports a warning for an offered cipher</dd> 
<dt><b> --check-http-headers</b></dt> 
<dd>Check the HTTP headers for best practices</dd> 
<dt><b> --check-ssl-labs-warn grade</b></dt> 
<dd>SSL Labs grade on which to warn</dd> 
<dt><b> --clientpass</b> phrase</dt> 
<dd>Set passphrase for client certificate.</dd> 
<dt><b> --configuration</b> file</dt> 
<dd>Read options from the specified file</dd> 
<dt><b> --crl</b></dt> 
<dd>Check revocation via CRL (requires --rootcert-file)</dd> 
<dt><b> --curl-bin</b> path</dt> 
<dd>Path of the curl binary to be used</dd> 
<dt><b> --custom-http-header</b> string</dt> 
<dd>Custom HTTP header sent when getting the cert example: 'X-Check-Ssl-Cert: Foobar=1'</dd> 
<dt><b> --dane</b></dt> 
<dd>Verify that valid DANE records exist (since OpenSSL 1.1.0)</dd> 
<dt><b> --dane 211</b></dt> 
<dd>Verify that a valid DANE-TA(2) SPKI(1) SHA2-256(1) TLSA record exists</dd> 
<dt><b> --dane 301</b></dt> 
<dd>Verify that a valid DANE-EE(3) Cert(0) SHA2-256(1) TLSA record exists</dd> 
<dt><b> --dane 302</b></dt> 
<dd>Verify that a valid DANE-EE(3) Cert(0) SHA2-512(2) TLSA record exists</dd> 
<dt><b> --dane 311</b></dt> 
<dd>Verify that a valid DANE-EE(3) SPKI(1) SHA2-256(1) TLSA record exists</dd> 
<dt><b> --dane 312</b></dt> 
<dd>Verify that a valid DANE-EE(3) SPKI(1) SHA2-512(1) TLSA record exists</dd> 
<dt><b> --date</b> path</dt> 
<dd>Path of the date binary to be used</dd> 
<dt><b>-d,--debug</b></dt> 
<dd>Produce debugging output (can be specified more than once)</dd> 
<dt><b> --debug-cert</b></dt> 
<dd>Store the retrieved certificates in the current directory</dd> 
<dt><b> --debug-file</b> file</dt> 
<dd>Write the debug messages to file</dd> 
<dt><b> --debug-headers</b></dt> 
<dd>Store the retrieved HTLM headers in the headers.txt file</dd> 
<dt><b> --debug-time</b></dt> 
<dd>Write timing information in the debugging output</dd> 
<dt><b> --default-format</b></dt> 
<dd>Print the default output format and exit</dd> 
<dt><b> --dig-bin</b> path</dt> 
<dd>Path of the dig binary to be used</dd> 
<dt><b> --do-not-resolve</b></dt> 
<dd>Do not check if the host can be resolved</dd> 
<dt><b> --dtls</b></dt> 
<dd>Use the DTLS protocol</dd> 
<dt><b> --dtls1</b></dt> 
<dd>Use the DTLS protocol 1.0</dd> 
<dt><b> --dtls1_2</b></dt> 
<dd>Use the DTLS protocol 1.2</dd> 
<dt><b>-e,--email</b> address</dt> 
<dd>Pattern (extended regular expression) to match the email address contained in the certificate. You can specify different addresses separated by a pipe (e.g., 'addr1|addr2')</dd> 
<dt><b> --ecdsa</b></dt> 
<dd>Signature algorithm selection: force ECDSA certificate</dd> 
<dt><b> --element</b> number</dt> 
<dd>Check up to the N cert element from the beginning of the chain</dd> 
<dt><b> --file-bin</b> path</dt> 
<dd>Path of the file binary to be used</dd> 
<dt><b> --fingerprint</b> hash</dt> 
<dd>Pattern to match the fingerprint</dd> 
<dt><b> --fingerprint-alg</b> algorithm</dt> 
<dd>Algorithm for fingerprint. Default sha1</dd> 
<dt><b> --first-element-only</b></dt> 
<dd>Verify just the first cert element, not the whole chain</dd> 
<dt><b> --force-dconv-date</b></dt> 
<dd>Force the usage of dconv for date computations</dd> 
<dt><b> --force-perl-date</b></dt> 
<dd>Force the usage of Perl for date computations</dd> 
<dt><b> --format</b> FORMAT</dt> 
<dd>Format output template on success, for example: '%SHORTNAME% OK %CN% from %CA_ISSUER_MATCHED%' <br/> List of possible variables: <br/> - %CA_ISSUER_MATCHED% <br/> - %CHECKEDNAMES% <br/> - %CN% <br/> - %DATE% <br/> - %DAYS_VALID% <br/> - %DYSPLAY_CN% <br/> - %HOST% <br/> - %OCSP_EXPIRES_IN_HOURS% <br/> - %OPENSSL_COMMAND% <br/> - %PORT% <br/> - %SELFSIGNEDCERT% <br/> - %SHORTNAME% <br/> - %SIGALGO% <br/> - %SSL_LABS_HOST_GRADE% <br/> See --default-format for the default</dd> 
<dt><b> --grep-bin</b> path</dt> 
<dd>Path of the grep binary to be used</dd> 
<dt><b>-h,--help,-?</b></dt> 
<dd>This help message</dd> 
<dt><b> --http-headers-path</b> path</dt> 
<dd>The path to be used to fetch HTTP headers</dd> 
<dt><b> --http-use-get</b></dt> 
<dd>Use GET instead of HEAD (default) for the HTTP related checks</dd> 
<dt><b>-i,--issuer</b> issuer</dt> 
<dd>Pattern (extended regular expression) to match the issuer of the certificate. You can specify different issuers separated by a pipe (e.g., 'issuer1|issuer2')</dd> 
<dt><b> --ignore-altnames</b></dt> 
<dd>Ignore alternative names when matching pattern specified in -n (or the host name)</dd> 
<dt><b> --ignore-connection-problems</b> [state]</dt> 
<dd>In case of connection problems returns OK or the optional state</dd> 
<dt><b> --ignore-crl</b></dt> 
<dd>Ignore CRLs</dd> 
<dt><b> --ignore-dh</b></dt> 
<dd>Ignore too small DH keys</dd> 
<dt><b> --ignore-exp</b></dt> 
<dd>Ignore expiration date</dd> 
<dt><b> --ignore-http-headers</b></dt> 
<dd>Ignore checks on HTTP headers with --all and --all-local</dd> 
<dt><b> --ignore-host-cn</b></dt> 
<dd>Do not complain if the CN does not match the host name</dd> 
<dt><b> --ignore-incomplete-chain</b></dt> 
<dd>Do not check chain integrity</dd> 
<dt><b> --ignore-maximum-validity</b></dt> 
<dd>Ignore the certificate maximum validity</dd> 
<dt><b> --ignore-ocsp</b></dt> 
<dd>Do not check revocation with OCSP</dd> 
<dt><b> --ignore-ocsp-errors</b></dt> 
<dd>Continue if the OCSP status cannot be checked</dd> 
<dt><b> --ignore-ocsp-timeout</b></dt> 
<dd>Ignore OCSP result when timeout occurs while checking</dd> 
<dt><b> --ignore-sct</b></dt> 
<dd>Do not check for signed certificate timestamps (SCT)</dd> 
<dt><b> --ignore-sig-alg</b></dt> 
<dd>Do not check if the certificate was signed with SHA1 or MD5</dd> 
<dt><b> --ignore-ssl-labs-cache</b></dt> 
<dd>Force a new check by SSL Labs (see -L)</dd> 
<dt><b> --ignore-ssl-labs-errors</b></dt> 
<dd>Ignore errors if SSL Labs is not accessible or times out</dd> 
<dt><b> --ignore-tls-renegotiation</b></dt> 
<dd>Ignore the TLS renegotiation check</dd> 
<dt><b> --ignore-unexpected-eof</b></dt> 
<dd>Ignore unclean TLS shutdowns</dd> 
<dt><b> --inetproto protocol</b></dt> 
<dd>Force IP version 4 or 6</dd> 
<dt><b> --info</b></dt> 
<dd>Print certificate information</dd> 
<dt><b> --init-host-cache</b></dt> 
<dd>Initialize the host cache</dd> 
<dt><b> --issuer-cert-cache</b> dir</dt> 
<dd>Directory where to store issuer certificates cache</dd> 
<dt><b> --jks-alias</b> alias</dt> 
<dd>Alias name of the Java KeyStore entry (requires --file)</dd> 
<dt><b>-K,--clientkey</b> path</dt> 
<dd>Use client certificate key to authenticate</dd> 
<dt><b>-L,--check-ssl-labs grade</b></dt> 
<dd>SSL Labs assessment (please check https://www.ssllabs.com/about/terms.html). Critical if the grade is lower than specified.</dd> 
<dt><b> --long-output</b> list</dt> 
<dd>Append the specified comma separated (no spaces) list of attributes to the plugin output on additional lines. Valid attributes are: enddate, startdate, subject, issuer, modulus, serial, hash, email, ocsp_uri and fingerprint. 'all' will include all the available attributes.</dd> 
<dt><b>-m,--match</b> name</dt> 
<dd>Pattern to match the CN or AltName (can be specified multiple times)</dd> 
<dt><b> --maximum-validity</b> [days]</dt> 
<dd>The maximum validity of the certificate must not exceed 'days' (default 397). This check is automatic for HTTPS</dd> 
<dt><b> --nmap-bin</b> path</dt> 
<dd>Path of the nmap binary to be used</dd> 
<dt><b> --nmap-with-proxy</b></dt> 
<dd>Allow nmap to be used with a proxy</dd> 
<dt><b> --no-perf</b></dt> 
<dd>Do not show performance data</dd> 
<dt><b> --no-proxy</b></dt> 
<dd>Ignore the http_proxy and https_proxy environment variables</dd> 
<dt><b> --no-proxy-curl</b></dt> 
<dd>Ignore the http_proxy and https_proxy environment variables for curl</dd> 
<dt><b> --no-proxy-s_client</b></dt> 
<dd>Ignore the http_proxy and https_proxy environment variables for openssl s_client</dd> 
<dt><b> --no-ssl2</b></dt> 
<dd>Disable SSL version 2</dd> 
<dt><b> --no-ssl3</b></dt> 
<dd>Disable SSL version 3</dd> 
<dt><b> --no-tls1</b></dt> 
<dd>Disable TLS version 1</dd> 
<dt><b> --no-tls1_1</b></dt> 
<dd>Disable TLS version 1.1</dd> 
<dt><b> --no-tls1_3</b></dt> 
<dd>Disable TLS version 1.3</dd> 
<dt><b> --no-tls1_2</b></dt> 
<dd>Disable TLS version 1.2</dd> 
<dt><b> --not-issued-by</b> issuer</dt> 
<dd>Check that the issuer of the certificate does not match the given pattern</dd> 
<dt><b> --not-valid-longer-than</b> days</dt> 
<dd>Critical if the certificate validity is longer than the specified period</dd> 
<dt><b>-o,--org</b> org</dt> 
<dd>Pattern to match the organization of the certificate</dd> 
<dt><b> --ocsp-critical</b> hours</dt> 
<dd>Minimum number of hours an OCSP response has to be valid to issue a critical status</dd> 
<dt><b> --ocsp-warning</b> hours</dt> 
<dd>Minimum number of hours an OCSP response has to be valid to issue a warning status</dd> 
<dt><b> --openssl</b> path</dt> 
<dd>Path of the openssl binary to be used</dd> 
<dt><b>-p,--port</b> port</dt> 
<dd>TCP port (default 443)</dd> 
<dt><b>--precision</b> digits</dt> 
<dd>Number of decimal places for durations: defaults to 0 if critical or warning are integers, 2 otherwise</dd> 
<dt><b>-P,--protocol</b> protocol</dt> 
<dd>Use the specific protocol: dns, ftp, ftps, http, https (default), h2 (HTTP/2), h3 (HTTP/3), imap, imaps, irc, ircs, ldap, ldaps, mqtts, mysql, pop3, pop3s, postgres, sieve, sips, smtp, smtps, tds, xmpp, xmpp-server. ftp, imap, irc, ldap, pop3, postgres, sieve, smtp: switch to TLS using StartTLS. These protocols switch to TLS using StartTLS: ftp, imap, irc, ldap, mysql, pop3, smtp.</dd> 
<dt><b> --path</b> path</dt> 
<dd>Set the PATH variable to 'path'</dd> 
<dt><b> --password</b> source</dt> 
<dd>Password source for a local certificate, see the PASS PHRASE ARGUMENTS section openssl(1)</dd> 
<dt><b> --prometheus</b></dt> 
<dd>Generate Prometheus/OpenMetrics output</dd> 
<dt><b> --proxy</b> proxy</dt> 
<dd>Set http_proxy and the s_client -proxy option</dd> 
<dt><b> --python-bin</b> path</dt> 
<dd>Path of the python binary to be used</dd> 
<dt><b> --quic</b></dt> 
<dd>Use QUIC</dd> 
<dt><b>-q,--quiet</b></dt> 
<dd>Do not produce any output</dd> 
<dt><b>-r,--rootcert</b> cert</dt> 
<dd>Root certificate or directory to be used for certificate validation (passed to openssl's -CAfile or -CApath)</dd> 
<dt><b> --require-client-cert</b> [list]</dt> 
<dd>The server must accept a client certificate. 'list' is an optional comma separated list of expected client certificate CAs</dd> 
<dt><b> --require-dnssec</b></dt> 
<dd>Require DNSSEC</dd> 
<dt><b> --require-http-header</b> header</dt> 
<dd>Require the specified HTTP header (e.g., strict-transport-security)</dd> 
<dt><b> --require-no-http-header</b> header</dt> 
<dd>Require the absence of the specified HTTP header (e.g., X-Powered-By)</dd> 
<dt><b> --require-no-ssl2</b></dt> 
<dd>Critical if SSL version 2 is offered</dd> 
<dt><b> --require-no-ssl3</b></dt> 
<dd>Critical if SSL version 3 is offered</dd> 
<dt><b> --require-no-tls1</b></dt> 
<dd>Critical if TLS 1 is offered</dd> 
<dt><b> --require-no-tls1_1</b></dt> 
<dd>Critical if TLS 1.1 is offered</dd> 
<dt><b> --require-no-tls1_2</b></dt> 
<dd>Critical if TLS 1.2 is offered</dd> 
<dt><b> --require-ocsp-stapling</b></dt> 
<dd>Require OCSP stapling</dd> 
<dt><b> --require-purpose</b> usage</dt> 
<dd>Require the specified key usage (can be specified more then once)</dd> 
<dt><b> --require-purpose-critical</b></dt> 
<dd>The key usage must be critical</dd> 
<dt><b> --require-security-header</b> header</dt> 
<dd>Require the specified HTTP security header (e.g., X-Frame-Options)</dd> 
<dt><b> --require-security-headers</b></dt> 
<dd>Require all the HTTP security headers: <br/> Content-Security-Policy <br/> Permissions-Policy <br/> Referrer-Policy <br/> strict-transport-security <br/> X-Content-Type-Options <br/> X-Frame-Options</dd> 
<dt><b> --resolve</b> ip</dt> 
<dd>Provide a custom IP address for the specified host</dd> 
<dt><b> --resolve-over-http</b> [server]</dt> 
<dd>Resolve the host over HTTP using Google or the specified server</dd> 
<dt><b> --rootcert-dir</b> dir</dt> 
<dd>Root directory to be used for certificate validation (passed to openssl's -CApath) overrides option -r,--rootcert</dd> 
<dt><b> --rootcert-file</b> cert</dt> 
<dd>Root certificate to be used for certificate validation (passed to openssl's -CAfile) overrides option -r,--rootcert</dd> 
<dt><b> --rsa</b></dt> 
<dd>Signature algorithm selection: force RSA certificate</dd> 
<dt><b> --security-level</b> number</dt> 
<dd>Set the security level to specified value. See <a href="/docs/linux/man/3-ssl_ctx_set_security_level/">SSL_CTX_set_security_level</a>(3) for a description of what each level means</dd> 
<dt><b>-s,--selfsigned</b></dt> 
<dd>Allow self-signed certificates</dd> 
<dt><b> --serial</b> serialnum</dt> 
<dd>Pattern to match the serial number</dd> 
<dt><b>--skip-element</b> number</dt> 
<dd>Skip checks on the Nth cert element (can be specified multiple times)</dd> 
<dt><b> --sni</b> name</dt> 
<dd>Set the TLS SNI (Server Name Indication) extension in the ClientHello message to 'name'</dd> 
<dt><b> --ssl2</b></dt> 
<dd>Force SSL version 2</dd> 
<dt><b> --ssl3</b></dt> 
<dd>Force SSL version 3</dd> 
<dt><b>-t,--timeout</b> seconds</dt> 
<dd>Timeout after the specified time (defaults to 120 seconds)</dd> 
<dt><b> --temp</b> dir</dt> 
<dd>Directory where to store the temporary files</dd> 
<dt><b> --terse</b></dt> 
<dd>Terse output (also see --verbose)</dd> 
<dt><b> --tls1</b></dt> 
<dd>Force TLS version 1</dd> 
<dt><b> --tls1_1</b></dt> 
<dd>Force TLS version 1.1</dd> 
<dt><b> --tls1_2</b></dt> 
<dd>Force TLS version 1.2</dd> 
<dt><b> --tls1_3</b></dt> 
<dd>Force TLS version 1.3</dd> 
<dt><b>-u,--url</b> URL</dt> 
<dd>HTTP request URL</dd> 
<dt><b> --user-agent</b> string</dt> 
<dd>User agent that shall be used for HTTPS connections</dd> 
<dt><b>-v,--verbose</b></dt> 
<dd>Verbose output (can be specified more than once)</dd> 
<dt><b>-V,--version</b></dt> 
<dd>Version</dd> 
<dt><b>-w,--warning</b> days</dt> 
<dd>Minimum number of days a certificate has to be valid to issue a warning status. Might be a floating point number, e.g., 0.5. Default: 20</dd> 
<dt><b> --xmpphost</b> name</dt> 
<dd>Specify the host for the 'to' attribute of the stream element</dd> 
<dt><b>-4</b></dt> 
<dd>Force IPv4</dd> 
<dt><b>-6</b></dt> 
<dd>Force IPv6</dd>
</dl> <h2>DEPRECATED OPTIONS</h2>
<dl> 
<dt><b> --altnames</b></dt> 
<dd>Match the pattern specified in -n with alternate names too (enabled by default)</dd> 
<dt><b>-n,--cn</b> name</dt> 
<dd>Pattern to match the CN or AltName (can be specified multiple times)</dd> 
<dt><b> --curl-user-agent</b> string</dt> 
<dd>User agent that curl shall use to obtain the issuer cert</dd> 
<dt><b>-d,--days</b> days</dt> 
<dd>Minimum number of days a certificate has to be valid (see --critical and --warning)</dd> 
<dt><b>-N,--host-cn</b></dt> 
<dd>Match CN with the host name (enabled by default)</dd> 
<dt><b> --no_ssl2</b></dt> 
<dd>Disable SSLv2 (deprecated use --no-ssl2)</dd> 
<dt><b> --no_ssl3</b></dt> 
<dd>Disable SSLv3 (deprecated use --no-ssl3)</dd> 
<dt><b> --no_tls1</b></dt> 
<dd>Disable TLSv1 (deprecated use --no-tls1)</dd> 
<dt><b> --no_tls1_1</b></dt> 
<dd>Disable TLSv1.1 (deprecated use --no-tls1_1)</dd> 
<dt><b> --no_tls1_2</b></dt> 
<dd>Disable TLSv1.1 (deprecated use --no-tls1_2)</dd> 
<dt><b> --no_tls1_3</b></dt> 
<dd>Disable TLSv1.1 (deprecated use --no-tls1_3)</dd> 
<dt><b> --ocsp</b></dt> 
<dd>Check revocation via OCSP (enabled by default)</dd> 
<dt><b> --require-hsts</b></dt> 
<dd>Require HTTP Strict Transport Security (deprecated use --require-security-header strict-transport-security)</dd> 
<dt><b> --require-security-headers-path</b> path</dt> 
<dd>the path to be used to fetch HTTP security headers</dd> 
<dt><b> --require-san</b></dt> 
<dd>Require the presence of a Subject Alternative Name extension</dd> 
<dt><b> --require-x-frame-options [path]</b></dt> 
<dd>Require the presence of the X-Frame-Options HTTP header. 'path' is the optional path to be used in the URL to check for the header (deprecated use --require-security-header X-Frame-Options and --require-security-headers-path path)</dd> 
<dt><b>-S,--ssl</b> version</dt> 
<dd>Force SSL version (2,3) (see: --ssl2 or --ssl3)  </dd>
</dl> <h2>CONFIGURATION</h2>
<p>Command line options can be specified in a configuration file (${HOME}/.check_ssl_certrc). For example</p>
<p> <br/> $ cat ${HOME}/.check_ssl_certrc <br/> --verbose <br/> --critical 20 <br/> --warning 40</p>
<p>Options specified in the configuration file are read before processing the arguments and can be overridden.</p>
 <h2>NOTES</h2>
<p>If the host has multiple certificates and the installed openssl version supports the -servername option it is possible to specify the TLS SNI (Server Name Identificator) with the -N (or --host-cn) option.</p>
 <h2>EXIT STATUS</h2>
<p>check_ssl_cert returns a zero exist status if it finds no errors, 1 for warnings, 2 for a critical errors and 3 for unknown problems</p> <h2>BUGS</h2>
<p>Please report bugs to: https://github.com/matteocorti/check_ssl_cert/issues</p>
 <h2>EXAMPLE</h2>
<p>check_ssl_cert --host github.com --all-local</p>
 <h2>SEE ALSO</h2>
<p>openssl(1), openssl-x509(1)</p>

---

title: "postfix-tls(1)"
name: "postfix-tls"
section: "1"
letter: "p"
url: "/docs/linux/man/1-postfix-tls/"
description: "postfix-tls – Postfix TLS management"
---

<p>postfix-tls – Postfix TLS management</p> <h2>SYNOPSIS</h2>
<pre><code>postfix tls subcommand</code></pre><h2>DESCRIPTION</h2><p>The &quot;<b>postfix tls </b><i>subcommand</i>&quot; feature enables opportunistic TLS in the Postfix SMTP client or server, and manages Postfix SMTP server private keys and certificates.</p>
<p>The following subcommands are available:</p>
<dl> 
<dt><b>enable-client</b> [<b>-r </b><i>randsource</i>]</dt> 
<dd>Enable opportunistic TLS in the Postfix SMTP client, if all SMTP client TLS settings are at their default values. Otherwise, suggest parameter settings without making any changes. <p>Specify <i>randsource</i> to update the value of the <b>tls_random_source</b> configuration parameter (typically, /dev/urandom). Prepend <b>dev:</b> to device paths or <b>egd:</b> to EGD socket paths.</p> <p>See also the <b>all-default-client</b> subcommand.</p> </dd> 
<dt><b>enable-server</b> [<b>-r </b><i>randsource</i>] [<b>-a </b><i>algorithm</i>] [<b>-b </b><i>bits</i>] [<i>hostname</i><b>...</b>]</dt> 
<dd>Create a new private key and self-signed server certificate and enable opportunistic TLS in the Postfix SMTP server, if all SMTP server TLS settings are at their default values. Otherwise, suggest parameter settings without making any changes. <p>The <i>randsource</i> parameter is as with <b>enable-client</b> above, and the remaining options are as with <b>new-server-key</b> below.</p> <p>See also the <b>all-default-server</b> subcommand.</p> </dd> 
<dt><b>new-server-key</b> [<b>-a </b><i>algorithm</i>] [<b>-b </b><i>bits</i>] [<i>hostname</i><b>...</b>]</dt> 
<dd>Create a new private key and self-signed server certificate, but do not deploy them. Log and display commands to deploy the new key and corresponding certificate. Also log and display commands to output a corresponding CSR or TLSA records which may be needed to obtain a CA certificate or to update DNS before the new key can be deployed. <p>The <i>algorithm</i> defaults to <b>rsa</b>, and <i>bits</i> defaults to 2048. If you choose the <b>ecdsa</b> <i>algorithm</i> then <i>bits</i> will be an EC curve name (by default <b>secp256r1</b>, also known as prime256v1). Curves other than <b>secp256r1</b>, <b>secp384r1</b> or <b>secp521r1</b> are unlikely to be widely interoperable. When generating EC keys, use one of these three. DSA keys are obsolete and are not supported.</p> <p>Note: ECDSA support requires OpenSSL 1.0.0 or later and may not be available on your system. Not all client systems will support ECDSA, so you'll generally want to deploy both RSA and ECDSA certificates to make use of ECDSA with compatible clients and RSA with the rest. If you want to deploy certificate chains with intermediate CAs for both RSA and ECDSA, you'll want at least OpenSSL 1.0.2, as earlier versions may not handle multiple chain files correctly.</p> <p>The first <i>hostname</i> argument will be the <b>CommonName</b> of both the subject and issuer of the self-signed certificate. It, and any additional <i>hostname</i> arguments, will also be listed as DNS alternative names in the certificate. If no <i>hostname</i> is provided the value of the <b>myhostname</b> main.cf parameter will be used.</p> <p>For RSA, the generated private key and certificate files are named <b>key-</b><i>yyyymmdd-hhmmss</i><b>.pem</b> and <b>cert-</b><i>yyyymmdd-hhmmss</i><b>.pem</b>, where <i>yyyymmdd</i> is the calendar date and <i>hhmmss</i> is the time of day in UTC. For ECDSA, the file names start with <b>eckey-</b> and <b>eccert-</b> instead of <b>key-</b> and <b>cert-</b> respectively.</p> <p>Before deploying the new key and certificate with DANE, update the DNS with new DANE TLSA records, then wait for secondary nameservers to update and then for stale records in remote DNS caches to expire.</p> <p>Before deploying a new CA certificate make sure to include all the required intermediate issuing CA certificates in the certificate chain file. The server certificate must be the first certificate in the chain file. Overwrite and deploy the file with the original self-signed certificate that was generated together with the key.</p> </dd> 
<dt><b>new-server-cert</b> [<b>-a </b><i>algorithm</i>] [<b>-b </b><i>bits</i>] [<i>hostname</i><b>...</b>]</dt> 
<dd>This is just like <b>new-server-key</b> except that, rather than generating a new private key, any currently deployed private key is copied to the new key file. Thus if you're publishing DANE TLSA &quot;3 1 1&quot; or &quot;3 1 2&quot; records, there is no need to update DNS records. The <i>algorithm</i> and <i>bits</i> arguments are used only if no key of the same algorithm is already configured. <p>This command is rarely needed, because the self-signed certificates generated have a 100-year nominal expiration time. The underlying public key algorithms may well be obsoleted by quantum computers long before then.</p> <p>The most plausible reason for using this command is when the system hostname changes, and you'd like the name in the certificate to match the new hostname (not required for DANE &quot;3 1 1&quot;, but some needlessly picky non-DANE opportunistic TLS clients may log warnings or even refuse to communicate).</p> </dd> 
<dt><b>deploy-server-cert </b><i>certfile</i><b> </b><i>keyfile</i></dt> 
<dd>This subcommand deploys the certificates in <i>certfile</i> and private key in <i>keyfile</i> (which are typically generated by the commands above, which will also log and display the full command needed to deploy the generated key and certificate). After the new certificate and key are deployed any obsolete keys and certificates may be removed by hand. The <i>keyfile</i> and <i>certfile</i> filenames may be relative to the Postfix configuration directory.</dd> 
<dt><b>output-server-csr</b> [<b>-k </b><i>keyfile</i>] [<i>hostname</i><b>...</b>]</dt> 
<dd>Write to stdout a certificate signing request (CSR) for the specified <i>keyfile</i>. <p>Instead of an absolute pathname or a pathname relative to $config_directory, <i>keyfile</i> may specify one of the supported key algorithm names (see &quot;<b>postconf -T</b> <b>public-key-algorithms</b>&quot;). In that case, the corresponding setting from main.cf is used to locate the <i>keyfile</i>. The default <i>keyfile</i> value is <b>rsa</b>.</p> <p>Zero or more <i>hostname</i> values can be specified. The default <i>hostname</i> is the value of <b>myhostname</b> main.cf parameter.</p> </dd> 
<dt><b>output-server-tlsa</b> [<b>-h </b><i>hostname</i>] [<i>keyfile</i><b>...</b>]</dt> 
<dd>Write to stdout a DANE TLSA RRset suitable for a port 25 SMTP server on host <i>hostname</i> with keys from any of the specified <i>keyfile</i> values. The default <i>hostname</i> is the value of the <b>myhostname</b> main.cf parameter. <p>Instead of absolute pathnames or pathnames relative to $config_directory, the <i>keyfile</i> list may specify names of supported public key algorithms (see &quot;<b>postconf</b> <b>-T public-key-algorithms</b>&quot;). In that case, the actual <i>keyfile</i> list uses the values of the corresponding Postfix server TLS key file parameters. If a parameter value is empty or equal to <b>none</b>, then no TLSA record is output for that algorithm.</p> <p>The default <i>keyfile</i> list consists of the two supported algorithms <b>rsa</b> and <b>ecdsa</b>.</p> </dd>
</dl> <h2>AUXILIARY COMMANDS</h2>
<dl> 
<dt><b>all-default-client</b></dt> 
<dd> <pre>Exit with status 0 (success) if all SMTP client TLS settings are
at their default values.  Otherwise, exit with a non-zero status.
This is typically used as follows:

<b>postfix tls all-default-client &amp;&amp;</b>
<b>        postfix tls enable-client</b></pre> </dd> 
<dt><b>all-default-server</b></dt> 
<dd> <pre>Exit with status 0 (success) if all SMTP server TLS settings are
at their default values.  Otherwise, exit with a non-zero status.
This is typically used as follows:

<b>postfix tls all-default-server &amp;&amp;</b>
<b>        postfix tls enable-server</b></pre> </dd>
</dl> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<p>The &quot;<b>postfix tls </b><i>subcommand</i>&quot; feature reads or updates the following configuration parameters.</p>
<dl> 
<dt><b>command_directory (see 'postconf -d' output)</b></dt> 
<dd>The location of all postfix administrative commands.</dd> 
<dt><b>config_directory (see 'postconf -d' output)</b></dt> 
<dd>The default location of the Postfix main.cf and master.cf configuration files.</dd> 
<dt><b>openssl_path (openssl)</b></dt> 
<dd>The location of the OpenSSL command line program <b>openssl</b>(1).</dd> 
<dt><b>smtp_tls_loglevel (0)</b></dt> 
<dd>Enable additional Postfix SMTP client logging of TLS activity.</dd> 
<dt><b>smtp_tls_security_level (Postfix &gt;= 3.11: may; Postfix &lt; 3.11: empty)</b></dt> 
<dd>The default SMTP TLS security level for the Postfix SMTP client.</dd> 
<dt><b>smtp_tls_session_cache_database (empty)</b></dt> 
<dd>Name of the file containing the optional Postfix SMTP client TLS session cache.</dd> 
<dt><b>smtpd_tls_cert_file (empty)</b></dt> 
<dd>File with the Postfix SMTP server RSA certificate in PEM format.</dd> 
<dt><b>smtpd_tls_eccert_file (empty)</b></dt> 
<dd>File with the Postfix SMTP server ECDSA certificate in PEM format.</dd> 
<dt><b>smtpd_tls_eckey_file ($smtpd_tls_eccert_file)</b></dt> 
<dd>File with the Postfix SMTP server ECDSA private key in PEM format.</dd> 
<dt><b>smtpd_tls_key_file ($smtpd_tls_cert_file)</b></dt> 
<dd>File with the Postfix SMTP server RSA private key in PEM format.</dd> 
<dt><b>smtpd_tls_loglevel (0)</b></dt> 
<dd>Enable additional Postfix SMTP server logging of TLS activity.</dd> 
<dt><b>smtpd_tls_received_header (no)</b></dt> 
<dd>Request that the Postfix SMTP server produces Received: message headers that include information about the protocol and cipher used, as well as the remote SMTP client CommonName and client certificate issuer CommonName.</dd> 
<dt><b>smtpd_tls_security_level (empty)</b></dt> 
<dd>The SMTP TLS security level for the Postfix SMTP server; when a non-empty value is specified, this overrides the obsolete parameters smtpd_use_tls and smtpd_enforce_tls.</dd> 
<dt><b>tls_random_source (see 'postconf -d' output)</b></dt> 
<dd>The external entropy source for the in-memory <b><a href="/docs/linux/man/8-tlsmgr/">tlsmgr</a></b>(8) pseudo random number generator (PRNG) pool.</dd>
</dl> <h2>SEE ALSO</h2>
<pre>master(8) Postfix master program
postfix(1) Postfix administrative interface</pre> <h2>README FILES</h2>
<pre></pre>
<p>Use &quot;<b>postconf readme_directory</b>&quot; or &quot;<b>postconf html_directory</b>&quot; to locate this information.</p>
<pre>TLS_README, Postfix TLS configuration and operation</pre> <h2>LICENSE</h2>
<pre></pre>
<p>The Secure Mailer license must be distributed with this software.</p> <h2>HISTORY</h2><p>The &quot;<b>postfix tls</b>&quot; command was introduced with Postfix version 3.1.</p> <h2>AUTHOR(S)</h2>
<pre>Viktor Dukhovni</pre>

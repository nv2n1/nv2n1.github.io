---
title: "uacme(1)"
name: "uacme"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uacme/"
description: "uacme – ACMEv2 client written in plain C with minimal dependencies"
---

<p>uacme – ACMEv2 client written in plain C with minimal dependencies</p> <h2>SYNOPSIS</h2>
<pre><code>uacme [-a|--acme-url URL] [-b|--bits BITS] [-c|--confdir DIR] [-d|--days DAYS] [-e|--eab KEYID:KEY[:BITS]] [-f|--force] [-h|--hook PROGRAM] [-i|--no-ari] [-k|--rotate-key] [-l|--alternate N | FP] [-m|--must-staple] [-n|--never-create] [-o|--no-ocsp] [-p|--profile PROFILE] [-r|--reason CODE] [-s|--staging] [-t|--type RSA|EC] [-v|--verbose ...] [-V|--version] [-y|--yes] [-?|--help] new [EMAIL] | update [EMAIL] | deactivate | newkey | issue IDENTIFIER [ALTNAME ...]] | issue CSRFILE | check IDENTIFIER [ALTNAME ...]] | check CSRFILE | revoke CERTFILE [CERTKEYFILE]</code></pre><h2>DESCRIPTION</h2>
<p><b>uacme</b> is a client for the ACMEv2 protocol described in RFC8555, written in plain C with minimal dependencies (libcurl and one of GnuTLS, OpenSSL or mbedTLS). The ACMEv2 protocol allows a Certificate Authority (https://letsencrypt.org is a popular one) and an applicant to automate the process of verification and certificate issuance. The protocol also provides facilities for other certificate management functions, such as certificate revocation. For more information see https://tools.ietf.org/html/rfc8555</p> <h2>OPTIONS</h2>
<p><b>-a, --acme-url</b> <i>URL</i></p>
<p>ACMEv2 server directory object <i>URL</i>. If not specified <b>uacme</b> uses one of the following:</p><p><i>https://acme-v02.api.letsencrypt.org/directory</i></p>
<p>production URL</p>
<p><i>https://acme-staging-v02.api.letsencrypt.org/directory</i></p>
<p>staging URL (see <b>-s, --staging</b> below)</p> <p><b>-b, --bits</b> <i>BITS</i></p>
<p>key bit length (default 2048 for RSA, 256 for EC). Only applies to newly generated keys. RSA key length must be a multiple of 8 between 2048 and 8192. EC key length must be either 256 (<b>NID_X9_62_prime256v1</b> curve) or 384 (<b>NID_secp384r1</b> curve).</p>
<p><b>-c, --confdir</b> <i>CONFDIR</i></p>
<p>Use configuration directory <i>CONFDIR</i> (default <i>/etc/ssl/uacme</i>). The structure is as follows (multiple <i>IDENTIFIERs</i> allowed)</p><p><i>CONFDIR/private/key.pem</i></p>
<p>ACME account private key</p>
<p><i>CONFDIR/private/IDENTIFIER/key.pem</i></p>
<p>certificate key for <i>IDENTIFIER</i></p>
<p><i>CONFDIR/IDENTIFIER/cert.pem</i></p>
<p>certificate for <i>IDENTIFIER</i></p> <p><b>-d, --days</b> <i>DAYS</i></p>
<p>Do not reissue certificates that are still valid for longer than <i>DAYS</i> (default 30). This only applies as a fallback if no server renewal information is available. See also <b>-i, --no-ari</b> and <b>-o, --no-ocsp</b>.</p>
<p><b>-e, --eab</b> <i>KEYID:KEY[:BITS]</i></p>
<p>Specify RFC8555 External Account Binding credentials according to https://tools.ietf.org/html/rfc8555#section-7.3.4, in order to associate a new ACME account with an existing account in a non-ACME system such as a CA customer database. <i>KEYID</i> must be an ASCII string. <i>KEY</i> must be base64url-encoded. <i>BITS</i> is either 256, 384 or 512 and determines the number of bits of the EAB signature algorithm (default HMAC-SHA-256 when omitted).</p>
<p><b>-f, --force</b></p>
<p>Force certificate reissuance regardless of expiration date and renewal information from the server.</p>
<p><b>-h, --hook</b> <i>PROGRAM</i></p>
<p>Challenge hook program. If not specified <b>uacme</b> interacts with the user for every ACME challenge, printing information about the challenge type, token and authorization on stderr. If specified <b>uacme</b> executes <i>PROGRAM</i> (a binary, a shell script or any file that can be executed by the operating system) for every challenge with the following 5 string arguments:</p><p><i>METHOD</i></p>
<p>one of <b>begin</b>, <b>done</b> or <b>failed</b>.</p><p><b>begin</b></p>
<p>is called at the beginning of the challenge. <i>PROGRAM</i> must return 0 to accept it. Any other return code declines the challenge. Neither <b>done</b> nor <b>failed</b> method calls are made for declined challenges.</p>
<p><b>done</b></p>
<p>is called upon successful completion of an accepted challenge.</p>
<p><b>failed</b></p>
<p>is called upon failure of an accepted challenge.</p> <p><i>TYPE</i></p>
<p>challenge type (<b>dns-01</b>, <b>dns-persist-01</b>, <b>http-01</b> or <b>tls-alpn-01</b>)</p>
<p><i>IDENT</i></p>
<p>The identifier the challenge refers to</p>
<p><i>TOKEN</i></p>
<p>The challenge token</p>
<p><i>AUTH</i></p>
<p>The key authorization (for <b>dns-01</b> and <b>tls-alpn-01</b> already converted to the base64url-encoded SHA256 digest format)</p> <p><b>-i, --no-ari</b></p>
<p>Do not query or use the server’s certificate renewal information window to decide whether to reissue an existing certificate. See also <b>-d, --days</b> and <b>-o, --no-ocsp</b>.</p>
<p><b>-k, --rotate-key</b></p>
<p>Always generate a new private key when issuing a certificate.</p>
<p><b>-l, --alternate</b> <i>N</i> | <i>FP</i></p>
<p>According to https://tools.ietf.org/html/rfc8555#section-7.4.2 the server MAY provide one or more additional certificate download URLs, each pointing to alternative certificate chains starting with the same end-entity certificate. This option allows selecting one such chain in one of two ways. A positive integer <i>N</i> makes <b>uacme</b> select the Nth alternative chain in the order presented by the server. A colon (<i>:</i>) separated list of two or more 2-digit hexadecimal numbers <i>FP</i> makes <b>uacme</b> select the first alternative chain containing either a certificate whose SHA256 fingerprint begins with <i>FP</i>, or a certificate in which the Authority Key Identifier extension contains a keyIdentifier field beginning with <i>FP</i>. In all cases <b>uacme</b> falls back to the main certificate URL if it cannot match an alternative chain or the download thereof fails.</p>
<p><b>-m, --must-staple</b></p>
<p>Request certificates with the RFC7633 Certificate Status Request TLS Feature Extension, informally also known as &quot;OCSP Must-Staple&quot;. This option is ignored when using an externally supplied Certificate Signing Request file (see USAGE below).</p>
<p><b>-n, --never-create</b></p>
<p>By default <b>uacme</b> creates directories/keys if they do not exist. When this option is specified <b>uacme</b> never does so and instead exits with an error if anything required is missing.</p>
<p><b>-o, --no-ocsp</b></p>
<p>When this flag is <b>not</b> specified and the certificate has an Authority Information Access extension with an OCSP server location according to https://tools.ietf.org/html/rfc5280#section-4.2.2.1 <b>uacme</b> makes an OCSP request to the server; if the certificate is reported as revoked <b>uacme</b> forces reissuance regardless of the expiration date. See also <b>-d, --days</b>.</p>
<p><b>-p, --profile</b> <i>PROFILE</i></p>
<p>If the server supports it, use <i>PROFILE</i>, a collection of attributes about the certificate that will be issued, such as what extensions it will contain, how long it will be valid for, and more.</p>
<p><b>-r, --reason</b> <i>CODE</i></p>
<p>Use <i>CODE</i> (default 0) as reason code in revocation requests. A list of values is at https://tools.ietf.org/html/rfc5280#section-5.3.1.</p>
<p><b>-s, --staging</b></p>
<p>Use Let’s Encrypt staging URL for testing. This only works if <b>-a, --acme-url</b> is <b>NOT</b> specified.</p>
<p><b>-t, --type</b>=<i>RSA</i> | <i>EC</i></p>
<p>Key type, either RSA or EC. Only applies to newly generated keys. The bit length can be specified with <b>-b, --bits</b>.</p>
<p><b>-v, --verbose</b></p>
<p>By default <b>uacme</b> only produces output upon errors or when user interaction is required. When this option is specified <b>uacme</b> prints information about what is going on on stderr. This option can be specified more than once to increase verbosity.</p>
<p><b>-V, --version</b></p>
<p>Print program version on stderr and exit.</p>
<p><b>-y, --yes</b></p>
<p>Autoaccept ACME server terms (if any) upon new account creation.</p>
<p><b>-?, --help</b></p>
<p>Print a brief usage text on stderr and exit.</p> <h2>USAGE</h2>
<p><b>uacme</b> [<i>OPTIONS</i> ...] <b>new</b> [<i>EMAIL</i>]</p>
<p>Create a new ACME account with optional <i>EMAIL</i> contact. If the account private key does not exist at <i>CONFDIR/private/key.pem</i> a new key is generated unless <b>-n, --never-create</b> is specified. A valid account must be created <b>before</b> any other operation can succeed (with the exception of certificate revocation requests signed by the certificate private key). Any certificate issued by the ACME server is associated with a single account. An account can be associated with multiple certificates, subject of course to the rate limits imposed by the ACME server.</p>
<p><b>uacme</b> [<i>OPTIONS</i> ...] <b>update</b> [<i>EMAIL</i>]</p>
<p>Update the <i>EMAIL</i> associated with the ACME account corresponding to the account private key. If <i>EMAIL</i> is not specified the account contact email is removed.</p>
<p><b>uacme</b> [<i>OPTIONS</i> ...] <b>deactivate</b></p>
<p>Deactivate the ACME account corresponding to the account private key. <b>WARNING</b> this action is irreversible. Users may wish to do this when the account key is compromised or decommissioned. A deactivated account can no longer request certificate issuances and revocations or access resources related to the account.</p>
<p><b>uacme</b> [<i>OPTIONS</i> ...] <b>newkey</b></p>
<p>Change the ACME account private key. If the new account private key does not exist at <i>CONFDIR/private/newkey.pem</i> it is generated unless <b>-n, --never-create</b> is specified. The new key is then submitted to the server and if the operation succeeds the old key is hardlinked to <i>CONFDIR/private/key-TIMESTAMP.pem</i> before renaming <i>CONFDIR/private/newkey.pem</i> to <i>CONFDIR/private/key.pem</i>.</p>
<p><b>uacme</b> [<i>OPTIONS</i> ...] <b>issue</b> <i>IDENTIFIER</i> [<i>ALTNAME</i> ...]</p>
<p>Issue a certificate for <i>IDENTIFIER</i> with zero or more <i>ALTNAMEs</i> and save it to <i>CONFDIR/IDENTIFIER/cert.pem</i>. The private key for the certificate is loaded from <i>CONFDIR/private/IDENTIFIER/key.pem</i>. If no such file exists, a new key is generated unless <b>-n, --never-create</b> is specified. With <b>-k, --rotate-key</b>, the private key is loaded from <i>CONFDIR/private/IDENTIFIER/newkey.pem</i> instead. If no such file exists, it is generated. Upon successful certificate issuance, the old private key is hardlinked to <i>CONFDIR/private/IDENTIFIER/key-TIMESTAMP.pem</i> before renaming <i>CONFDIR/private/IDENTIFIER/newkey.pem</i> to <i>CONFDIR/private/IDENTIFIER/key.pem</i>. Wildcard <i>IDENTIFIERs</i> or <i>ALTNAMEs</i> are dealt with correctly, as long as the ACME server supports them; note that any such wildcards are automatically removed from the configuration subdirectory name: for example a certificate for <i>*.test.com</i> is saved to <i>CONFDIR/test.com/cert.pem</i>. IP address <i>IDENTIFIERs</i> and <i>ALTNAMEs</i> are also supported according to https://tools.ietf.org/html/rfc8738#section-3. If a certificate is already available at <i>CONFDIR/IDENTIFIER/cert.pem</i> for the specified <i>IDENTIFIER</i> and <i>ALTNAMEs</i> and needs renewal, it is hardlinked to <i>CONFDIR/IDENTIFIER/cert-TIMESTAMP.pem</i> before overwriting. Renewal happens if</p>
<p><b>-f, --force</b> is specified,</p>

<p>or the certificate expires in less than <i>DAYS</i> and either <b>-i, --no-ari</b> is specified or the server does not provide renewal information,</p>

<p>or <b>-i, --no-ari</b> is <b>not</b> specified and the server indicates the certificate is due for renewal,</p>

<p>or <b>-o, --no-ocsp</b> is <b>not</b> specified and the certificate is reported as revoked by the OCSP server.</p> <p><b>uacme</b> [<i>OPTIONS</i> ...] <b>issue</b> <i>CSRFILE</i></p>
<p>Issue a certificate based on a RFC2986 Certificate Signing Request contained in <i>CSRFILE</i>, which must be in PEM format. In this mode of issuance <b>uacme</b> neither needs nor generates the certificate private key, but it is of course the responsibility of the user to ensure that the CSR is constructed and signed appropriately. Wildcard identifiers in the CSR are dealt with correctly, as long as the ACME server supports them. IP addresses are also supported according to https://tools.ietf.org/html/rfc8738#section-3. If a certificate file <i>CSRBASE-cert.pem</i> (where <i>CSRBASE</i> is obtained by stripping the extension, if any, from <i>CSRFILE</i>) is already available in the same directory containing <i>CSRFILE</i>, it matches the identifiers in <i>CSRFILE</i> and needs renewal, it is hardlinked to <i>BASENAME-cert-TIMESTAMP.pem</i> before overwriting. Renewal happens if</p>
<p><b>-f, --force</b> is specified,</p>

<p>or the certificate expires in less than <i>DAYS</i> and either <b>-i, --no-ari</b> is specified or the server does not provide renewal information,</p>

<p>or <b>-i, --no-ari</b> is <b>not</b> specified and the server indicates the certificate is due for renewal,</p>

<p>or <b>-o, --no-ocsp</b> is <b>not</b> specified and the certificate is reported as revoked by the OCSP server.</p> <p><b>uacme</b> [<i>OPTIONS</i> ...] <b>check</b> <i>IDENTIFIER</i> [<i>ALTNAME</i> ...]</p>
<p>Same as <b>uacme</b> [<i>OPTIONS</i> ...] <b>issue</b> <i>IDENTIFIER</i> [<i>ALTNAME</i> ...], except that no certificate is issued or renewed. The exit code reflects existence and validity of the certificate.</p>
<p><b>uacme</b> [<i>OPTIONS</i> ...] <b>check</b> <i>CSRFILE</i></p>
<p>Same as <b>uacme</b> [<i>OPTIONS</i> ...] <b>issue</b> <i>CSRFILE</i>, except that no certificate is issued or renewed. The exit code reflects existence and validity of the certificate.</p>
<p><b>uacme</b> [<i>OPTIONS</i> ...] <b>revoke</b> <i>CERTFILE</i> [<i>CERTKEYFILE</i>]</p>
<p>Revoke the certificate stored in <i>CERTFILE</i>. The revocation request is signed with the private key of either the certificate, when <i>CERTKEYFILE</i> is specified; or the ACME account associated with the certificate, when only <i>CERTFILE</i> is specified. In the first instance the account key and the configuration directory are not required. If successful <i>CERTFILE</i> is renamed to <i>revoked-TIMESTAMP.pem</i>. The reason code in the revocation request defaults to 0 but it can be specified by the user with <b>-r, --reason</b>.</p> <h2>ENVIRONMENT</h2>
<p><b>UACME_CAINFO</b></p>
<p>String naming a file holding one or more CA certificates to verify the ACME server with.</p>
<p><b>UACME_CAPATH</b></p>
<p>String naming a directory holding multiple CA certificates to verify the ACME server with. If libcurl is built against OpenSSL, the certificate directory must be prepared using the OpenSSL c_rehash utility.</p>
<p><b>UACME_DNS_SERVERS</b></p>
<p>Comma separated list of DNS servers to be used instead of the system default. The format of the dns servers option is <i>host[:port][,host[:port]]...</i></p>
<p><b>UACME_INTERFACE</b></p>
<p>String setting the interface name to use as outgoing network interface. The name can be an interface name, an IP address, or a hostname. If you prefer one of these, you can use the following special prefixes:</p><p><i>if!&lt;name&gt;</i></p>
<p>Interface name</p>
<p><i>host!&lt;name&gt;</i></p>
<p>IP address or hostname</p>
<p><i>ifhost!&lt;interface&gt;!&lt;host&gt;</i></p>
<p>Interface name and IP address or hostname</p> <p><b>UACME_PROXY</b></p>
<p>String holding the proxy hostname or dotted numerical IP address. A numerical IPv6 address must be written within [brackets]. To specify port number in this string, append :[port] to the end of the host name. If not specified, default to using port 1080. The proxy string may be prefixed with [scheme]:// to specify which kind of proxy is used (http://, https://, socks4://, socks4a://, socks5://, socks5h://). The proxy can also be specified with its associated credentials like for ordinary URLs in the style: <i>scheme://username:password@hostname</i></p> <h2>HOOK ENVIRONMENT</h2>
<p>The following environment variables are exported for use by the hook program:</p>
<p><b>UACME_CONFDIR</b></p>
<p>Path to <i>CONFDIR</i>, see <b>-c, --confdir</b></p>
<p><b>UACME_VERBOSE</b></p>
<p>Verbosity, see <b>-v, --verbose</b></p>
<p><b>UACME_METHOD</b>, <b>UACME_TYPE</b>, <b>UACME_IDENT</b>, <b>UACME_TOKEN</b>, <b>UACME_AUTH</b></p>
<p>Copies of the hook program arguments, see <b>-h, --hook</b></p> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>Success</p>
<p><b>1</b></p>
<p>Certificate not reissued because it is still current</p>
<p><b>2</b></p>
<p>Failure (syntax or usage error; configuration error; processing failure; unexpected error).</p> <h2>EXAMPLE HOOK SCRIPT</h2>
<p>The <i>uacme.sh</i> hook script included in the distribution can be used to automate the certificate issuance with <i>http-01</i> challenges, provided a web server for the domain being validated runs on the same machine, with webroot at /var/www</p>
 <pre>#!/bin/sh
CHALLENGE_PATH=/var/www/.well-known/acme-challenge
ARGS=5
E_BADARGS=85</pre>  <pre>if test $# -ne &quot;$ARGS&quot;
then
    echo &quot;Usage: $(basename &quot;$0&quot;) method type ident token auth&quot; 1&gt;&amp;2
    exit $E_BADARGS
fi</pre>  <pre>METHOD=$1
TYPE=$2
IDENT=$3
TOKEN=$4
AUTH=$5</pre>  <pre>case &quot;$METHOD&quot; in
    &quot;begin&quot;)
        case &quot;$TYPE&quot; in
            http-01)
                echo -n &quot;${AUTH}&quot; &gt; &quot;${CHALLENGE_PATH}/${TOKEN}&quot;
                exit $?
                ;;
            *)
                exit 1
                ;;
        esac
        ;;
    &quot;done&quot;|&quot;failed&quot;)
        case &quot;$TYPE&quot; in
            http-01)
                rm &quot;${CHALLENGE_PATH}/${TOKEN}&quot;
                exit $?
                ;;
            *)
                exit 1
                ;;
        esac
        ;;
    *)
        echo &quot;$0: invalid method&quot; 1&gt;&amp;2
        exit 1
esac</pre> <h2>BUGS</h2>
<p>If you believe you have found a bug, please create a new issue at https://github.com/ndilieto/uacme/issues with any applicable information.</p> <h2>SEE ALSO</h2>
<p><b>ualpn</b>(1)</p> <h2>AUTHOR</h2>
<p><b>uacme</b> was written by Nicola Di Lieto</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2019-2026 Nicola Di Lieto &lt;nicola.dilieto@gmail.com&gt;</p>
<p>This file is part of <b>uacme</b>.</p>
<p><b>uacme</b> is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p><b>uacme</b> is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see http://www.gnu.org/licenses/.</p>

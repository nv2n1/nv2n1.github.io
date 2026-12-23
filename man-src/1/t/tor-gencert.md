---

title: "tor-gencert(1)"
name: "tor-gencert"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tor-gencert/"
description: "tor-gencert – Generate certs and keys for Tor directory authorities"
---

<p>tor-gencert – Generate certs and keys for Tor directory authorities</p> <h2>SYNOPSIS</h2>
<pre><code>tor-gencert [-h|--help] [-v] [-r|--reuse]
    [--create-identity-key] [-i id_file] [-c cert_file] [-m
    num] [-a address:port]</code></pre><h2>DESCRIPTION</h2>
<p><b>tor-gencert</b> generates certificates and private keys for use by Tor directory authorities running the v3 Tor directory protocol, as used by Tor 0.2.0 and later. If you are not running a directory authority, you don’t need to use tor-gencert.</p>
<p>Every directory authority has a long term authority <i>identity</i> <i>key</i> (which is distinct from the identity key it uses as a Tor server); this key should be kept offline in a secure location. It is used to certify shorter-lived <i>signing</i> <i>keys</i>, which are kept online and used by the directory authority to sign votes and consensus documents.</p>
<p>After you use this program to generate a signing key and a certificate, copy those files to the keys subdirectory of your Tor process, and send Tor a SIGHUP signal. DO NOT COPY THE IDENTITY KEY.</p> <h2>OPTIONS</h2>
<p><b>-v</b></p>
<p>Display verbose output.</p>
<p><b>-h</b> or <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-r</b> or <b>--reuse</b></p>
<p>Generate a new certificate, but not a new signing key. This can be used to change the address or lifetime associated with a given key.</p>
<p><b>--create-identity-key</b></p>
<p>Generate a new identity key. You should only use this option the first time you run tor-gencert; in the future, you should use the identity key that’s already there.</p>
<p><b>-i</b> <i>FILENAME</i></p>
<p>Read the identity key from the specified file. If the file is not present and --create-identity-key is provided, create the identity key in the specified file. Default: &quot;./authority_identity_key&quot;</p>
<p><b>-s</b> <i>FILENAME</i></p>
<p>Write the signing key to the specified file. Default: &quot;./authority_signing_key&quot;</p>
<p><b>-c</b> <i>FILENAME</i></p>
<p>Write the certificate to the specified file. Default: &quot;./authority_certificate&quot;</p>
<p><b>-m</b> <i>NUM</i></p>
<p>Number of months that the certificate should be valid. Default: 12.</p>
<p><b>--passphrase-fd</b> <i>FILEDES</i></p>
<p>Filedescriptor to read the passphrase from. Ends at the first NUL or newline. Default: read from the terminal.</p>
<p><b>-a</b> <i>address</i>:<i>port</i></p>
<p>If provided, advertise the address:port combination as this authority’s preferred directory port in its certificate. If the address is a hostname, the hostname is resolved to an IP before it’s published.</p> <h2>BUGS</h2>
<p>This probably doesn’t run on Windows. That’s not a big issue, since we don’t really want authorities to be running on Windows anyway.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tor/">tor</a></b>(1)</p>
<p>See also the &quot;dir-spec.txt&quot; file, distributed with Tor.</p> <h2>AUTHOR</h2>
<p><b>Tor Project, Inc.</b></p>
<p>Author.</p>

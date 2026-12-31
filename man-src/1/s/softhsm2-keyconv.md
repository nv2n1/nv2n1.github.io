---

title: "softhsm2-keyconv(1)"
name: "softhsm2-keyconv"
section: "1"
letter: "s"
url: "/docs/linux/man/1-softhsm2-keyconv/"
description: "softhsm2-keyconv – converting from BIND to PKCS#8 key file format"
---

<p>softhsm2-keyconv – converting from BIND to PKCS#8 key file format</p> <h2>SYNOPSIS</h2>
<pre><code>softhsm2-keyconv --in path --out path [--pin PIN]</code></pre><h2>DESCRIPTION</h2>
<p><b>softhsm2-keyconv</b> can convert BIND .private-key files to the PKCS#8 file format. This is so that you can import the PKCS#8 file into libsofthsm using the command <b>softhsm2-util</b>. If you have another file format, then <b>openssl</b> probably can help you to convert it into the PKCS#8 file format.</p> <h2>OPTIONS</h2>
<p><b>--help, <b>-h</b></b> Shows the help screen.</p>
<dl> 
<dt><b>--in <i>path</i></b></dt> 
<dd>The <i>path</i> to the input file.</dd> 
<dt><b>--out <i>path</i></b></dt> 
<dd>The <i>path</i> to the output file.</dd> 
<dt><b>--pin <i>PIN</i></b></dt> 
<dd>The <i>PIN</i> will be used to encrypt the PKCS#8 file. If not given then the PKCS#8 file will be unencrypted.</dd> 
<dt><b>--version, <b>-v</b></b></dt> 
<dd>Show the version info.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command can be used to convert a BIND .private-key file to a PKCS#8 file:</p>
 <pre>softhsm2-keyconv --in Kexample.com.+007+05474.private \
--out rsa.pem</pre> <h2>AUTHORS</h2>
<p>Written by Rickard Bellgrim, Francis Dupont, René Post, and Roland van Rijswijk.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-softhsm2-migrate/">softhsm2-migrate</a></i>(1), <i><a href="/docs/linux/man/1-softhsm2-util/">softhsm2-util</a></i>(1), <i><a href="/docs/linux/man/5-softhsm2-conf/">softhsm2.conf</a></i>(5), <i>openssl</i>(1), <i>named</i>(1), <i><a href="/docs/linux/man/1-dnssec-keygen/">dnssec-keygen</a></i>(1), <i><a href="/docs/linux/man/1-dnssec-signzone/">dnssec-signzone</a></i>(1)</p>

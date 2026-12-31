---

title: "tpmtoken_import(1)"
name: "tpmtoken_import"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tpmtoken_import/"
description: "tpmtoken_import – import an X.509 certficate and/or an RSA key pair into the user's TPM PKCS#11 data store"
---

<p><br/>
TPM Management - tpmtoken_import
</p><h2>NAME</h2>
<p>tpmtoken_import - import an X.509 certficate and/or an RSA key pair into the user's TPM PKCS#11 data store</p> <h2>SYNOPSIS</h2>
<pre><code>tpmtoken_import [ OPTION ] FILE</code></pre><h2>DESCRIPTION</h2>
<p><b>tpmtoken_import</b> imports a PEM formatted representation of an X.509 certificate and/or an RSA key contained in FILE.</p>
<p>Importing an X.509 certificate creates an X.509 Public Key Certificate PKCS#11 object and also an RSA Public Key PKCS#11 object using the RSA public key contained in the certificate. The certificate's key must be an RSA key in order for the certificate to be successfully processed by this command.</p>
<p>Importing an RSA key creates an RSA Public Key and an RSA Private Key PKCS#11 object. In order to associate the RSA PKCS#11 objects with an X.509 Public Key Certificate PKCS#11 object, the RSA PKCS#11 objects must have a subject name and key identifier associated with them. This can be accomplished by supplying the corresponding X.509 certificate as an optional command parameter.</p>
<p>The input can contain PEM formatted representations of both an X.509 certificate and an RSA key. If both representations are present then an X.509 Public Key Certificate PKCS#11 object, an RSA Public Key PKCS#11 object and an RSA Private Key PKCS#11 object are created.</p>

<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display command usage info.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display command version info.</dd> 
<dt><b>-l</b>, <b>--log</b> [none|error|info|debug]</dt> 
<dd>Set logging level.</dd> 
<dt><b>-i</b>, <b>--idfile</b> FILE</dt> 
<dd>Use FILE as the PEM formatted X.509 certificate input used to obtain the subject and id attributes</dd> 
<dt><b>-k</b>, <b>--token</b> STRING</dt> 
<dd>Use STRING to identify the label of the PKCS#11 token to be used</dd> 
<dt><b>-n</b>, <b>--name</b> STRING</dt> 
<dd>Use STRING as the label for the imported object(s)</dd> 
<dt><b>-p</b>, <b>--public</b></dt> 
<dd>Import the object(s) as a public object</dd> 
<dt><b>-t</b>, <b>--type</b> key|cert</dt> 
<dd>Import only the specified object type</dd> 
<dt><b>-y</b>, <b>--yes</b></dt> 
<dd>Assume an answer of yes for any confirmation prompts that would normally be asked  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tpmtoken_init/">tpmtoken_init</a></b>(1), <b><a href="/docs/linux/man/1-tpmtoken_setpasswd/">tpmtoken_setpasswd</a></b>(1), <b><a href="/docs/linux/man/1-tpmtoken_objects/">tpmtoken_objects</a></b>(1), <b><a href="/docs/linux/man/1-tpmtoken_protect/">tpmtoken_protect</a></b>(1)</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;trousers-users@lists.sourceforge.net&gt;</p>

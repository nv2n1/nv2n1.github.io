---

title: "sbsiglist(1)"
name: "sbsiglist"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sbsiglist/"
description: "sbsiglist – Create EFI_SIGNATURE_LIST signature databases"
---

<p>sbsiglist – Create EFI_SIGNATURE_LIST signature databases</p> <h2>SYNOPSIS</h2>
<pre><code>sbsiglist [options] --owner &lt;guid&gt; --type &lt;type&gt; &lt;sig-file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Create an EFI_SIGNATURE_LIST from a signature file Options:</p>
<dl> 
<dt><b>--owner</b> &lt;guid&gt;</dt> 
<dd>Signature owner GUID</dd> 
<dt><b>--type</b> &lt;type&gt;</dt> 
<dd>Signature type. One of: x509 sha256</dd> 
<dt><b>--output</b> &lt;file&gt;</dt> 
<dd>write signed data to &lt;file&gt; (default &lt;sig-file&gt;.siglist)</dd>
</dl>

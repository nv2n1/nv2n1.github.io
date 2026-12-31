---

title: "sbsign(1)"
name: "sbsign"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sbsign/"
description: "sbsign – UEFI secure boot signing tool"
---

<p>sbsign – UEFI secure boot signing tool</p> <h2>SYNOPSIS</h2>
<pre><code>sbsign [options] --key &lt;keyfile&gt; --cert &lt;certfile&gt; &lt;efi-boot-image&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Sign an EFI boot image for use with secure boot.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--engine</b> &lt;eng&gt;</dt> 
<dd>use the specified engine to load the key</dd> 
<dt><b>--key</b> &lt;keyfile&gt;</dt> 
<dd>signing key (PEM-encoded RSA private key)</dd> 
<dt><b>--cert</b> &lt;certfile&gt;</dt> 
<dd>certificate (x509 certificate)</dd>
</dl>
<p><b>--addcert</b> &lt;addcertfile&gt; additional intermediate certificates in a file</p>
<dl> 
<dt><b>--detached</b></dt> 
<dd>write a detached signature, instead of a signed binary</dd> 
<dt><b>--output</b> &lt;file&gt;</dt> 
<dd>write signed data to &lt;file&gt; (default &lt;efi-boot-image&gt;.signed, or &lt;efi-boot-image&gt;.pk7 for detached signatures)</dd>
</dl>

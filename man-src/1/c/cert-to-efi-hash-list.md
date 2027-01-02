---
title: "cert-to-efi-hash-list(1)"
name: "cert-to-efi-hash-list"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cert-to-efi-hash-list/"
description: "cert-to-efi-hash-list – tool for converting openssl certificates to EFI signature hash revocation lists"
---

<p>cert-to-efi-hash-list – tool for converting openssl certificates to EFI signature hash revocation lists</p> <h2>SYNOPSIS</h2>
<pre><code>cert-to-efi-hash-list [-g &lt;guid&gt;][-t &lt;timestamp&gt;][-s &lt;hash&gt;] &lt;crt file&gt; &lt;efi sig list file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Take an input X509 certificate (in PEM format) and convert it to an EFI signature hash list file containing only that single certificate</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-g</b> &lt;guid&gt;</dt> 
<dd>Use &lt;guid&gt; as the owner of the signature. If this is not supplied, an all zero guid will be used</dd> 
<dt><b>-s</b> &lt;hash&gt;</dt> 
<dd>Use SHA&lt;hash&gt; hash algorithm (256, 384, 512)</dd> 
<dt><b>-t</b> &lt;timestamp&gt;</dt> 
<dd>Time of Revocation for hash signature</dd>
<dd>Set to 0 if not specified meaning revoke for all time.</dd></dl> <h2>NOTE</h2>
<p>Signature revocation hashes are only implemented in UEFI 2.4 and up</p> <h2>EXAMPLES</h2>
<p>To take a standard X509 certificate in PEM format and produce an output EFI signature list file, simply do</p>
<p>cert-to-efi-hash-list PK.crt PK.esl</p>
<p>Note that the format of EFI signature list files is such that they can simply be concatenated to produce a file with multiple signatures:</p>
<p>cat PK1.esl PK2.esl &gt; PK.esl</p>
<p>If your platform has a setup mode key manipulation ability, the keys will often only be displayed by GUID, so using the -g option to give your keys recognisable GUIDs will be useful if you plan to manage lots of keys.</p> <h2>SEE ALSO</h2>
<p>sign-efi-sig-list(1) for details on how to create an authenticated update to EFI secure variables when the EFI system is in user mode.</p>

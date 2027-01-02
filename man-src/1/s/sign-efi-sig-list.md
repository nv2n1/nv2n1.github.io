---
title: "sign-efi-sig-list(1)"
name: "sign-efi-sig-list"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sign-efi-sig-list/"
description: "sign-efi-sig-list – signing tool for secure variables as EFI Signature Lists"
---

<p>sign-efi-sig-list – signing tool for secure variables as EFI Signature Lists</p> <h2>SYNOPSIS</h2>
<pre><code>sign-efi-sig-list [-r] [-m] [-a] [-g &lt;guid&gt;] [-o] [-t &lt;timestamp&gt;] [-i &lt;infile&gt;] [-c &lt;crt file&gt;] [-k &lt;key file&gt;] [-e &lt;engine&gt;] &lt;var&gt; &lt;efi sig list file&gt; &lt;output file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Produce an output file with an authentication header for direct update to a secure variable. This output may be signed by the usual keys directly or may be split for external signing using the <b>-o</b> and <b>-i</b> options.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b></dt> 
<dd>the certificate is rsa2048 rather than x509 [UNIMPLEMENTED]</dd> 
<dt><b>-m</b></dt> 
<dd>Use a monotonic count instead of a timestamp [UNIMPLEMENTED]</dd> 
<dt><b>-a</b></dt> 
<dd>Prepare the variable for APPEND_WRITE rather than replacement</dd> 
<dt><b>-o</b></dt> 
<dd>Do not sign, but output a file of the exact bundle to be signed</dd> 
<dt><b>-t</b> &lt;timestamp&gt;</dt> 
<dd>Use &lt;timestamp&gt; as the timestamp of the timed variable update If not present, then the timestamp will be taken from system time. Note you must use this option when doing detached signing otherwise the signature will be incorrect because of timestamp mismatches.</dd> 
<dt><b>-i</b> &lt;infile&gt;</dt> 
<dd>take a detached signature (in PEM format) of the bundle produced by <b>-o</b> and complete the creation of the update</dd> 
<dt><b>-g</b> &lt;guid&gt;</dt> 
<dd>Use &lt;guid&gt; as the signature owner GUID</dd> 
<dt><b>-c</b> &lt;crt&gt;</dt> 
<dd>&lt;crt&gt; is the file containing the signing certificate in PEM format</dd> 
<dt><b>-k</b> &lt;key&gt;</dt> 
<dd>&lt;key&gt; is the file containing the key for &lt;crt&gt; in PEM format</dd> 
<dt><b>-e</b> &lt;engine&gt;</dt> 
<dd>Use openssl engine &lt;engine&gt; for the private key</dd>
</dl> <h2>EXAMPLES</h2>
<p>To sign a simple append update to db which has been prepared as an EFI Signature List in DB.esl and output the result with the authentication header in DB.auth</p>
<p>sign-efi-sig-list -a -c KEK.crt -k KEK.key db DB.esl DB.auth</p>
<p>To do a detached signature in the same way</p>
<p>sign-efi-sig-list -a -t 'Jul 21 09:39:37 BST 2012' -o db DB.esl DB.forsig</p>
<p>Now sign the DB.forsig file in the standard openssl way. Note that the standards require sha256 as the signature algorithm</p>
<p>openssl smime -sign -binary -in DB.forsig -out DB.signed -signer KEK.crt -inkey KEK.key -outform DER -md sha256</p>
<p>Which produces a detached PKCS7 signature in DB.signed. Now feed this back into the program remembering to keep the same timestamp (and the -a flag):</p>
<p>sign-efi-sig-list -a -i DB.signed -t 'Jul 21 09:39:37 BST 2012' db DB.auth</p>
<p>To delete a key, simply sign an empty EFI signature list file, so to produce an variable update that will delete the PK:</p>
<p>&gt; null.esl</p>
<p>And then sign it in the standard way (must not be an append write update):</p>
<p>sign-efi-sig-list -c PK.crt -k PK.key PK null.esl PK.auth</p>
<p>Once you have the .auth file conveyed to the UEFI platform, you can use the UpdateVars.efi program to apply it</p>
<p>UpdateVars [-a] db DB.auth</p>
<p>Where the -a flag must be present if the DB.auth file was created as an append write update and absent if its replacing the variable.</p> <h2>SEE ALSO</h2>
<p>cert-to-efi-sig-list(1) for details on how to produce EFI signature lists.</p>

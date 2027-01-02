---
title: "efi-updatevar(1)"
name: "efi-updatevar"
section: "1"
letter: "e"
url: "/docs/linux/man/1-efi-updatevar/"
description: "efi-updatevar – tool for updating secure variables"
---

<p>efi-updatevar – tool for updating secure variables</p> <h2>SYNOPSIS</h2>
<pre><code>efi-updatevar: [-a] [-e] [-d &lt;list&gt;[-&lt;entry&gt;]] [-k &lt;key&gt;] [-g &lt;guid&gt;] [-b &lt;file&gt;|-f &lt;file&gt;|-c file] &lt;var&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Takes a variety of input files and adds them to one of the UEFI secure boot signature or key databases.</p>
<p>Note that the efivarfs filesystem must be mounted somewhere on the box and efi-updatevars must have the ability to write to the files (this usually means it must run as root).</p>
<p>Manipulate the UEFI key database via the efivarfs filesystem</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>append a value to the variable instead of replacing it</dd> 
<dt><b>-e</b></dt> 
<dd>use EFI Signature List instead of signed update (only works in Setup Mode</dd> 
<dt><b>-b</b> &lt;binfile&gt;</dt> 
<dd>Add hash of &lt;binfile&gt; to the signature list</dd> 
<dt><b>-f</b> &lt;file&gt;</dt> 
<dd>Add or Replace the key file (.esl or .auth) to the &lt;var&gt;</dd> 
<dt><b>-c</b> &lt;file&gt;</dt> 
<dd>Add or Replace the x509 certificate to the &lt;var&gt; (with &lt;guid&gt; if provided)</dd> 
<dt><b>-g</b> &lt;guid&gt;</dt> 
<dd>Optional &lt;guid&gt; for the X509 Certificate</dd> 
<dt><b>-k</b> &lt;key&gt;</dt> 
<dd>Secret key file for authorising User Mode updates</dd> 
<dt><b>-d</b> &lt;list&gt;[-&lt;entry&gt;]</dt> 
<dd>Delete the signature list &lt;list&gt; (or just a single &lt;entry&gt; within the list)</dd> 
<dt><b>--engine</b> &lt;eng&gt;</dt> 
<dd>Use engine &lt;eng&gt; for private key</dd>
</dl> <h2>EXAMPLES</h2>
<p>Assuming you own your own platform key and have the PK.auth and noPK.auth files which go with it, you can programmatically move the system out of User Mode by doing</p>
<p>efi-updatevar -f noPK.auth PK</p>
<p>and put it back again with</p>
<p>efi-updatevar -f PK.auth PK</p>
<p>To add the hash of an efi binary bin.efi to db in Setup Mode do</p>
<p>efi-updatevar -b bin.efi db</p>
<p>And to append an EFI signature list append.esl to db in Setup Mode do</p>
<p>efi-updatevar -a -e append.esl db</p>
<p>To add your key (KEK.crt) to the Key Exchange Key in User Mode, assuming the private part of the platform key is in PK.key, do</p>
<p>efi-updatevar -a -c KEK.crt -k PK.key KEK</p>
<p>To add certificate DB.crt to db in User Mode assuming the private part of the Key Exchange Key (KEK) is in KEK.key do</p>
<p>efi-updatevar -a -c DB.crt -k KEK.key db</p>
<p>To replace the old platform key (PK) with a new one in newPK.crt in User Mode assuming the private part of the old platform key is in PK.key, do</p>
<p>efi-updatevar -c newPK.crt -k PK.key db</p>
<p>To delete the private key, tipping the platform from User Mode to Setup Mode, do</p>
<p>efi-updatevar -d 0 -k PK.key PK</p>
<p>And to put the private key back again (in Setup Mode) do</p>
<p>efi-updatevar -c PK.crt -k PK.key PK</p>

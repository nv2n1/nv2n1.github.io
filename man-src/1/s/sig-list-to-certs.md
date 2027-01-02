---
title: "sig-list-to-certs(1)"
name: "sig-list-to-certs"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sig-list-to-certs/"
description: "sig-list-to-certs – tool for converting EFI signature lists back to openssl certificates"
---

<p>sig-list-to-certs – tool for converting EFI signature lists back to openssl certificates</p> <h2>SYNOPSIS</h2>
<pre><code>sig-list-to-certs &lt;efi sig list file&gt; &lt;cert file base name&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Takes &lt;efi sig list file&gt; and converts it to a set of DER format openssl certificates in &lt;cert file base name&gt;.n (where n runs from 0 to the number of certificates in the file)</p> <h2>EXAMPLES</h2>
<p>To see what certificates your UEFI system currently has, you can run the dmpstore command to print them to a file</p>
<p>dmpstore PK &gt; PK.uc16</p>
<p>This file isn't readily readable on a standard unix system because it's in UC-16 format, so convert it to ordinary text</p>
<p>iconv -f utf-16 PK.uc16 &gt; PK.txt</p>
<p>Now remove the header which says something like</p>
<p> <br/> Dump Variable pk <br/> Variable NV+RT+BS 'Efi:PK' DataSize = 2DA</p>
<p>Leaving only the hex dump. This can then be converted to an EFI signature list by xxd</p>
<p>xxd -r PK.txt &gt; PK.esl</p>
<p>and you can now extract openssl readable certificates from this</p>
<p>sig-list-to-certs PK.esl PK</p>
<p>Which will print some information like</p>
<p> <br/> X509 Header sls=730, header=0, sig=686 <br/> file PK.0: Guid 77fa9abd-0359-4d32-4d60-28f4e78f784b <br/> Written 686 bytes</p>
<p>And finally, you can see the certificate in text format</p>
<p>openssl x509 -text -inform DER -in PK.0</p>
<p>Assuming it's an X509 certificate</p>

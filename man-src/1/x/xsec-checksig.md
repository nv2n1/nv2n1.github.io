---
title: "xsec-checksig(1)"
name: "xsec-checksig"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xsec-checksig/"
description: "xmlsec-checksig – Check a signature embedded in an XML file"
---

<p>xmlsec-checksig – Check a signature embedded in an XML file</p> <h2>SYNOPSIS</h2>
<pre><code>xmlsec-checksig [-s] [-h string] [-x] [-d ns-uri name]
[-i] [--id name] input</code></pre><h2>DESCRIPTION</h2>
<p><b>xmlsec-checksig</b> checks a digital signature embedded in an XML file using the Apache XML Security for C++ library. It reads the XML document to check from the provided <i>input</i> file and expects the signature to follow the XML Digital Signature and Encryption specifications.</p> <h2>OPTIONS</h2>
<p>Note that each option must be given as a separate argument.</p>
<dl> 
<dt><b>--hmackey</b> <i>string</i>, <b>-h</b> <i>string</i></dt> 
<dd>Use the HMAC key specified by <i>string</i>.</dd> 
<dt><b>--id</b> <i>name</i></dt> 
<dd>Use the attribute id with name <i>name</i>. To also specify the namespace, use <b>--idns</b> instead.</dd> 
<dt><b>--idns</b> <i>ns-uri</i> <i>name</i>, <b>-d</b> <i>ns-uri</i> <i>name</i></dt> 
<dd>Use the attribute id specified by the namespace URI <i>ns-uri</i> and the name <i>name</i>.</dd> 
<dt><b>--interop</b>, <b>-i</b></dt> 
<dd>Use the interop resolver for the Baltimore interop examples.</dd> 
<dt><b>--skiprefs</b>, <b>-s</b></dt> 
<dd>Skip checking references and only check the signature.</dd> 
<dt><b>--xsecresolver</b>, <b>-x</b></dt> 
<dd>Use the Apache XML Security for C++ test XMLDSig URI resolver.</dd>
</dl> <h2>RETURN STATUS</h2>
<p><b>xmlsec-checksig</b> exits with status 0 if the signature is valid and with status 1 if the signature is not valid. If it cannot process the input file for some reason, it exits with status 2.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Russ Allbery for Debian.</p> <h2>MANUAL LICENSE</h2>
<p>The authors hereby relinquish any claim to any copyright that they may have in this work, whether granted under contract or by operation of law or international treaty, and hereby commit to the public, at large, that they shall not, at any time in the future, seek to enforce any copyright in this work against any person or entity, or prevent any person or entity from copying, publishing, distributing or creating derivative works of this work.</p>

---
title: "xsec-templatesign(1)"
name: "xsec-templatesign"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xsec-templatesign/"
description: "xmlsec-templatesign – Sign a template XML signature file"
---

<p>xmlsec-templatesign – Sign a template XML signature file</p> <h2>SYNOPSIS</h2>
<pre><code>xmlsec-templatesign [-s distinguished-name] [-h string] [-c]
(-d | -e | -r) private-key password input</code></pre><h2>DESCRIPTION</h2>
<p><b>xmlsec-templatesign</b> signs a template XML signature file using the Apache XML Security for C++ library. The resulting signed file is printed to standard output. The signing key is specified with one of <b>-d</b> (for a DSA key), <b>-e</b> (for an EC key), or <b>-r</b> (for an RSA key). The key must be stored in a PEM-encoded file, and the password for that file must be given on the command line.</p> <h2>OPTIONS</h2>
<p>Note that each option must be given as a separate argument.</p>
<dl> 
<dt><b>--dsakey</b>, <b>-d</b></dt> 
<dd>The provided <i>private-key</i> file is a PEM-encoded DSA private key.</dd> 
<dt><b>--eckey</b>, <b>-e</b></dt> 
<dd>The provided <i>private-key</i> file is a PEM-encoded EC private key.</dd> 
<dt><b>--rsakey</b>, <b>-r</b></dt> 
<dd>The provided <i>private-key</i> file is a PEM-encoded RSA private key.</dd> 
<dt><b>--clearkeys</b>, <b>-c</b></dt> 
<dd>Clear out any current KeyInfo elements in the file.</dd> 
<dt><b>--hmackey</b> <i>string</i>, <b>-h</b> <i>string</i></dt> 
<dd>Use the HMAC key specified by <i>string</i>.</dd> 
<dt><b>--x509subjectname</b> <i>name</i>, <b>-s</b> <i>name</i></dt> 
<dd>The provided <i>name</i> will be set as SubjectName in X.509.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Russ Allbery for Debian.</p> <h2>MANUAL LICENSE</h2>
<p>The authors hereby relinquish any claim to any copyright that they may have in this work, whether granted under contract or by operation of law or international treaty, and hereby commit to the public, at large, that they shall not, at any time in the future, seek to enforce any copyright in this work against any person or entity, or prevent any person or entity from copying, publishing, distributing or creating derivative works of this work.</p>

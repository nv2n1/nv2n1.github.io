---
title: "xsec-c14n(1)"
name: "xsec-c14n"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xsec-c14n/"
description: "xmlsec-c14n – Canonicalize an XML file"
---

<p>xmlsec-c14n – Canonicalize an XML file</p> <h2>SYNOPSIS</h2>
<pre><code>xmlsec-c14n [-n] [-x] [-1.1] [-id id] input</code></pre><h2>DESCRIPTION</h2>
<p><b>xmlsec-c14n</b> canonicalizes an XML document following the W3C Canonical XML Recommendation. By default, it uses version 1.0, but it can use version 1.1 with the <b>-1.1</b> flag and Exclusive XML Canonicalization 1.0 with the <b>-x</b> flag.</p>
<p>The source XML document is read from the provided <i>input</i> file, and the canonicalized version is written to standard output.</p> <h2>OPTIONS</h2>
<p>Note that each option must be given as a separate argument.</p>
<dl> 
<dt><b>-n</b></dt> 
<dd>Do not include XML comments in the output.</dd> 
<dt><b>-x</b></dt> 
<dd>Canonicalize to the Exclusive XML Canonicalization 1.0 Recommendation instead of the default.</dd> 
<dt><b>-1.1</b></dt> 
<dd>Canonicalizae to the Canonical XML 1.1 Recommendation instead of the default.</dd> 
<dt><b>-id</b> <i>id</i></dt> 
<dd>Rather than canonicalizing the entire input document, canonicalize and output only the subtree rooted at the node identified by <i>id</i>.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Russ Allbery for Debian.</p> <h2>MANUAL LICENSE</h2>
<p>The authors hereby relinquish any claim to any copyright that they may have in this work, whether granted under contract or by operation of law or international treaty, and hereby commit to the public, at large, that they shall not, at any time in the future, seek to enforce any copyright in this work against any person or entity, or prevent any person or entity from copying, publishing, distributing or creating derivative works of this work.</p>

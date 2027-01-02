---
title: "xsec-txfmout(1)"
name: "xsec-txfmout"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xsec-txfmout/"
description: "xmlsec-txfmout – Output XML transforms used when validating a signature"
---

<p>xmlsec-txfmout – Output XML transforms used when validating a signature</p> <h2>SYNOPSIS</h2>
<pre><code>xmlsec-txfmout [-s] [-o] [-r [n]] [-n] input</code></pre><h2>DESCRIPTION</h2>
<p><b>xmlsec-txfmout</b> outputs the results of various transforms that are used when verifying signatures on an XML document. By default, the output is sent to standard output.</p> <h2>OPTIONS</h2>
<p>Note that each option must be given as a separate argument.</p>
<dl> 
<dt><b>--newfiles</b>, <b>-n</b></dt> 
<dd>Create a new output file for each reference or SignedInfo. This should be specified in conjunction with <b>-o</b>. The file names will be formed by appending &quot;.&quot; and a number.</dd> 
<dt><b>--out</b> <i>file</i>, <b>-o</b> <i>file</i></dt> 
<dd>Instead of printing the transform results to standard output, write them to the specified file.</dd> 
<dt><b>--references</b> [<i>num</i>], <b>-r</b> [<i>num</i>]</dt> 
<dd>Output only references. If <i>num</i> is given, it specifies a single numbered reference to output.</dd> 
<dt><b>--signedinfo</b>, <b>-s</b></dt> 
<dd>Output canonicalized SignedInfo only.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Russ Allbery for Debian.</p> <h2>MANUAL LICENSE</h2>
<p>The authors hereby relinquish any claim to any copyright that they may have in this work, whether granted under contract or by operation of law or international treaty, and hereby commit to the public, at large, that they shall not, at any time in the future, seek to enforce any copyright in this work against any person or entity, or prevent any person or entity from copying, publishing, distributing or creating derivative works of this work.</p>

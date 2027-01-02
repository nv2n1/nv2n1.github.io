---
title: "xsec-xtest(1)"
name: "xsec-xtest"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xsec-xtest/"
description: "xmlsec-xtest – Perform run-time tests of the XML Security library"
---

<p>xmlsec-xtest – Perform run-time tests of the XML Security library</p> <h2>SYNOPSIS</h2>
<pre><code>xmlsec-xtest [--help] [-p]</code></pre><h2>DESCRIPTION</h2>
<p><b>xmlsec-xtest</b> performs a set of run-time tests against the Apache XML Security for C++ library. This is rarely of interest to a user of the library, but it can be used as a sanity check to ensure that the library is working properly.</p> <h2>OPTIONS</h2>
<p>Note that the single-character options must still occur as separate options on the command line. In other words, <b>-pe</b> to specify both the <b>-p</b> and <b>-e</b> options is not allowed.</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print out usage information and exit.</dd> 
<dt><b>--print-docs</b>, <b>-p</b></dt> 
<dd>Print out the test documents while running each test.</dd> 
<dt><b>--encryption-only</b>, <b>-e</b></dt> 
 
<dt><b>--encryption-unit-only</b>, <b>-u</b></dt> 
 
<dt><b>--signature-only</b>, <b>-s</b></dt> 
 
<dt><b>--signature-unit-only</b>, <b>-t</b></dt> 
 
<dt><b>--xkms-only</b>, <b>-x</b></dt> 
<dd>By default, <b>xmlsec-xtest</b> runs all of the tests. One of these options may be specified to run only that set of tests. All of these options are mutually exclusive; at most one of them should be specified.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Russ Allbery for Debian.</p> <h2>MANUAL LICENSE</h2>
<p>The authors hereby relinquish any claim to any copyright that they may have in this work, whether granted under contract or by operation of law or international treaty, and hereby commit to the public, at large, that they shall not, at any time in the future, seek to enforce any copyright in this work against any person or entity, or prevent any person or entity from copying, publishing, distributing or creating derivative works of this work.</p>

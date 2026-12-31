---
title: "siggen(8)"
name: "siggen"
section: "8"
letter: "s"
url: "/docs/linux/man/8-siggen/"
description: "siggen – signature gathering utility for Tripwire"
---

<p>siggen – signature gathering utility for Tripwire</p> <h2>SYNOPSIS</h2>
<pre><code>siggen [ -t|--terse ] [ -h|--hexadecimal ] [ -a|--all ] [ -C|--CRC32 ] [ -S|--SHA ] [ -h|--HAVAL ] file1,,,</code></pre><h2>DESCRIPTION</h2>
<p><b>siggen</b> is a utility that displays the hash function values for the specified files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b><i>, </i><b>--terse</b></dt> 
<dd>Terse mode. Prints requested hashes for a given file on one line, delimited by spaces, with no extraneous information.</dd> 
<dt><b>-h</b><i>, </i><b>--hexadecimal</b></dt> 
<dd>Display results in hexadecimal rather than base64 notation.</dd> 
<dt><b>-a</b><i>, </i><b>--all</b></dt> 
<dd>Display all hash function values (default).</dd> 
<dt><b>-C</b><i>, </i><b>--CRC32</b></dt> 
<dd>Display CRC-32, POSIX 1003.2 compliant 32-bit Cyclic Redundancy Check.</dd> 
<dt><b>-M</b><i>, </i><b>--MD5</b></dt> 
<dd>Display MD5, the RSA Data Security, Inc. Message Digest Algorithm.</dd> 
<dt><b>-S</b><i>, </i><b>--SHA</b></dt> 
<dd>Display SHA, <i>Tripwire</i>'s implementation of the NIST Secure Hash Standard, SHS (NIST FIPS 180).</dd> 
<dt><b>-H</b><i>, </i><b>--HAVAL</b></dt> 
<dd>Display Haval value, a 128-bit hash code.</dd> 
<dt><i>file1</i> [ <i>file2... </i>]</dt> 
<dd>List of filesystem objects for which to display values.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>siggen</b> exits 0 on success, 1 on error.</p> <h2>VERSION INFORMATION</h2>
<p>This man page describes <b>siggen</b> version 2.4.</p> <h2>AUTHORS</h2>
<p>Tripwire, Inc.</p> <h2>COPYING PERMISSIONS</h2>
<p>Permission is granted to make and distribute verbatim copies of this man page provided the copyright notice and this permission notice are preserved on all copies.</p>
<p>Permission is granted to copy and distribute modified versions of this man page under the conditions for verbatim copying, provided that the entire resulting derived work is distributed under the terms of a permission notice identical to this one.</p>
<p>Permission is granted to copy and distribute translations of this man page into another language, under the above conditions for modified versions, except that this permission notice may be stated in a translation approved by Tripwire, Inc.</p>
<p>Copyright 2000-2018 Tripwire, Inc. Tripwire is a registered trademark of Tripwire, Inc. in the United States and other countries. All rights reserved.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-twintro/">twintro</a></b>(8), <b><a href="/docs/linux/man/8-tripwire/">tripwire</a></b>(8), <b><a href="/docs/linux/man/8-twadmin/">twadmin</a></b>(8), <b><a href="/docs/linux/man/8-twprint/">twprint</a></b>(8), <b><a href="/docs/linux/man/4-twconfig/">twconfig</a></b>(4), <b><a href="/docs/linux/man/4-twpolicy/">twpolicy</a></b>(4), <b><a href="/docs/linux/man/5-twfiles/">twfiles</a></b>(5)</p>

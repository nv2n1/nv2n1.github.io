---
title: "mtbl_dump(1)"
name: "mtbl_dump"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mtbl_dump/"
description: "mtbl_dump – print key-value entries from an MTBL file"
---

<p>mtbl_dump – print key-value entries from an MTBL file</p> <h2>SYNOPSIS</h2>
<pre><code>mtbl_dump [-s] [-x] [-k ABCD] [-v ABCD] [-K #] [-V #] FILE</code></pre><h2>DESCRIPTION</h2>
<p><b>mtbl_dump</b>(1) prints all key-value entries from an MTBL file to stdout, in file order.</p>
<p>By default, each entry is printed on its own line, with double quotes surrounding the key and the value, with a single space character separating the two. Unprintable characters and embedded double quote characters are escaped using the Python string literal syntax.</p>
<p>With the <b>-x</b> option, each entry is printed on its own line, formatted as an 8 digit hex length, colon, the hex digit pairs separated by a dash, for each of the key and value. Examples:</p>
 <pre><b>0000006:00-02-61-63-08-64 00000003:f2-e9-e4</b>
<b>00000004:03-01-2d-00 00000000:</b></pre> <p>The <i>-k</i> and <i>-v</i> options take as arguments a prefix as a hex-string with no embedded punctuation. For example, <b>-k &quot;00ab&quot;</b> is legal, <b>-v &quot;00-ab&quot;</b> is illegal. With the <b>-k</b> option, only entries whose key matches the prefix will be printed. With the <b>-v</b> option, only entries whose value matches the prefix will be printed.</p>
<p>The <i>-K</i> AND <i>-V</i> options take as arguments a positive integer which specifies the minimum length of the key or value, respectfully.</p>
<p><i>-k</i>, <i>-v</i>, <i>-K</i>, and <i>-V</i> can all be specified, and only entries that match all will be printed.</p> <h2>OPTIONS</h2>
<p><b>-s</b></p>
<p>Silent mode (don’t output anything). Useful for benchmarking.</p>
<p><b>-x</b></p>
<p>Use hex mode output, described above.</p>
<p><b>-k</b></p>
<p>Match on a key prefix, described above.</p>
<p><b>-v</b></p>
<p>Match on a value prefix, described above.</p>
<p><b>-K</b></p>
<p>Match on a key prefix by minimal length, described above.</p>
<p><b>-V</b></p>
<p>Match on a value prefix by minimal length, described above.</p>

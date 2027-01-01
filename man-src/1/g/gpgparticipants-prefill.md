---
title: "gpgparticipants-prefill(1)"
name: "gpgparticipants-prefill"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpgparticipants-prefill/"
description: "gpgparticipants-prefill – insert checksum-digits in a gpgparticicpants' form"
---

<p>gpgparticipants-prefill – insert checksum-digits in a gpgparticicpants' form</p> <h2>SYNOPSIS</h2>
<pre><code>gpgparticipants-prefill [OPTIONS] EMPTYLIST FILLEDLIST</code></pre><h2>DESCRIPTION</h2>
<p><b>gpgparticipants-prefill</b> takes a file produced by <b>gpgparticipants</b> (<i>EMPTYLIST</i>) and tries to fill in some digits into the SHA256 field such that the resulting list actually has a SHA256 checksum that starts with those digits. In other words, it tries to produce a file that hashes to a checksum that is partially written down in the file. Whenever a match is found, a file with the digits filled in is written to <i>FILLEDLIST</i><b>.</b><i>DIGITS</i>.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print the usage text.  </dd> 
<dt><b>--fastforward</b></dt> 
<dd>If a match is found of some length, immediately jump to the next length.  </dd> 
<dt><b>--min-length</b> <i>NUM</i></dt> 
<dd>Start search with given length.  </dd> 
<dt><b>--max-length</b> <i>NUM</i></dt> 
<dd>Stop search after the given length.  </dd> 
<dt><b>--prefix</b> <i>PREFIX</i></dt> 
<dd>Only consider hex strings starting with <i>PREFIX</i>.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gpgparticipants</b>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Stefan Huber &lt;shuber@sthu.org&gt;.</p>

---
title: "ujconv(1)"
name: "ujconv"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ujconv/"
description: "ujconv – reinvented iconv(1) using Unicode::Japanese"
---

<p>ujconv -- reinvented <a href="/docs/linux/man/1-iconv/">iconv</a>(1) using Unicode::Japanese</p> <h2>SYNOPSIS</h2>
<pre><code>  ujconv [-f from_encoding] [-t to_encoding] [-s string] [files...]
  ujconv -l
  ujconv -h
  ujconv -V</code></pre><h2>VERSION</h2>
<p>ujconv 0.02</p> <h2>DESCRIPTION</h2>
<p><b>ujconv</b> is an iconv-like tool which is written in perl using Unicode::Japanese.</p>
<p><b>ujconv</b> reads text from STDIN or files, convert them, and print them to STDOUT.</p>
<p>Available options are as follows. Each options can be in short form (-f) or long form (--from):</p>
<dl> 
<dt>-f,--from <i>from_encoding</i></dt> 
<dd>Convert characters from <i>from_encoding</i>. Unlike <b>iconv</b> this option can be omitted. In that case, the encoding of the input is guessed by <b>ujconv</b>.</dd> 
<dt>-t,--to <i>to_encoding</i></dt> 
<dd>Convert characters to <i>to_encoding</i>.</dd> 
<dt>-s,--string <i>string</i></dt> 
<dd>Input from the argument string instead of file or STDIN.</dd> 
<dt>-l,--list</dt> 
<dd>List all available encodings, one name per each lines.</dd> 
<dt>-h,--help</dt> 
<dd>Print a short help message.</dd> 
<dt>-V,--version</dt> 
<dd>Print the version of <b>ujconv</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Unicode::Japanese, <b><a href="/docs/linux/man/1-piconv/">piconv</a></b>(1), <b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1), ujguess</p>

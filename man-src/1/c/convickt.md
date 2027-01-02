---
title: "convickt(1)"
name: "convickt"
section: "1"
letter: "c"
url: "/docs/linux/man/1-convickt/"
description: "convickt – convert INTERCAL files between formats"
---

<p>convickt – convert INTERCAL files between formats</p> <h2>SYNOPSIS</h2>
<pre><code>convickt incharset outcharset [paddingrule [arrayname]]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page describes the <b>convickt</b> command. Fuller documentation is available via the command <b>info convickt</b></p>
<p><b>convickt</b> converts INTERCAL programs from one character set to another; it takes input from standard input and sends its output to standard output.</p> <h2>OPTIONS</h2>
<p>For <i>incharset</i> and <i>outcharset</i></p>
<dl> 
<dt><b>atari</b></dt> 
<dd>Interpret the input as being ASCII-7 Atari syntax INTERCAL, as is used by the Atari INTERCAL-72 compiler, J-INTERCAL, and C-INTERCAL default syntax, or output in that syntax.</dd> 
<dt><b>baudot</b></dt> 
<dd>Interpret the input as being in CLC-INTERCAL's extended Baudot syntax, or output in that syntax.</dd> 
<dt><b>ebcdic</b></dt> 
<dd>Interpret the input as being in the CLC-INTERCAL dialect of EBCDIC, or output in that syntax.</dd> 
<dt><b>latin1</b></dt> 
<dd>Interpret the input as being Latin-1 Princeton syntax INTERCAL, as is used by default by CLC-INTERCAL and also readable by C-INTERCAL with the <b>-X</b> switch, or output in that syntax.</dd>
</dl>
<p>For <i>paddingrule</i></p>
<dl> 
<dt><b>zero</b></dt> 
<dd>Pad the irrelevant bits in ASCII-7 and Baudot output with zeros.</dd> 
<dt><b>printable</b></dt> 
<dd>Set the values of the irrelevant bits in ASCII-7 and Baudot output to try to cause the output to stay within character range 32-126. This option is the default. (Note that <i>paddingrule</i> is irrelevant for 8-bit character sets like Latin-1 and EBCDIC).</dd> 
<dt><b>random</b></dt> 
<dd>Pad the irrelevant bits in ASCII-7 and Baudot output with random data, except that outputing an all-bits-zero octet is avoided.</dd>
</dl> <h2>CAVEATS</h2>
<p>Not all conversions are possible, due to the character sets having different characters available. In most cases, an unconvertible or invalid character will be converted to a 0 (padded appropriately); the exception is that if a tab cannot be converted, it will instead be converted to a single space (so that INTERCAL programs still run if converted to Baudot). Using <b>atari</b> as an input or output character set will literally convert characters which differ between Atari and Princeton syntax without checking to see whether they are being used as operators or not.</p>
<p>If <i>arrayname</i> is given, then instead of outputting the converted text literally, it will be output as portable (that is, legal in INTERCAL-72, C-INTERCAL, J-INTERCAL and CLC-INTERCAL) INTERCAL that dimensions the tail array given as <i>arrayname</i> and assigns each byte of the output to an element of that array; this is mostly useful for producing Baudot text for CLC-INTERCAL-style array IO.</p> <h2>AUTHOR</h2>
<p><b>convickt</b> and this manual page were written by Alex Smith.</p>

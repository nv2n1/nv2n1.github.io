---
title: "base32(3)"
name: "base32"
section: "3"
letter: "b"
url: "/docs/linux/man/3-base32/"
description: "base32 – base32 standard encoding"
---

<p>base32 – base32 standard encoding</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require base32::core ?0.2?</p><p>package require base32 ?0.2?</p><p>::base32::encode string</p><p>::base32::decode estring</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides commands for encoding and decoding of strings into and out of the standard base32 encoding as specified in RFC 3548.</p> <h2>API</h2>
<dl> 
<dt><b>::base32::encode</b> <i>string</i></dt> 
<dd>This command encodes the given <i>string</i> in base32 and returns the encoded string as its result. The result may be padded with the character <b>=</b> to signal a partial encoding at the end of the input string.</dd> 
<dt><b>::base32::decode</b> <i>estring</i></dt> 
<dd>This commands takes the <i>estring</i> and decodes it under the assumption that it is a valid base32 encoded string. The result of the decoding is returned as the result of the command. <p>Note that while the encoder will generate only uppercase characters this decoder accepts input in lowercase as well.</p> <p>The command will always throw an error whenever encountering conditions which signal some type of bogus input, namely if</p> </dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>the input contains characters which are not valid output of a base32 encoder,</dd> 
<dt>[2]</dt> 
<dd>the length of the input is not a multiple of eight,</dd> 
<dt>[3]</dt> 
<dd>padding appears not at the end of input, but in the middle,</dd> 
<dt>[4]</dt> 
<dd>the padding has not of length six, four, three, or one characters,</dd>
</dl> <h2>CODE MAP</h2>
<p>The code map used to convert 5-bit sequences is shown below, with the numeric id of the bit sequences to the left and the character used to encode it to the right. It should be noted that the characters &quot;0&quot; and &quot;1&quot; are not used by the encoding. This is done as these characters can be easily confused with &quot;O&quot;, &quot;o&quot; and &quot;l&quot; (L).</p> <pre>	0 A    9 J   18 S   27 3
	1 B   10 K   19 T   28 4
	2 C   11 L   20 U   29 5
	3 D   12 M   21 V   30 6
	4 E   13 N   22 W   31 7
	5 F   14 O   23 X
	6 G   15 P   24 Y
	7 H   16 Q   25 Z
	8 I   17 R   26 2
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>base32</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>base32, rfc3548</p> <h2>CATEGORY</h2>
<p>Text processing</p> <h2>COPYRIGHT</h2>
<pre>Public domain
</pre>

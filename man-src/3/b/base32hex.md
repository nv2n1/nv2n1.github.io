---
title: "base32hex(3)"
name: "base32hex"
section: "3"
letter: "b"
url: "/docs/linux/man/3-base32hex/"
description: "base32::hex – base32 extended hex encoding"
---

<p>base32::hex – base32 extended hex encoding</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require base32::core ?0.2?</p><p>package require base32::hex ?0.2?</p><p>::base32::hex::encode string</p><p>::base32::hex::decode estring</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides commands for encoding and decoding of strings into and out of the extended hex base32 encoding as specified in the RFC 3548bis draft.</p> <h2>API</h2>
<dl> 
<dt><b>::base32::hex::encode</b> <i>string</i></dt> 
<dd>This command encodes the given <i>string</i> in extended hex base32 and returns the encoded string as its result. The result may be padded with the character <b>=</b> to signal a partial encoding at the end of the input string.</dd> 
<dt><b>::base32::hex::decode</b> <i>estring</i></dt> 
<dd>This commands takes the <i>estring</i> and decodes it under the assumption that it is a valid extended hex base32 encoded string. The result of the decoding is returned as the result of the command. <p>Note that while the encoder will generate only uppercase characters this decoder accepts input in lowercase as well.</p> <p>The command will always throw an error whenever encountering conditions which signal some type of bogus input, namely if</p> </dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>the input contains characters which are not valid output of a extended hex base32 encoder,</dd> 
<dt>[2]</dt> 
<dd>the length of the input is not a multiple of eight,</dd> 
<dt>[3]</dt> 
<dd>padding appears not at the end of input, but in the middle,</dd> 
<dt>[4]</dt> 
<dd>the padding has not of length six, four, three, or one characters,</dd>
</dl> <h2>CODE MAP</h2>
<p>The code map used to convert 5-bit sequences is shown below, with the numeric id of the bit sequences to the left and the character used to encode it to the right. The important feature of the extended hex mapping is that the first 16 codes map to the digits and hex characters.</p> <pre>	0 0    9 9        18 I   27 R
	1 1   10 A        19 J   28 S
	2 2   11 B        20 K   29 T
	3 3   12 C        21 L   30 U
	4 4   13 D        22 M   31 V
	5 5   14 E        23 N
	6 6   15 F        24 O
	7 7        16 G   25 P
	8 8        17 H   26 Q
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>base32</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>base32, hex, rfc3548</p> <h2>CATEGORY</h2>
<p>Text processing</p> <h2>COPYRIGHT</h2>
<pre>Public domain
</pre>

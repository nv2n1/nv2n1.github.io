---
title: "ascii85(3)"
name: "ascii85"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ascii85/"
description: "ascii85 – ascii85-encode/decode binary data"
---

<p>ascii85 – ascii85-encode/decode binary data</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require ascii85 ?1.1?</p><p>::ascii85::encode ?-maxlen maxlen? ?-wrapchar wrapchar? string</p><p>::ascii85::decode string</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides procedures to encode binary data into ascii85 and back.</p>
<dl> 
<dt><b>::ascii85::encode</b> ?<b>-maxlen</b> <i>maxlen</i>? ?<b>-wrapchar</b> <i>wrapchar</i>? <i>string</i></dt> 
<dd>Ascii85 encodes the given binary <i>string</i> and returns the encoded result. Inserts the character <i>wrapchar</i> every <i>maxlen</i> characters of output. <i>wrapchar</i> defaults to newline. <i>maxlen</i> defaults to <b>76</b>. <p><i>Note well</i>: If your string is not simple ascii you should fix the string encoding before doing ascii85 encoding. See the examples.</p> <p>The command will throw an error for negative values of <i>maxlen</i>, or if <i>maxlen</i> is not an integer number.</p> </dd> 
<dt><b>::ascii85::decode</b> <i>string</i></dt> 
<dd>Ascii85 decodes the given <i>string</i> and returns the binary data. The decoder ignores whitespace in the string, as well as tabs and newlines.</dd>
</dl> <h2>EXAMPLES</h2> <pre>% ascii85::encode &quot;Hello, world&quot;
87cURD_*#TDfTZ)
</pre> <pre>% ascii85::encode [string repeat xyz 24]
G^4U[H$X^\H?a^]G^4U[H$X^\H?a^]G^4U[H$X^\H?a^]G^4U[H$X^\H?a^]G^4U[H$X^\H?a^]G
^4U[H$X^\H?a^]
% ascii85::encode -wrapchar &quot;&quot; [string repeat xyz 24]
G^4U[H$X^\H?a^]G^4U[H$X^\H?a^]G^4U[H$X^\H?a^]G^4U[H$X^\H?a^]G^4U[H$X^\H?a^]G^4U[H$X^\H?a^]
</pre> <pre># NOTE: ascii85 encodes BINARY strings.
% set chemical [encoding convertto utf-8 &quot;C\u2088H\u2081\u2080N\u2084O\u2082&quot;]
% set encoded [ascii85::encode $chemical]
6fN]R8E,5Pidu\UiduhZidua
% set caffeine [encoding convertfrom utf-8 [ascii85::decode $encoded]]
</pre> <h2>REFERENCES</h2>
<dl> 
<dt>[1]</dt> 
<dd><i>http://en.wikipedia.org/wiki/Ascii85</i></dd> 
<dt>[2]</dt> 
<dd>Postscript Language Reference Manual, 3rd Edition, page 131. <i>http://www.adobe.com/devnet/postscript/pdfs/PLRM.pdf</i></dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>base64</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>ascii85, encoding</p> <h2>CATEGORY</h2>
<p>Text processing</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2010, Emiliano Gavilán
</pre>

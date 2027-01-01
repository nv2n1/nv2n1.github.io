---
title: "base64(3)"
name: "base64"
section: "3"
letter: "b"
url: "/docs/linux/man/3-base64/"
description: "base64 – base64-encode/decode binary data"
---

<p>base64 – base64-encode/decode binary data</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require base64 ?2.6.1?</p><p>::base64::encode ?-maxlen maxlen? ?-wrapchar wrapchar? string</p><p>::base64::decode string</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides procedures to encode binary data into base64 and back.</p> <h2>BEWARE: VARIATIONS IN DECODING BEHAVIOUR</h2>
<p>The Tcl core provides since version 8.6 commands for the de- and encoding of base64 data. These are</p> <pre>    binary encode base64
    binary decode base64
</pre> <p>Beware that while these are signature compatible with the commands provided by this package, the decoders are <i>not behaviourally compatible</i>.</p>
<p>The core decoder command accepts the option <b>-strict</b>, enabling the user to choose between strict and lax modes. In the strict mode invalid characters, and partial data at the end of the input are reported as errors. In lax mode they are ignored.</p>
<p>All the implementations provided by this package on the other hand implement a mix of the above, and the user cannot choose. Partial data at the end of the input is reported as error, and invalid characters are ignored.</p>
<p><i>Beware</i> of these differences when switching code from one to other.</p> <h2>API</h2>
<dl> 
<dt><b>::base64::encode</b> ?<b>-maxlen</b> <i>maxlen</i>? ?<b>-wrapchar</b> <i>wrapchar</i>? <i>string</i></dt> 
<dd>Base64 encodes the given binary <i>string</i> and returns the encoded result. Inserts the character <i>wrapchar</i> every <i>maxlen</i> characters of output. <i>wrapchar</i> defaults to newline. <i>maxlen</i> defaults to <b>76</b>. <p><i>Note</i> that if <i>maxlen</i> is set to <b>0</b>, the output will not be wrapped at all.</p> <p><i>Note well</i>: If your string is not simple ASCII you should fix the string encoding before doing base64 encoding. See the examples.</p> <p>The command will throw an error for negative values of <i>maxlen</i>, or if <i>maxlen</i> is not an integer number.</p> </dd> 
<dt><b>::base64::decode</b> <i>string</i></dt> 
<dd>Base64 decodes the given <i>string</i> and returns the binary data. The decoder ignores whitespace in the string.</dd>
</dl> <h2>IMPLEMENTATION NOTES</h2>
<p>This package contains three different implementations for base64 de- and encoding, and chooses among them based on the environment it finds itself in.</p>
<p>All three implementations have the same behaviour. See also <b>Beware: Variations in decoding behaviour</b> at the beginning of this document.</p>
<dl> 
<dt>[1]</dt> 
<dd>If Tcl 8.6 or higher is found the commands are implemented in terms of the then-available builtin commands.</dd> 
<dt>[2]</dt> 
<dd>If the <b>Trf</b> extension cand be loaded the commands are implemented in terms of its commands.</dd> 
<dt>[3]</dt> 
<dd>If neither of the above are possible a pure Tcl implementation is used. This is of course much slower.</dd>
</dl> <h2>EXAMPLES</h2> <pre>% base64::encode &quot;Hello, world&quot;
SGVsbG8sIHdvcmxk
</pre> <pre>% base64::encode [string repeat xyz 20]
eHl6eHl6eHl6eHl6eHl6eHl6eHl6eHl6eHl6eHl6eHl6eHl6eHl6eHl6eHl6
eHl6eHl6eHl6
% base64::encode -wrapchar &quot;&quot; [string repeat xyz 20]
eHl6eHl6eHl6eHl6eHl6eHl6eHl6eHl6eHl6eHl6eHl6eHl6eHl6eHl6eHl6eHl6eHl6eHl6
</pre> <pre># NOTE: base64 encodes BINARY strings.
% set chemical [encoding convertto utf-8 &quot;C\u2088H\u2081\u2080N\u2084O\u2082&quot;]
% set encoded [base64::encode $chemical]
Q+KCiEjigoHigoBO4oKET+KCgg==
% set caffeine [encoding convertfrom utf-8 [base64::decode $encoded]]
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>base64</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>base64, encoding</p> <h2>CATEGORY</h2>
<p>Text processing</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2000, Eric Melski
Copyright (c) 2001, Miguel Sofer
</pre>

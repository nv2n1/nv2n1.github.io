---
title: "unber(1)"
name: "unber"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unber/"
description: "unber – the ASN.1 BER Decoder"
---

<p>unber – the ASN.1 BER Decoder</p> <h2>SYNOPSIS</h2>
<pre><code>unber [-1] [-iindent] [-m] [-p] [-sskip] [-thex-string] [-] [input-filenames...]</code></pre><h2>DESCRIPTION</h2>
<p>unber presents the internal structure of BER-encoded files as a human readable text. A single dash denotes the standard input.</p>
<p>(The DER and CER formats are subsets of the BER and are also supported.)</p> <h2>OPTIONS</h2>
<dl> 
<dt>-1</dt> 
<dd>Do <i>not</i> attempt to read the next BER structure after the first one. This may be useful if the input contains garbage past the single BER sequence. By default, unber continues decoding until the end of file (input stream).</dd> 
<dt>-i <i>indent</i></dt> 
<dd>Use the specified number of spaces for output indentation. Default is 4 spaces.</dd> 
<dt>-m</dt> 
<dd>Generate shorter output while still preserving BER encoding information.</dd> 
<dt>-p</dt> 
<dd>Do <i>not</i> attempt to pretty-print known ASN.1 types (BOOLEAN, INTEGER, OBJECT IDENTIFIER, etc). By default, some ASN.1 types are converted into the text representation.</dd>
</dl> <p>This option is required if the unber(1) output is used as an input to enber(1).</p> <dl> 
<dt>-s <i>skip</i></dt> 
<dd>Ignore the first <i>skip</i> bytes in the input stream; useful for stripping off lower level protocol framing data.</dd> 
<dt>-t <i>hex-string</i></dt> 
<dd>Interpret the hex-string as a sequence of hexadecimal values representing the start of BER TLV encoding. Print the human readable explanation.</dd>
</dl> <h2>XML FORMAT</h2>
<p>unber dumps the output in the regular XML format which preserves most of the information from the underlying binary encoding.</p>
<p>The XML opening tag format is as follows:</p>
<p>&lt;<b>tform</b> O=“<b>off</b>” T=“<b>tag</b>” TL=“<b>t_len</b>” V=“{Indefinite|<b>v_len</b>}” [A=“<b>type</b>”] [<b>F</b>]&gt;</p>
<p>Where:</p>
<dl> 
<dt><b>tform</b></dt> 
<dd>Encoding form the value is in: primitive (“P”) or constructed (“C”) or constructed with indefinite length (“I”)</dd> 
<dt><b>off</b></dt> 
<dd>Offset of the encoded element in the unber input stream.</dd> 
<dt><b>tag</b></dt> 
<dd>The tag class and value in human readable form.</dd> 
<dt><b>t_len</b></dt> 
<dd>The length of the TL (BER Tag and Length) encoding.</dd> 
<dt><b>v_len</b></dt> 
<dd>The length of the value (V, encoded by the L), may be “Indefinite”.</dd> 
<dt><b>type</b></dt> 
<dd>Likely name of the underlying ASN.1 type (for UNIVERSAL tags).</dd> 
<dt>[<b>F</b>]</dt> 
<dd>Indicates that the value was reformatted (pretty-printed). This will never appear in the output produced using the <b>-p</b> command line option.</dd>
</dl> <h3>Example XML output:</h3>
<p>&lt;I O=“0” T=“[UNIVERSAL 16]” TL=“2” V=“Indefinite” A=“SEQUENCE”&gt;</p>
<p> &lt;P O=“2” T=“[UNIVERSAL 19]” TL=“2” V=“2” A=“PrintableString”&gt;US&lt;/P&gt;</p>
<p>  &lt;C O=“6” T=“[UNIVERSAL 16]” TL=“2” V=“6” A=“SEQUENCE”&gt;</p>
<p>    &lt;P O=“8” T=“[UNIVERSAL 2]” TL=“2” V=“4” A=“INTEGER” F&gt;832970823&lt;/P&gt;</p>
<p>  &lt;/C O=“14” T=“[UNIVERSAL 16]” A=“SEQUENCE” L=“8”&gt;</p>
<p>&lt;/I O=“14” T=“[UNIVERSAL 0]” TL=“2” L=“16”&gt;</p> <h2>EXAMPLES</h2>
<p>Decode the given Tag/Length sequence specified in hexadecimal form:</p> <p>unber  <b>-t</b> “<i>bf 20</i>”</p> <p>Decode the DER file using two-spaces indentation:</p> <p>unber  <b>-i</b> <i>2</i>  <i>filename.der</i></p> <p>Decode the binary stream taken from the standard input:</p> <p>cat <i>filename.der</i> | unber <b>-</b></p> <p>Decode the binary stream and encode it back into an identical stream (see enber(1)):</p> <p>cat <i>filename.der</i> | unber <b>-p</b> <b>-</b> | enber <b>-</b> &gt; <i>filename.ber</i></p> <h2>FOOTNOTES</h2>
<p>The constructed XML output is not necessarily well-formed.</p>
<p>When indefinite length encoding is being used, the BER sequence which is not terminated with the end-of-content octets will cause the terminating <b>&lt;/I&gt;</b> XML tag to disappear. Thus, invalid BER framing directly causes invalid XML output.</p>
<p>The enber(1) utility understands such XML correctly.</p> <h2>SEE ALSO</h2>
<p>enber(1), asn1c(1).</p> <h2>AUTHORS</h2>
<p>Lev Walkin <a href="mailto:vlm@lionet.info">vlm@lionet.info</a>.</p>

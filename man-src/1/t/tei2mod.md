---
title: "tei2mod(1)"
name: "tei2mod"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tei2mod/"
description: "tei2mod – tool to convert TEI P5 source into a SWORD module"
---

<p>tei2mod – tool to convert TEI P5 source into a SWORD module</p> <h2>SYNOPSIS</h2>
<pre><code>tei2mod outputpath teisource [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>This utility is used to create SWORD module from a slightly modified TEI (Text Encoding Initiative) P5 formatted XML source document. The resulting module will be saved in the outputpath specified.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-z</b></dt> 
<dd>Specifies use of ZIP compression. The default is no compression.</dd> 
<dt><b>-Z</b></dt> 
<dd>Specifies use of LZSS compression. The default is no compression.</dd> 
<dt><b>-s [2|4]</b></dt> 
<dd>Specifies maximum text size per entry. The default is 4.</dd> 
<dt><b>-c cipher_key</b></dt> 
<dd>Specifies that the output will be enciphered with the supplied cipher_key. The default is plain text output (no encipherment).</dd> 
<dt><b>-N</b></dt> 
<dd>Disables conversion to UTF-8 and normalization of UTF-8 to NFC. The default is to convert to UTF-8, if needed, and then normalize to NFC. Note that all UTF-8 texts should be normalized to NFC.</dd>
</dl> <h2>NOTE</h2>
<p>The input format is a subset of TEI P5 with added elements borrowed from OSIS for verse references. The resulting custom TEI schema is available at http://www.crosswire.org/osis/teiP5osis.1.4.xsd</p> <h2>AUTHORS</h2>
<p>This man page was written by Jonathan Marsden &lt;jmarsden@fastmail.fm&gt; for the Debian project but may be used by others.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>http://www.crosswire.org/wiki/TEI_Dictionaries</dt> 
 
<dt>http://www.crosswire.org/osis/teiP5osis.1.4.xsd</dt> 
 
<dt>http://www.tei-c.org/release/doc/tei-p5-doc/html/index.html</dt> 

</dl>

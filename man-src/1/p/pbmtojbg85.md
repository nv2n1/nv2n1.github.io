---
title: "pbmtojbg85(1)"
name: "pbmtojbg85"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pbmtojbg85/"
description: "PBMtoJBIG – creates bi-level image entity (BIE) as output file"
---

<p>PBMtoJBIG – creates bi-level image entity (BIE) as output file</p> <h2>DESCRIPTION</h2>
<p>PBMtoJBIG converter 2.0 (T.85 version) <b>--</b> creates bi-level image entity (BIE) as output file</p>
<p>usage: pbmtojbg85 [&lt;options&gt;] [&lt;input-file&gt; | - [&lt;output-file&gt;]]</p>
<p>options:</p>
<dl> 
<dt><b>-s</b> number</dt> 
<dd>height of a stripe</dd> 
<dt><b>-m</b> number</dt> 
<dd>maximum adaptive template pixel horizontal offset (default 8)</dd> 
<dt><b>-p</b> number</dt> 
<dd>options byte value: add TPBON=8, LRLTWO=64 (default 8 = TPBON)</dd> 
<dt><b>-C</b> string</dt> 
<dd>add the provided string as a comment marker segment</dd> 
<dt><b>-Y</b> yi yr</dt> 
<dd>announce in header initially the larger image height yi and then announce after line yr has been encoded the real height using NEWLEN marker (for testing NEWLEN and VLENGTH=1 function)</dd>
</dl>
<p>creates bi-level image entity (BIE) as output file</p>
<p>usage: pbmtojbg85 [&lt;options&gt;] [&lt;input-file&gt; | - [&lt;output-file&gt;]]</p>
<p>options:</p>
<dl> 
<dt><b>-s</b> number</dt> 
<dd>height of a stripe</dd> 
<dt><b>-m</b> number</dt> 
<dd>maximum adaptive template pixel horizontal offset (default 8)</dd> 
<dt><b>-p</b> number</dt> 
<dd>options byte value: add TPBON=8, LRLTWO=64 (default 8 = TPBON)</dd> 
<dt><b>-C</b> string</dt> 
<dd>add the provided string as a comment marker segment</dd> 
<dt><b>-Y</b> yi yr</dt> 
<dd>announce in header initially the larger image height yi and then announce after line yr has been encoded the real height using NEWLEN marker (for testing NEWLEN and VLENGTH=1 function)</dd>
</dl>

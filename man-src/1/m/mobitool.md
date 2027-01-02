---
title: "mobitool(1)"
name: "mobitool"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mobitool/"
description: "mobitool – Utility for handling MOBI format ebook files."
---

<p><code>mobitool</code> – Utility for handling MOBI format ebook files.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mobitool</code></td> <td>[<code>-cdehimrstuvx7</code>] [<code>-o</code> <var>dir</var>] [<code>-p</code> <var>pid</var>] [<code>-P</code> <var>serial</var>] <var>file</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The program handles .prc, .mobi, .azw, .azw3, .azw4, some .pdb documents. It is powered by <code>libmobi</code> library.</p>
<p>Invoked without arguments prints document metadata and exits.</p>
<p>A list of flags and their descriptions:</p>
<dl> 
<dt><code>-c</code></dt> 
<dd>dump cover</dd> 
<dt><code>-d</code></dt> 
<dd>dump rawml text record</dd> 
<dt><code>-e</code></dt> 
<dd>convert mobi to epub</dd> 
<dt><code>-h</code></dt> 
<dd>show usage summary and exit</dd> 
<dt><code>-i</code></dt> 
<dd>print detailed metadata</dd> 
<dt><code>-m</code></dt> 
<dd>print records metadata</dd> 
<dt><code>-o</code> <var>dir</var></dt> 
<dd>save output to dir folder</dd> 
<dt><code>-p</code> <var>pid</var></dt> 
<dd>set pid for decryption</dd> 
<dt><code>-P</code> <var>serial</var></dt> 
<dd>set device serial number for decryption</dd> 
<dt><code>-r</code></dt> 
<dd>dump raw records</dd> 
<dt><code>-s</code></dt> 
<dd>dump recreated source files</dd> 
<dt><code>-t</code></dt> 
<dd>split hybrid file into two parts: mobi and azw3</dd> 
<dt><code>-u</code></dt> 
<dd>show rusage (diagnostics)</dd> 
<dt><code>-v</code></dt> 
<dd>show version and exit</dd> 
<dt><code>-x</code></dt> 
<dd>extract conversion source and log (if present)</dd> 
<dt><code>-7</code></dt> 
<dd>parse KF7 part of hybrid file (by default KF8 part is parsed)</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command decompiles given mobi document. The output folder will be created in /tmp.</p>

<p><code>% mobitool -s -o /tmp example.mobi</code></p>
<p>The following command converts mobi document to epub format.</p>

<p><code>% mobitool -e example.mobi</code></p> <h2>RETURN VALUES</h2>
<p>The <code>mobitool</code> utility returns 0 on success, 1 on error.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2022 Bartek Fabiszewski.</p>
<p>Released under LGPL version 3 or any later (same as <code>libmobi</code>).</p> <h2>WEB SITE</h2>
<p>Visit http://www.fabiszewski.net for details.</p> <h2>DIAGNOSTICS</h2>
<p>For diagnostics <code>libmobi</code> must be configured with <code>--enable-debug</code> option.</p> <h2>SEE ALSO</h2>
<p>mobimeta(1) mobidrm(1)</p>

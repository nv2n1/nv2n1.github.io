---
title: "mobimeta(1)"
name: "mobimeta"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mobimeta/"
description: "mobimeta – Utility for modifying metadata of MOBI format ebook files."
---

<p><code>mobimeta</code> – Utility for modifying metadata of MOBI format ebook files.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mobimeta</code></td> <td>[<code>-a</code> <var>meta</var>=<var>value</var>[,<var>meta</var>=<var>value</var>,<var>...</var>]] [<code>-d</code> <var>meta</var>[,<var>meta</var>,<var>...</var>]] [<code>-s</code> <var>meta</var>=<var>value</var>[,<var>meta</var>=<var>value</var>,<var>...</var>]] [<code>-p</code> <var>pid</var>] [<code>-P</code> <var>serial</var>] [<code>-hv</code>] <var>filein</var> [<var>fileout</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The program handles .prc, .mobi, .azw, .azw3, .azw4, some .pdb documents. It is powered by <code>libmobi</code> library.</p>
<p>Invoked without arguments prints document metadata and exits. If <var>fileout</var> is specified, modified document will be saved with this name, otherwise original input <var>filein</var> will be modified.</p>
<p>A list of flags and their descriptions:</p>
<dl> 
<dt><code>-a</code> <var>meta</var>=<var>value</var>[,<var>meta</var>=<var>value</var>,<var>...</var>]</dt> 
<dd>add (append) metadata</dd> 
<dt><code>-d</code> <var>meta</var>[,<var>meta</var>,<var>...</var>]</dt> 
<dd>delete metadata</dd> 
<dt><code>-s</code> <var>meta</var>=<var>value</var>[,<var>meta</var>=<var>value</var>,<var>...</var>]</dt> 
<dd>set (replace) metadata</dd> 
<dt><var>meta</var></dt> 
<dd>for a list of valid named meta keys try <code>mobimeta</code> {<code>-a</code> | <code>-d</code> | <code>-s</code>} <var>?</var>. If meta is an integer it will be treated as a numeric EXTH record key (expert usage).</dd> 
<dt><var>value</var></dt> 
<dd>new value that will be set for a given meta key</dd> 
<dt><code>-p</code> <var>pid</var></dt> 
<dd>set pid for decryption</dd> 
<dt><code>-P</code> <var>serial</var></dt> 
<dd>set device serial number for decryption</dd> 
<dt><code>-h</code></dt> 
<dd>show usage summary and exit</dd> 
<dt><code>-v</code></dt> 
<dd>show version and exit</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command will set new title, new author and will delete all publisher metadata (if any).</p>

<p><code>% mobimeta -s title=&quot;My title&quot;,author=&quot;My name&quot; -d publisher example.mobi</code></p>
<p>The following command appends EXTH record identified by its numeric key 204 with numeric value 201.</p>

<p><code>% mobimeta -a 204=201 example.mobi</code></p>
<p>The following command will list valid meta named keys.</p>

<p><code>% mobimeta -a ?</code></p>
<p>Or in case your shell expands quotation mark:</p>

<p><code>% mobimeta -a &quot;?&quot;</code></p> <h2>RETURN VALUES</h2>
<p>The <code>mobimeta</code> utility returns 0 on success, 1 on error.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2022 Bartek Fabiszewski.</p>
<p>Released under LGPL version 3 or any later (same as <code>libmobi</code>).</p> <h2>WEB SITE</h2>
<p>Visit http://www.fabiszewski.net for details.</p> <h2>DIAGNOSTICS</h2>
<p>For diagnostics <code>libmobi</code> must be configured with <code>--enable-debug</code> option.</p> <h2>SEE ALSO</h2>
<p>mobitool(1) mobidrm(1)</p>

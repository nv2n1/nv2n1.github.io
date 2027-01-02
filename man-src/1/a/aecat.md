---
title: "aecat(1)"
name: "aecat"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aecat/"
description: "aecat – display an aewan document"
---

<p>aecat – display an aewan document</p> <h2>SYNOPSIS</h2>
<pre><code>aecat [-b] [-c] [-{n|N}] [{-p | -l &lt;layer_num&gt;}] [-f &lt;format&gt;] [-o &lt;output_file&gt;] inputfile</code></pre><h2>DESCRIPTION</h2>
<p>This is an utility program that will convert an aewan document to ANSI escape sequences so that it can be rendered on a standard terminal. Alternatively, it can also generate HTML code for displaying the document in a web page. Any particular layer of the document may be converted, or you may request a composite of all layers.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>specifies output format - can &quot;text&quot;, &quot;html&quot; or &quot;comment&quot;. Default is &quot;text&quot;. The &quot;comment&quot; format extracts document metadata.</dd> 
<dt><b>-c</b></dt> 
<dd>prepend a 'clear screen' escape sequence (only valid when outputting text).</dd> 
<dt><b>-o</b><i>&lt;file&gt;</i></dt> 
<dd>writes output to specified file rather than stdout</dd> 
<dt><b>-b</b></dt> 
<dd>disables output of color (only characters will be printed).</dd> 
<dt><b>-l</b><i>&lt;layer_no&gt;</i></dt> 
<dd>specifies which layer of the document is to be used (must be an index, not a layer name). By default, layer 0 will be used.</dd> 
<dt><b>-L</b></dt> 
<dd>displays the number of layers in the file.</dd> 
<dt><b>-p</b></dt> 
<dd>exports a composite, that is, overlays all visible layers, paying attention to layer transparency, etc. The size of the composite will be the size of the first layer</dd> 
<dt><b>-n</b></dt> 
<dd>suppress output of newlines</dd> 
<dt><b>-h</b></dt> 
<dd>prints a short help text  </dd>
</dl> <h2>AUTHORS</h2>
<p>This program is part of the Aewan Ascii Art Editor package. See aewan(1) for author information.</p>
 <h2>LICENSE</h2>
<p>Copyright (c) 2004-2005 Bruno Takahashi C. de Oliveira. All rights reserved.</p>
<p>This program is licensed under the GNU General Public License, version 2 or, at your option, any later version. For full license information, please refer to the COPYING file that accompanies the program.</p>
 <h2>SEE ALSO</h2>
<p><b>aewan</b>(1), <b>aewan</b>(5), <b>aemakeflic</b>(1)</p>

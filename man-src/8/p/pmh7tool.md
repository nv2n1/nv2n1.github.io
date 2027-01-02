---
title: "pmh7tool(8)"
name: "pmh7tool"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pmh7tool/"
description: "pmh7tool – read and write to pmh7 registers"
---

<p>pmh7tool – read and write to pmh7 registers</p> <h2>SYNOPSIS</h2>
<pre><code>pmh7tool [-d]
pmh7tool [-r] &lt;addr&gt;
pmh7tool [-w] &lt;addr&gt; &lt;data&gt;
pmh7tool [-b | -c | -s] &lt;addr&gt; &lt;bit&gt;
pmh7tool [-h]</code></pre><h2>DESCRIPTION</h2>
<p>Read and write to pmh7 registers at base address 0x15e0</p> <h3>Attention!</h3>
<p>Writing to PMH7 registers is very dangerous, as you directly manipulate the power rails, enable lines, interrupt lines or something else of the device. Proceed with caution.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b>:</dt> 
<dd>Print this help</dd> 
<dt><b>-d</b>, <b>--dump</b>:</dt> 
<dd>Print registers</dd> 
<dt><b>-r</b>, <b>--read</b> &lt;addr&gt;:</dt> 
<dd>Read from register at &lt;addr&gt;.</dd> 
<dt><b>-b</b>, <b>--read-bit</b> &lt;addr&gt; &lt;bit&gt;</dt> 
<dd>Read bit from register at &lt;addr&gt;</dd> 
<dt><b>-w</b>, <b>--write</b> &lt;addr&gt; &lt;data&gt;</dt> 
<dd>Write &lt;data&gt; to register at &lt;addr&gt;</dd> 
<dt><b>-c</b>, <b>--clear-bit</b> &lt;addr&gt; &lt;bit&gt;</dt> 
<dd>Clear bit from register at &lt;addr&gt;</dd> 
<dt><b>-s</b>, <b>--set-bit</b> &lt;addr&gt; &lt;bit&gt;</dt> 
<dd>Set bit at on register at &lt;addr&gt;</dd>
</dl> <h2>NOTES</h2>
<pre>&lt;addr&gt; must be in the range of 0-0x1ff
&lt;data&gt; must be in the range of 0-0xff
&lt;bit&gt;  must be in the range of 0-7</pre> <h2>AUTHORS</h2>
<pre>coresystems GmbH.
Man page written by Ahmad Khalifa.</pre>

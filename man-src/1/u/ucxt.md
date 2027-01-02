---
title: "ucxt(1)"
name: "ucxt"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ucxt/"
description: "ucxt – Ultima 7/8 usecode disassembler."
---

<p>ucxt – Ultima 7/8 usecode disassembler.</p>
 <h2>SYNOPSIS</h2>
<dl> 
<dt>ucxt [<i>OPTIONS</i>] <b>-a</b></dt> 
<dd>prints all the functions</dd> 
<dt>ucxt [<i>OPTIONS</i>] <b>&lt;hex_function_number&gt;</b></dt> 
<dd>disassembles a single function to stdout  </dd>
</dl><h2>DESCRIPTION</h2>
<p>Games supported by Exult (Ultima 7, for example) consist in large part of usecode. Exult basically implements a virtual machine the machine language of which is usecode.</p>
<dl> 
<dt>The <b>ucxt</b> command allows you to disassemble usecode.</dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt>Misc Flags (any/all of these):</dt> 
 
<dt><b>-nc</b></dt> 
<dd>don't look for exult's .xml config file</dd> 
<dt><b>-v</b></dt> 
<dd>turns on verbose output mode</dd> 
<dt><b>-ofile</b></dt> 
<dd>output to the specified file</dd> 
<dt><b>-ifile</b></dt> 
<dd>load the usecode file specified by the filename</dd> 
<dt><b>-ro</b></dt> 
<dd>output the raw opcodes in addition to the <b>-f</b> format</dd> 
<dt><b>-ac</b></dt> 
<dd>output automatically generated comments</dd> 
<dt><b>-uc</b></dt> 
<dd>output automatically generated 'useless' comments</dd> 
<dt><b>-b</b></dt> 
<dd>only do 'basic' optimisations</dd> 
<dt><b>-dbg</b></dt> 
<dd>output debugging information if present in usecode</dd> 
<dt><b>-ext32</b></dt> 
<dd>convert function to ext32 format if not already</dd> 
<dt>Game Specifier Flags (only one of these):</dt> 
 
<dt><b>-bg</b></dt> 
<dd>select the black gate usecode file</dd> 
<dt><b>-si</b></dt> 
<dd>select the serpent isle usecode file</dd> 
<dt><b>-u8</b></dt> 
<dd>select the ultima 8/pagan usecode file (experimental)</dd> 
<dt>Output Format Flags (only one of these):</dt> 
 
<dt><b>-fl</b></dt> 
<dd>output using brief &quot;list&quot; format</dd> 
<dt><b>-fa</b></dt> 
<dd>output using &quot;assembler&quot; format (default)</dd> 
<dt><b>-fs</b></dt> 
<dd>output using &quot;exult script&quot; format</dd> 
<dt><b>-fz</b></dt> 
<dd>output using &quot;exult script&quot; format</dd> 
<dt><b>-ftt</b></dt> 
<dd>output using the translation table xml format</dd> 
<dt><b>-ff</b></dt> 
<dd>outputs all flags referenced in the usecode file sorted both by &quot;flags within a function&quot; and &quot;functions using flag&quot;  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>exult</b>(6)</p>

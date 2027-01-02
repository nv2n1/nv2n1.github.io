---
title: "fnts2fon(1)"
name: "fnts2fon"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fnts2fon/"
description: "fnts2fon – Construct a Windows .FON file from one or more .FNT files"
---

<p>fnts2fon – Construct a Windows .FON file from one or more .FNT files</p> <h2>SYNOPSIS</h2>
<pre><code>fnts2fon [--fontid=IDSTRING] [--winver=MAJOR.MINOR] [other options...] INPUTFILE [INPUTFILE ...] OUTPUTFILE</code></pre><h2>DESCRIPTION</h2>
<p>fnts2fon attempts to combine one or more Windows FNT files into a FON file. This procedure is shrouded in darkness and mystery, dimly illuminated by the Microsoft Knowledge Base article &lt;http://support.microsoft.com/support/kb/articles/Q76/5/35.ASP&gt; and the NE file format.</p>
<p>If you are running fnts2fon in the Cygwin environment, you will need to grant execute permission to the resulting .FON file using <a href="/docs/linux/man/1-chmod/">chmod</a>(1) before Windows can use it.</p> <h2>OPTIONS</h2>
<p>Note that apart from --fontid and possibly --winver, the other options should not be necessary unless you are trying to produce output byte-by-byte identical to an existing Windows font.</p>
<dl> 
<dt><b>--fontid=&quot;string&quot;</b></dt> 
<dd>Sets the font resolution / description string. This is normally formed &quot;FONTRES nn,nn,nn : Description&quot;. It must begin FONTRES for Windows 3.x and 9x to recognise the font. By default the string used is &quot;FONTRES 200,96,48 : <i>&lt;fontname&gt;</i> &quot;.</dd> 
<dt>Under MS-DOS, use underlines to represent spaces - for example,</dt> 
<dd><b>--fontid=FONTRES_83,60,72_:_Times_Roman</b></dd> 
<dt><b>--winver=MAJOR.MINOR</b></dt> 
<dd>Sets the Windows version required in the output file. The MAJOR and MINOR are treated as separate numbers, so --winver=3.1 and --winver=3.01 are the same, but --winver=3.1 and --winver=3.10 are different. Windows 2.x and 3.0 still load fonts marked as for version 3.1 so this option may not have much practical use.  </dd> 
<dt><b>--checksum16=nnn and --checksum32=nnn</b></dt> 
<dd>Set the 16-bit checksum in the DOS header, and the 32-bit checksum in the Windows header. Windows does not appear to check these.  </dd> 
<dt><b>--dosmsg</b></dt> 
<dd>Sets the message to display if the font is renamed to .EXE and run from DOS.  </dd> 
<dt><b>--idbase=nnn</b></dt> 
<dd>Sets the resource ID to allocate to the first font.  </dd> 
<dt><b>--idstep=nnn</b></dt> 
<dd>Sets the increment to add to the resource ID.  </dd> 
<dt><b>--linkver=MAJOR.MINOR</b></dt> 
<dd>Set the version of the linker that supposedly created this file. The same caveats apply as for --winver.  </dd> 
<dt><b>--modname=NAME</b></dt> 
<dd>Set the name of the program that was supposedly assembled to make this file.  </dd> 
<dt><b>--mzextra=NNN</b></dt> 
<dd>Sets the value in word 2 of the 'MZ' file header.</dd> 
<dt><b>--stub=nnn</b></dt> 
<dd>Set the DOS stub to use. They all do exactly the same thing, but in slightly different ways.  </dd> 
<dt><b>--sysfont=nnn</b></dt> 
<dd>Mark font <i>nnn</i> as a system font.</dd>
</dl> <h2>BUGS</h2>
<p>Does not appear to work with vector .FNT files, only raster ones.</p> <h2>SEE ALSO</h2>
<p>cpi2psf(1), cpicomp(1), cpidcomp(1)</p> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>

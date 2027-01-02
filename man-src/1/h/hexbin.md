---
title: "hexbin(1)"
name: "hexbin"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hexbin/"
description: "hexbin – Macintosh file de-binhexer"
---

<p>hexbin – Macintosh file de-binhexer</p> <h2>SYNOPSIS</h2>
<pre><code>hexbin [ - options ] [ files ]</code></pre><h2>DESCRIPTION</h2>
<p><i>hexbin</i> takes the text files specified in <i>files</i> (or standard input if none is specified) and converts them subject to the <i>options</i> specified.</p> <h2>OPTIONS</h2>
<p>In the absence of any options, <i>hexbin</i> takes the specified files and silently converts them into MacBinary format, giving the output files &quot;.bin&quot; extensions and placing them in the current working directory.</p>
<dl> 
<dt><b>-3</b></dt> 
<dd>Write files in fork format (.info, .data and .rsrc files.)</dd> 
<dt><b>-f</b></dt> 
<dd>As -3, but empty data and rsrc files are not created.</dd> 
<dt><b>-r</b></dt> 
<dd>Write resource forks only (.rsrc files.)</dd> 
<dt><b>-d</b></dt> 
<dd>Write data forks only (.data files.)</dd> 
<dt><b>-u</b></dt> 
<dd>As -d, but the codes for CR and LF are interchanged, the filename extension is .text.</dd> 
<dt><b>-U</b></dt> 
<dd>As -u, but there is no filename extension.</dd> 
<dt><b>-a</b></dt> 
<dd>Write files in AppleShare format. This option is only valid if the program is compiled with support for some form of AppleShare. The current directory must be a valid AppleShare folder.</dd> 
<dt><b>-s</b></dt> 
<dd>Write extracted files to standard output in MacBinary format.</dd> 
<dt><b>-l</b></dt> 
<dd>List every file extracted (and every directory/folder created etc.)</dd> 
<dt><b>-v</b></dt> 
<dd>Like -l, but more verbose. When this option is specified all lines skipped because they do not belong to the hexified format are listed (implies -l.)</dd> 
<dt><b>-i</b></dt> 
<dd>Do not convert, give information only (implies -l.)</dd> 
<dt><b>-c</b></dt> 
<dd>Do not check whether the hexified lines have equal size. Normally the hexifiers gives text files with equal length line size, hexbin uses this in its heuristics to determine whether a line must be skipped. There are however hexified files that do not conform to that pattern. If this option is specified hexbin will in general be unable to detect whether a line is garbage or not, so you have to remove the garbage by hand.</dd> 
<dt><b>-n name</b></dt> 
<dd>Gives the Unix base file name for the converted files. For files hexified with BinHex 4.0 or compatible hexifiers this flag is not needed; hexbin will determine the Unix file name based on the Mac file name. For files in dl, hex or hcx format this parameter may be needed as these formats do not include the Mac filename. Normally hexbin will in those cases base the Unix file name on the text file name, but that can be overruled with this parameter.</dd> 
<dt><b>-V</b></dt> 
<dd>Gives the patchlevel of the program, and other information. Other options are ignored and the program quits immediately.</dd> 
<dt><b>-H</b></dt> 
<dd>Give short information about the options. Other options are ignored and the program quits immediately.</dd>
</dl> <h2>BUGS</h2>
<p>As this is a beta release, there may still be some problems.</p> <h2>SEE ALSO</h2>
<p>macutil(1)</p> <h2>AUTHOR</h2>
<p>Dik T. Winter, CWI, Amsterdam, The Netherlands (dik@cwi.nl)</p>
<p>Parts of the code are based on codes from: ahm (?), Darin Adler, Jim Budler, Dave Johnson, Dan LaLiberte, Jeff Meyer, Guido van Rossum.</p>

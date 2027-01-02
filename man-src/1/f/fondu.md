---
title: "fondu(1)"
name: "fondu"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fondu/"
description: "fondu – convert Macintosh font files to UNIX font format"
---

<p>fondu – convert Macintosh font files to UNIX font format</p> <h2>SYNOPSIS</h2>
<pre><code>fondu [-force] [-inquire] [-show] [-latin1] [-afm] [-trackps] macfile...</code></pre><h2>DESCRIPTION</h2>
<p>The program <b>fondu</b> reads a series of Macintosh font files, checks their resource forks, and extracts all font related items into separate files.</p>
<p>Input files may be either macbinary files (.bin), binhex files (.hqx), bare Macintosh resource forks, or data fork resource files (.dfont, as used by MacOS X). A bare resource fork may be generated easily be copying a file with a resource fork onto a diskette (or zip drive) using DOS format. The Macintosh will create a folder called resource.frk (invisible on the Macintosh itself), in which the resource fork will reside as a bare file.</p>
<p>The command line should end with a list of one or more Macintosh font files, <b>macfile</b>...; these files should be macbinary (.bin), binhex(.hqx), or bare resource fork files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-force</b></dt> 
<dd>Force overwriting of the original file.</dd> 
<dt><b>-inquire</b></dt> 
<dd>Prompt for input before overwriting files. This overrides -force.</dd> 
<dt><b>-show</b></dt> 
<dd>Print out each file as it is created.</dd> 
<dt><b>-latin1</b></dt> 
<dd>Recode any macintosh bitmap fonts (NFNTs) from the macintosh roman encoding to latin1.</dd> 
<dt><b>-trackps</b></dt> 
<dd>If the macfiles argument mentions a file containing a FOND, and that FOND mentions external PostScript resource files, then attempt to open those PostScript files as well as processing the original file.</dd> 
<dt><b>-afm</b></dt> 
<dd>For any macfile which contains a FOND and points to at least one PostScript resource file create an Adobe Font Metrics (afm) file. Fondu will merge width and bounding box information from the PostScript files, and kerning data from the FOND.</dd>
</dl> <h2>AUTHOR</h2>
<p>George Williams (gww@silcom.com).</p>
<p>Manual page by Ziying Sherwin (sherwin@nlm.nih.gov) and R.P.C Rodgers (rodgers@nlm.nih.gov), Lister Hill National Center for Biomedical Communications, U.S. National Library of Medicine.</p>

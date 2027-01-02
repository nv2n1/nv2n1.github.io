---
title: "textps(8)"
name: "textps"
section: "8"
letter: "t"
url: "/docs/linux/man/8-textps/"
description: "textps – text to PostScript filter nscript - text to PostScript converter"
---

<p>textps – text to PostScript filter <br/> nscript - text to PostScript converter</p> <h2>SYNOPSIS</h2>
<p>textps [ -T[option[,option]*]* ] [ lpr filter options ] [ filename... ]</p><p>options: [ c=n ] [ l=n ] [ m=n ] [ t=n ] [ v=n ]</p><p>nscript [ -G ] [ -r ] [ -2 ] [ -t width ] [ -pfile ] [ -Pprinter ] [ filename... ]</p><h2>DESCRIPTION</h2>
<p><b>textps</b> is a simple text to PostScript filter. When invoked as <b>nscript</b> it (weakly) simulates the Adobe Systems Incorporated <b>enscript</b> program, converting text to PostScript and adding headers. <b>textps</b> is usually invoked automatically by a print spooler while <b>nscript</b> is usually invoked by a user. Input files can use ISO Latin-1. Two or more identical overstruck characters are rendered using a bold font. Tabs are assumed to be set every 8 character positions. <b>textps</b> is designed to produce good output with <b>lpr -p</b> or <b>pr | lpr</b>; if you print unpaginated text, you will need to increase the <b>t</b> option value and decrease the <b>v</b> or <b>l</b> option value.</p> <h2>TEXTPS OPTIONS</h2>
<dl> 
<dt><b>c</b><i>=n</i></dt> 
<dd>Use <i>n</i> characters to the inch.</dd> 
<dt><b>l</b><i>=n</i></dt> 
<dd>Use <i>n</i> lines per page.</dd> 
<dt><b>m</b><i>=n</i></dt> 
<dd>Use a left margin of <i>n</i> points.</dd> 
<dt><b>t</b><i>=n</i></dt> 
<dd>Position the baseline of the first line of text <i>n</i> points below the top of the page.</dd> 
<dt><b>v</b><i>=n</i></dt> 
<dd>Use a vertical spacing of <i>n</i> points.</dd>
</dl>
<p>The default behaviour is <b>-Tc=12,l=66,m=18,t=8,v=12</b>.</p> <h2>NSCRIPT OPTIONS</h2>
<p>By default, <b>nscript</b> will send the formatted output to lpr; the -P option can select the printer.</p>
<dl> 
<dt><b>-G</b></dt> 
<dd>Gaudy output - a header and labels for the input files are placed on the output page.</dd> 
<dt><b>-r</b></dt> 
<dd>rotated (landscape) output.</dd> 
<dt><b>-t</b><i>width</i></dt> 
<dd>Set tab stop to <i>width</i> characters.</dd> 
<dt><b>-2</b></dt> 
<dd>two column output.</dd> 
<dt><b>-p</b><i>file</i></dt> 
<dd>send output to <i>file.</i></dd> 
<dt><b>-P</b><i>printer</i></dt> 
<dd>spool output to <i>printer</i> using <b>lpr</b>.</dd>
</dl>
<p>Note: the combination nscript -2Gr is useful for viewing listings.</p> <h2>AUTHORS</h2>
<pre>Original Author:
   James Clark &lt;jj@jclark.com&gt;,  used with with his permission;
Modified by:
   Patrick Powell &lt;papowell@sdsu.edu&gt;</pre> <h2>SEE ALSO</h2>
<p><b>psrev</b>(1), <b>psfilter</b>(1), <b>psbanner</b>(1)</p>

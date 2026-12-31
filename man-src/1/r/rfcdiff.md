---
title: "rfcdiff(1)"
name: "rfcdiff"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rfcdiff/"
description: "rfcdiff – compare RFCs or Internet Drafts or any other text files"
---

<p>rfcdiff – compare RFCs or Internet Drafts or any other text files</p> <h2>DESCRIPTION</h2>
<dl> 
 
<dd>rfcdiff [options] file1 file2</dd> 
 
<dd>rfcdiff takes two RFCs or Internet-Drafts in text form as input, and produces output which indicates the differences found in one of various forms, controlled by the options listed below. In all cases, page headers and page footers are stripped before looking for changes.</dd>
</dl>
<dl> 
<dt><b>--html</b></dt> 
<dd>Produce side-by-side .html diff (default)</dd> 
<dt><b>--chbars</b></dt> 
<dd>Produce changebar marked .txt output</dd> 
<dt><b>--diff</b></dt> 
<dd>Produce a regular diff output</dd> 
<dt><b>--wdiff</b></dt> 
<dd>Produce paged wdiff output</dd> 
<dt><b>--hwdiff</b></dt> 
<dd>Produce html-wrapped coloured wdiff output</dd> 
<dt><b>--oldcolour</b> COLOURNAME</dt> 
<dd>Colour for new file in hwdiff (default is &quot;green&quot;)</dd> 
<dt><b>--oldcolor</b> COLORNAME</dt> 
<dd>Color for old file in hwdiff (default is &quot;red&quot;)</dd> 
<dt><b>--newcolour</b> COLOURNAME</dt> 
<dd>Colour for new file in hwdiff (default is &quot;green&quot;)</dd> 
<dt><b>--newcolor</b> COLORNAME</dt> 
<dd>Color for new file in hwdiff (default is &quot;green&quot;)</dd> 
<dt><b>--larger</b></dt> 
<dd>Make difference text in hwdiff slightly larger</dd> 
<dt><b>--browse</b></dt> 
<dd>Show html output in browser</dd> 
<dt><b>--keep</b></dt> 
<dd>Don't delete temporary workfiles</dd> 
<dt><b>--version</b></dt> 
<dd>Show version</dd> 
<dt><b>--help</b></dt> 
<dd>Show this help</dd> 
<dt><b>--info</b> &quot;Synopsis|Usage|Copyright|Description|Log&quot;</dt> 
<dd>Show various info</dd> 
<dt><b>--width</b> N</dt> 
<dd>Set a maximum width of N characters for the display of each half of the old/new html diff</dd> 
<dt><b>--linenum</b></dt> 
<dd>Show linenumbers for each line, not only at the start of each change section</dd> 
<dt><b>--body</b></dt> 
<dd>Strip document preamble (title, boilerplate and table of contents) and postamble (Intellectual Property Statement, Disclaimer etc)</dd> 
<dt><b>--nostrip</b></dt> 
<dd>Don't strip headers and footers (or body)</dd> 
<dt><b>--ab-diff</b></dt> 
<dd>Before/After diff, suitable for rfc-editor</dd>
</dl>
<p><b>--abdiff</b></p>
<dl> 
<dt><b>--stdout</b></dt> 
<dd>Send output to stdout instead to a file</dd> 
<dt><b>--context</b> LINES Provide a different number of lines of context,</dt> 
<dd>by default 10</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Peter Spiess-Knafl &lt;dev@spiessknafl.at&gt; for the Debian GNU/Linux system (but may be used by others).</p>

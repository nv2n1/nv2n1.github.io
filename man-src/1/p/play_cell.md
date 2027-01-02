---
title: "play_cell(1)"
name: "play_cell"
section: "1"
letter: "p"
url: "/docs/linux/man/1-play_cell/"
description: "play_cell – DVD cell player for vamps"
---

<p>play_cell – DVD cell player for vamps</p> <h2>SYNOPSIS</h2>
<pre><code>play_cell dvd-dev vts pgc cell</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>dvd-dev</b></dt> 
<dd>Selects the DVD device containing the DVD. (Example: /dev/dvd, /dev/hdc, ...)</dd> 
<dt><b>vts</b></dt> 
<dd>Selects the Video TitleSet to use. A VST is composed by a set of consecutively VOB files with the corresponding BUP and IFO files. For example: VTS3 = VTS_03_1.VOB, VTS_03_2.VOB, ..., VTS_03_0.BUP, VTS_03_0.IFO.</dd> 
<dt><b>pgc</b></dt> 
<dd>Sets the pgc of DVD to use</dd> 
<dt><b>cell</b></dt> 
<dd>Sets the cell (ID) unit to use. A unit is the smallest video unit on a DVD; usually one cell contains one chapter, but it could also be used to contain a smaller unit (for example in case of multilangles branching).</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Claudio Moratti &lt;maxer@knio.it&gt; for the <b>Debian</b> system (but may be used by others). This document is released under the terms of the GNU General Public License, Version 2 and later.</p>

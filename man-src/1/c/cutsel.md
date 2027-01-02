---
title: "cutsel(1)"
name: "cutsel"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cutsel/"
description: "cutsel – show information about the X clipboard and the cutbuffer in sync"
---

<p>cutsel – show information about the X clipboard and the cutbuffer in sync</p> <h2>SYNOPSIS</h2>
<pre><code>cutsel [-selection selection_name] [-cutbuffer number] [-debug] [-verbose] {cut|sel}</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>cutsel</b> command.</p>
<p>This manual page was written for the <b>Debian</b> distribution because the original program does not have a manual page.</p>

<dl> 
<dt><b>cutsel [<i>options</i>] cut</b></dt> 
<dd>shows the contents of the cut buffer and</dd> 
<dt><b>cutsel [<i>options</i>] sel</b></dt> 
<dd>shows the owner of the selection.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-selection, -select, -sel, -s {CLIPBOARD|PRIMARY}</b></dt> 
<dd>Specify which selection to use. Default is CLIPBOARD.  </dd> 
<dt><b>-cutbuffer &lt;number&gt;</b></dt> 
<dd>(Details of this parameter unknown.)  </dd> 
<dt><b>-debug, -d</b></dt> 
<dd>Run with debugging mode.  </dd> 
<dt><b>-verbose, -v</b></dt> 
<dd>Be more verbose. Reports the version and announces synchronizations.  </dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Elmar S. Heeb &lt;elmar@heebs.ch&gt; for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>

<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>

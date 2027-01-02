---
title: "w2text(1)"
name: "w2text"
section: "1"
letter: "w"
url: "/docs/linux/man/1-w2text/"
description: "w2text – a plain text exporter for w2do"
---

<p>w2text – a plain text exporter for w2do</p> <h2>SYNOPSIS</h2>
<p>w2text [-bS] [-o file] [-s file] [-w width] [-f|-u] [-d date] [-g group] [-p priority] [-t task]</p><p>w2text -h | -v</p><h2>DESCRIPTION</h2>
<p><b>w2text</b> is a plain text exporter for w2do, a simple to use yet efficient command-line todo manager written in Perl. All tasks are listed by default, but desired subset can be easily selected via specifying options.</p> <h2>OPTIONS</h2> <h3>General Options</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help message and exit.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display version information and exit.</dd>
</dl> <h3>Specifying Options</h3>
<dl> 
<dt><b>-t</b> <i>task</i>, <b>--task</b> <i>task</i></dt> 
<dd>Specify the <i>task</i> name.</dd> 
<dt><b>-g</b> <i>group</i>, <b>--group</b> <i>group</i></dt> 
<dd>Specify the <i>group</i> name. The group name should be a single word with maximum of 10 characters, but longer names are shortened automatically.</dd> 
<dt><b>-d</b> <i>date</i>, <b>--date</b> <i>date</i></dt> 
<dd>Specify the due <i>date</i>. Available options are <b>anytime</b>, <b>today</b>, <b>yesterday</b>, <b>tomorrow</b>, <b>month</b>, <b>year</b>, or an exact date in the YYYY-MM-DD format, e.g. 2008-06-17 for 17 June 2008.</dd> 
<dt><b>-p</b> <i>priority</i>, <b>--priority</b> <i>priority</i></dt> 
<dd>Specify the <i>priority</i>. Available options are integers between <b>1</b> and <b>5</b>, where 1 represents the highest priority.</dd> 
<dt><b>-f</b>, <b>--finished</b></dt> 
<dd>Specify the finished task.</dd> 
<dt><b>-u</b>, <b>--unfinished</b></dt> 
<dd>Specify the unfinished task.</dd>
</dl> <h3>Additional Options</h3>
<dl> 
<dt><b>-o</b> <i>file</i>, <b>--output</b> <i>file</i></dt> 
<dd>Use selected <i>file</i> instead of the standard output.</dd> 
<dt><b>-s</b> <i>file</i>, <b>--savefile</b> <i>file</i></dt> 
<dd>Use selected <i>file</i> instead of the default &quot;~/.w2do&quot; as a save file.</dd> 
<dt><b>-w</b> <i>width</i>, <b>--width</b> <i>width</i></dt> 
<dd>Use selected line <i>width</i>; the minimal value is <b>75</b>.</dd> 
<dt><b>-b</b>, <b>--bare</b></dt> 
<dd>Organise tasks as a single list instead of listing them by groups they belong to.</dd> 
<dt><b>-B</b>, <b>--no-bare</b></dt> 
<dd>Organise tasks to the separate groups; the default option.</dd> 
<dt><b>-S</b>, <b>--no-state</b></dt> 
<dd>Do not display state information in the listing.</dd> 
<dt><b>--with-state</b></dt> 
<dd>Display state information in the listing; the default option.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>W2DO_SAVEFILE</b></dt> 
<dd>Use selected file instead of the default &quot;~/.w2do&quot; as a save file.</dd> 
<dt><b>W2DO_WIDTH</b></dt> 
<dd>Use selected line width; the minimal value is <b>75</b>.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>~/.w2do</i></dt> 
<dd>Default save file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>w2do</b>(1), <b>w2html</b>(1), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p> <h2>BUGS</h2>
<p>To report bugs or even send patches, you can either add new issue to the project bugtracker at &lt;http://code.google.com/p/w2do/issues/&gt;, visit the discussion group at &lt;http://groups.google.com/group/w2do/&gt;, or you can contact the author directly via e-mail.</p> <h2>AUTHOR</h2>
<p>Written by Jaromir Hradilek &lt;jhradilek@gmail.com&gt;.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, no Front-Cover Texts, and no Back-Cover Texts.</p>
<p>A copy of the license is included as a file called FDL in the main directory of the w2do source package.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008, 2009, 2010 Jaromir Hradilek</p>
<p>This program is free software; see the source for copying conditions. It is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>

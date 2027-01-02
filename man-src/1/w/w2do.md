---
title: "w2do(1)"
name: "w2do"
section: "1"
letter: "w"
url: "/docs/linux/man/1-w2do/"
description: "w2do – a simple text-based todo manager"
---

<p>w2do – a simple text-based todo manager</p> <h2>SYNOPSIS</h2>
<p>w2do [-l] [-t task] [-g group] [-d date] [-p priority] [-f|-u]</p><p>w2do -a task [-g group] [-d date] [-p priority] [-f|-u]</p><p>w2do -c id [-t task] [-g group] [-d date] [-p priority] [-f|-u]</p><p>w2do -r id</p><p>w2do [options]</p><h2>DESCRIPTION</h2>
<p><b>w2do</b> is a simple to use yet efficient command-line todo manager written in Perl.</p> <h2>OPTIONS</h2> <h3>General Options</h3>
<dl> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>Display items in the task list. All tasks are listed by default, but desired subset can be easily selected via specifying options as well. Since listing is the default action, this option can be safely omitted.</dd> 
<dt><b>-a</b> <i>task</i>, <b>--add</b> <i>task</i></dt> 
<dd>Add new item with selected <i>task</i> name to the task list. When no additional specifying options are given, the group <b>general</b>, the due date <b>anytime</b> and the priority <b>3</b> is used by default and the task is marked as unfinished.</dd> 
<dt><b>-c</b> <i>id</i>, <b>--change</b> <i>id</i></dt> 
<dd>Change item with selected <i>id</i> in the task list. Further specifying options are required in order to take any effect.</dd> 
<dt><b>-r</b> <i>id</i>, <b>--remove</b> <i>id</i></dt> 
<dd>Remove item with selected <i>id</i> from the task list.</dd> 
<dt><b>--change-group</b> <i>group</i></dt> 
<dd>Change all items in the selected <i>group</i>. Further specifying options are required in order to take any effect.</dd> 
<dt><b>--remove-group</b> <i>group</i></dt> 
<dd>Remove all items from the selected <i>group</i>.</dd> 
<dt><b>--purge-group</b> <i>group</i></dt> 
<dd>Remove all finished items from the selected <i>group</i>.</dd> 
<dt><b>--change-date</b> <i>date</i></dt> 
<dd>Change all items with selected due <i>date</i>. Further specifying options are required in order to take any effect.</dd> 
<dt><b>--remove-date</b> <i>date</i></dt> 
<dd>Remove all items with selected due <i>date</i>.</dd> 
<dt><b>--purge-date</b> <i>date</i></dt> 
<dd>Remove all finished items with selected due <i>date</i>.</dd> 
<dt><b>--change-pri</b> <i>priority</i></dt> 
<dd>Change all items with selected <i>priority</i>. Further specifying options are required in order to take any effect.</dd> 
<dt><b>--remove-pri</b> <i>priority</i></dt> 
<dd>Remove all items with selected <i>priority</i>.</dd> 
<dt><b>--purge-pri</b> <i>priority</i></dt> 
<dd>Remove all finished items with selected <i>priority</i>.</dd> 
<dt><b>--change-old</b></dt> 
<dd>Change all items with passed due date. Further specifying options are required in order to take any effect.</dd> 
<dt><b>--remove-old</b></dt> 
<dd>Remove all items with passed due date.</dd> 
<dt><b>--purge-old</b></dt> 
<dd>Remove all finished items with passed due date.</dd> 
<dt><b>--change-all</b></dt> 
<dd>Change all items in the task list. Further specifying options are required in order to take any effect.</dd> 
<dt><b>--remove-all</b></dt> 
<dd>Remove all items from the task list.</dd> 
<dt><b>--purge-all</b></dt> 
<dd>Remove all finished items from the task list.</dd> 
<dt><b>--undo</b></dt> 
<dd>Revert last action. When invoked, the data are restored from the backup file (i.e. &quot;~/.w2do.bak&quot; by default), which is deleted at the same time.</dd> 
<dt><b>--groups</b></dt> 
<dd>Display comma-delimited list of all groups in the task list.</dd> 
<dt><b>--stats</b></dt> 
<dd>Display detailed task list statistics.</dd> 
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
<dt><b>-s</b> <i>file</i>, <b>--savefile</b> <i>file</i></dt> 
<dd>Use selected <i>file</i> instead of the default &quot;~/.w2do&quot; as a save file.</dd> 
<dt><b>-w</b> <i>width</i>, <b>--width</b> <i>width</i></dt> 
<dd>Use selected line <i>width</i>; the minimal value is <b>75</b>.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Avoid displaying messages that are not necessary.</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Display all messages; this is the default option.</dd> 
<dt><b>-C</b>, <b>--colour</b>, <b>--color</b></dt> 
<dd>Use coloured output instead of the default plain text version.</dd> 
<dt><b>-X</b>, <b>--no-colour</b>, <b>--no-color</b></dt> 
<dd>Use plain text output (no colours); this is the default option.</dd> 
<dt><b>-b</b>, <b>--bare</b></dt> 
<dd>Do not display table header and group separators.</dd> 
<dt><b>-B</b>, <b>--no-bare</b></dt> 
<dd>Display table header and group separators; the default option.</dd> 
<dt><b>-I</b>, <b>--no-id</b></dt> 
<dd>Do not display ID column in the listing.</dd> 
<dt><b>--with-id</b></dt> 
<dd>Display ID column in the listing; the default option.</dd> 
<dt><b>-G</b>, <b>--no-group</b></dt> 
<dd>Do not display group column in the listing.</dd> 
<dt><b>--with-group</b></dt> 
<dd>Display group column in the listing; the default option.</dd> 
<dt><b>-D</b>, <b>--no-date</b></dt> 
<dd>Do not display due date column in the listing.</dd> 
<dt><b>--with-date</b></dt> 
<dd>Display due date column in the listing; the default option.</dd> 
<dt><b>-P</b>, <b>--no-priority</b></dt> 
<dd>Do not display priority column in the listing.</dd> 
<dt><b>--with-priority</b></dt> 
<dd>Display priority column in the listing; the default option.</dd> 
<dt><b>-S</b>, <b>--no-state</b></dt> 
<dd>Do not display state column in the listing.</dd> 
<dt><b>--with-state</b></dt> 
<dd>Display state column in the listing; the default option.</dd>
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
<dt><i>~/.w2do.bak</i></dt> 
<dd>Default backup file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>w2html</b>(1), <b>w2text</b>(1), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p> <h2>BUGS</h2>
<p>To report bugs or even send patches, you can either add new issue to the project bugtracker at &lt;http://code.google.com/p/w2do/issues/&gt;, visit the discussion group at &lt;http://groups.google.com/group/w2do/&gt;, or you can contact the author directly via e-mail.</p> <h2>AUTHOR</h2>
<p>Written by Jaromir Hradilek &lt;jhradilek@gmail.com&gt;.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, no Front-Cover Texts, and no Back-Cover Texts.</p>
<p>A copy of the license is included as a file called FDL in the main directory of the w2do source package.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008, 2009, 2010 Jaromir Hradilek</p>
<p>This program is free software; see the source for copying conditions. It is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>

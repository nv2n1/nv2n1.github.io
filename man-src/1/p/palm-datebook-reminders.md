---
title: "palm-datebook-reminders(1)"
name: "palm-datebook-reminders"
section: "1"
letter: "p"
url: "/docs/linux/man/1-palm-datebook-reminders/"
description: "palm-datebook-reminders – generate simple report from Palm Datebook DB"
---

<p>palm-datebook-reminders – generate simple report from Palm Datebook DB</p> <h2>SYNOPSIS</h2>
<pre><code>PALM-DATEBOOK-REMINDERS [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>palm-datebook-reminders</b> reads a Palm Datebook database and prints out a list of events in the near future in a reasonably easy to read format.</p>
<p>Immiment events (ones in approximately the next 48 hours by default) are listed with complete item text. Forthcoming events (approximately the next 4 weeks by default) are listed in summary form.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>imminent</i><b>/</b><i>forthcoming</i> | <i><b>-t</b></i>imminent<i><b>/</b></i>forthcoming</dt> 
<dd>Specifies that imminent and forthcoming events are ones within the next <i>immiment</i> and <i>forthcoming</i> seconds, respectively.</dd> 
<dt><i>filename</i> | <b>-f</b><i>filename</i></dt> 
<dd>Reads the file <i>filename</i> instead of <b>./DatebookDB.pdb</b>. If the bare form is used, <i>filename</i> must start with a <b>.</b> or <b>/</b> (dot or slash).</dd>
</dl> <h2>BUGS</h2>
<p>The program is not configurable enough.</p>
<p>The option parsing is very grotty.</p>
<p>Proper character set conversion is not performed.</p> <h2>FILES</h2>
<dl> 
<dt><b>DatebookDB.pdb</b></dt> 
<dd>Default input file.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>PALM-DATEBOOK-REMINDERS</b> and this manpage were written by Ian Jackson &lt;ian@chiark.greenend.org.uk&gt;. They are Copyright 2003 Ian Jackson.</p>
<p>palm-datebook-reminders and this manpage are free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, consult the Free Software Foundation's website at www.fsf.org, or the GNU Project website at www.gnu.org.</p>
<p>Palm Datebook is a piece of proprietary software supplied with Palm organisers. Palm and Datebook are probably trademarks.</p>

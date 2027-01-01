---

title: "kgb-add-project(1)"
name: "kgb-add-project"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kgb-add-project/"
description: "kgb-add-project – helper script for adding new projects to kgb-bot configuration file"
---

<p>kgb-add-project – helper script for adding new projects to kgb-bot configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>kgb-add-project [--file configfile] [--dir configdir] [--net|--networks ircnetwork] [--save|--write] project-id ircchannel password</code></pre><h2>DESCRIPTION</h2>
<p><b>kgb-add-project</b> allows one to add new projects to <b>kgb-bot</b>'s configuration file from the command line. It writes the new config to stdout unless <i>--save|--write</i> is given.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><b>--file</b> configfile</dt> 
<dd>Optional. Defaults to <i>/etc/kgb-bot/kgb.conf</i>.</dd> 
<dt><b>--dir</b> configdir</dt> 
<dd>Optional. Defaults to <i>/etc/kgb-bot/kgb.conf.d/</i>. Used for writing config snippets for projects with <b>--save|--write</b>.</dd> 
<dt><b>--net|network</b> ircnetwork</dt> 
<dd>Optional. Defaults to <b>oftc</b>. Needs to be in the <i>networks</i> section of the configuration file.</dd> 
<dt><b>--save|--write</b></dt> 
<dd>Optional. Write new config back to file instead of stdout.</dd> 
<dt><b>project-id</b></dt> 
<dd><b>project-id</b> to be added.</dd> 
<dt><b>irchannel</b></dt> 
<dd>IRC channel where the new project sends its messages. If the channel doesn't start with a character denoting IRC channel (&quot;#&amp;+&quot;), then a hash sign is prepended.</dd> 
<dt><b>password</b></dt> 
<dd>Password for the new project.</dd>
</dl> <h2>EXAMPLE</h2>
<p><b>kgb-add-project</b> my-project \#projectchannel RudFiarced0</p> <h2>CAVEATS</h2>
<ul> <li><b>kgb-add-project</b> sorts the top-level sections of the configuration file in a fixed order and re-orders the subsections alphabetically.</li> <li>The output of <b>kgb-add-project</b> does not contain the comments that were present in the source configuration file.</li>
</ul> <h2>SEE ALSO</h2>
<dl> 
<dt>App::KGB</dt> 
 
<dt><b><a href="/docs/linux/man/1-kgb-bot/">kgb-bot</a></b>(1)</dt> 

</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2012 Damyan Ivanov</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.</p>

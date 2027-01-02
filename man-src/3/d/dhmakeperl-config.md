---
title: "DhMakePerl::Config(3)"
name: "dhmakeperl-config"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dhmakeperl-config/"
description: "DhMakePerl::Config – dh-make-perl configuration class"
---

<p>DhMakePerl::Config – dh-make-perl configuration class</p> <h2>METHODS</h2>
<dl> 
<dt><b>parse_command_line_options()</b></dt> 
<dd>Parses command line options and populates object members.</dd> 
<dt><b>parse_config_file()</b></dt> 
<dd>Parse configuration file. <i>config_file</i> member is used for location the file, if not set, <i>dh-make-perl.conf</i> file in <i>config_dir</i> is used.</dd> 
<dt><b>dump_config()</b></dt> 
<dd>Returns a string representation of all configuration options. Suitable for populating configuration file.</dd> 
<dt>check_obsolete_entries</dt> 
<dd>Checks for presence of deprecated/obsolete entries and warns/dies if any is found.</dd>
</dl> <h2>COPYRIGHT &amp; LICENSE</h2>
<dl> 
<dt>Copyright (C) 2008-2010 Damyan Ivanov &lt;dmn@debian.org&gt;</dt> 
 
<dt>Copyright (C) 2009-2019 Gregor Herrmann &lt;gregoa@debian.org&gt;</dt> 
 
<dt>Copyright (C) 2009 Ryan Niebur &lt;RyanRyan52@gmail.com&gt;</dt> 

</dl>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p>

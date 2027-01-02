---
title: "DhMakePerl::Command::refresh(3)"
name: "dhmakeperl-command-refresh"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dhmakeperl-command-refresh/"
description: "DhMakePerl::Command::refresh – dh-make-perl refresh implementation"
---

<p>DhMakePerl::Command::refresh – dh-make-perl refresh implementation</p> <h2>DESCRIPTION</h2>
<p>This module implements the <i>refresh</i> command of <b>dh-make-perl</b>(1).</p> <h2>METHODS</h2>
<dl> 
<dt>execute</dt> 
<dd>Provides <i>refresh</i> command implementation.</dd> 
<dt>drop_quilt( $control )</dt> 
<dd>removes quilt from <i>debian/rules</i>. Expects that <b>add_quilt()</b> was used to add quilt to <i>debian/rules</i>. <p>If <i>debian/README.source</i> exists, references to quilt are removed from it (and the file removed if empty after that).</p> <p>Both <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1) style (&quot;dh --with=quilt&quot;) and old-fashioned (&quot;$(QUILT_STAMPFN)&quot; target dependency) are supported.</p> </dd>
</dl> <h2>COPYRIGHT &amp; LICENSE</h2>
<dl> 
<dt>Copyright (C) 2008, 2009, 2010 Damyan Ivanov &lt;dmn@debian.org&gt;</dt> 
 
<dt>Copyright (C) 2010, 2014, 2019, 2026 gregor herrmann &lt;gregoa@debian.org&gt;</dt> 

</dl>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p>

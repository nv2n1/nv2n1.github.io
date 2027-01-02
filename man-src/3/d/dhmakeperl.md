---
title: "DhMakePerl(3)"
name: "dhmakeperl"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dhmakeperl/"
description: "DhMakePerl – create Debian source package from CPAN dist"
---

<p>DhMakePerl – create Debian source package from CPAN dist</p> <h2>VERSION</h2>
<p>Version 0.90</p> <h2>SYNOPSIS</h2>
<pre><code>    use DhMakePerl;
    DhMakePerl-&gt;run;</code></pre><h2>ACCESSORS</h2>
<dl> 
<dt>apt_contents</dt> 
<dd>Stores the cached copy of Debian::AptContents.</dd> 
<dt>cfg</dt> 
<dd>Stores the configuration, an instance of DhMakePerl::Config</dd>
</dl> <h2>CLASS METHODS</h2>
<dl> 
<dt>run( <i>%init</i><i></i> )</dt> 
<dd>Runs DhMakePerl. <p>Unless the %init contains an <i>cfg</i> member, constructs and instance of DhMakePerl::Config and assigns it to <i>$init</i><i>{cfg}</i>.</p> <p>Then determines the dh-make-perl command requested (via cfg-&gt;command), loads the appropriate <i>DhMakePerl::Command::$command</i> class, constructs an instance of it and calls its <i>execute</i> method.</p> </dd> 
<dt>get_apt_contents</dt> 
<dd>Returns (possibly cached) instance of Debian::AptContents.</dd>
</dl> <h2>COPYRIGHT &amp; LICENSE</h2>
<dl> 
<dt>Copyright (C) 2009, 2010 Damyan Ivanov &lt;dmn@debian.org&gt;</dt> 

</dl>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p>

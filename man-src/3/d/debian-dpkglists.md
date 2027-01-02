---
title: "Debian::DpkgLists(3)"
name: "debian-dpkglists"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debian-dpkglists/"
description: "Debian::DpkgLists – scan dpkg database for files/patterns"
---

<p>Debian::DpkgLists – scan dpkg database for files/patterns</p> <h2>SYNOPSIS</h2>
<pre><code>    my @packages = Debian::DpkgLists-&gt;scan_full_path('/full/file/path');
    my @packages = Debian::DpkgLists-&gt;scan_partial_path('file/path');
    my @packages = Debian::DpkgLists-&gt;scan_pattern(qr{freedom$});
    my @packages = Debian::DpkgLists-&gt;scan_perl_mod('Some::Module');</code></pre><h2>DESCRIPTION</h2>
<p><b>Debian::DpkgLists</b> is a module for easy searching of <b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1)'s package database which contains a simple list of full file names (including the leading slash).</p>
<p>There are a couple of different class methods for searching by full or partial path, a regular expression or a Perl module name.</p>
<p>Note that dpkg's database represent only dpkg's idea of what is installed on the system. If you want to also search in packages, available from the Debian archive but not installed locally, see Debian::AptContents.</p> <h2>CLASS-METHODS</h2>
<dl> 
<dt>scan_full_path ( <i>path</i> )</dt> 
<dd>Scans dpkg database for files, whose full path is equal to <i>path</i>. Use when you have the full path of the file you want, like &quot;/usr/bin/perl&quot;. <p>Returns a (possibly empty) list of packages containing <i>path</i>.</p> </dd> 
<dt>scan_partial_path ( <i>path</i> )</dt> 
<dd>Scans dpkg database for files, whose full path ends with <i>path</i>. Use when you only care about the file name or other trailing portion of the full path like &quot;bin/perl&quot; (matches &quot;/usr/bin/perl&quot; and &quot;/sbin/perl&quot;). <p>Returns a (possibly empty) list of packages containing files whose full path ends with <i>path</i>.</p> </dd> 
<dt>scan_pattern ( <i>pattern</i> )</dt> 
<dd>Scans dpkg database for files, whose full path matches <i>pattern</i>. <p>Returns a (possibly empty) list of packages containing files whose full path matches <i>pattern</i>.</p> </dd> 
<dt>scan_perl_mod ( <i>Module::Name</i> )</dt> 
<dd>Scans dpkg database for files, corresponding to given <i>Module::Name</i>. This is a shorthand method for &quot;scan_pattern&quot; with a pattern that matches &quot;/Module/Name.pm$&quot; in all directories in @INC. <p>Returns a (possibly empty) list of packages containing possible <i>Module::Name</i> files.</p> </dd>
</dl> <h2>AUTHOR</h2>
<dl> 
<dt>Damyan Ivanov &lt;dmn@debian.org&gt;</dt> 

</dl> <h2>COPYRIGHT &amp; LICENSE</h2>
<dl> 
<dt>Copyright (C) 2010 Damyan Ivanov &lt;dmn@debian.org&gt;</dt> 
 
<dt>Copyright (C) 2019-2020 gregor herrmann &lt;gregoa@debian.org&gt;</dt> 

</dl>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p>

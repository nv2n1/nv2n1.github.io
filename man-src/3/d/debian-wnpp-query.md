---
title: "Debian::WNPP::Query(3)"
name: "debian-wnpp-query"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debian-wnpp-query/"
description: "Debian::WNPP::Query – offline storage of Debian's work-needing package lists"
---

<p>Debian::WNPP::Query – offline storage of Debian's work-needing package lists</p> <h2>SYNOPSIS</h2>
<pre><code>    my $wnpp = Debian::WNPP::Query-&gt;new(
        {   cache_dir       =&gt; '/somewhere',
            network_enabled =&gt; 0,
            ttl             =&gt; 3600 * 24,
            bug_types       =&gt; [qw( ITP RFP )]
        }
    );
    my @bugs = $wnpp-&gt;bugs_for_package('ken-lee');</code></pre><h2>DESCRIPTION</h2>
<p>Debian::WNPP::Query provides a way to retrieve and cache the contents of Debian's &quot;Work-needing and prospective packages&quot; lists.</p> <h2>CONSTRUCTOR</h2>
<p><b>new</b> is the constructor. Initial field values are to be given as a hash reference.</p>
<p>If <b>cache_file</b> is given, it is read.</p> <h2>FIELDS</h2>
<dl> 
<dt>cache_file <i>path</i></dt> 
<dd>The path to the file holding the offline cache of the WNPP lists. If not specified, no cache is read or written.</dd> 
<dt>ttl <i>seconds</i></dt> 
<dd>The time after which the on-disk cache is considered too old and WNPP pages are retrieved afresh. Ignored if <b>cache_file</b> is not defined. Defaults to 86400 (1 day).</dd> 
<dt>bug_types <i>arrayref</i></dt> 
<dd>Specified which bug types to retrieve. For example, if you are interested in ITP and RFP bugs, there is no point in downloading, parsing and storing ITA/RFA/O bugs. By default all types of bugs are processed.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>bugs_for_package(<i>package</i>)</dt> 
<dd>Returns a list of bugs matching the given package name. Normally the list would contain only one bug, but there are no guarantees.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>Debian::WNPP::Bug</dt> 
 
<dt>&lt;https://www.debian.org/devel/wnpp/&gt;</dt> 

</dl> <h2>AUTHOR AND COPYRIGHT</h2>
<dl> 
<dt>Copyright (C) 2010 Damyan Ivanov &lt;dmn@debian.org&gt;</dt> 

</dl>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p>

---
title: "Debian::Rules(3)"
name: "debian-rules"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debian-rules/"
description: "Debian::Rules – handy manipulation of debian/rules"
---

<p>Debian::Rules – handy manipulation of debian/rules</p> <h2>SYNOPSIS</h2>
<pre><code>    my $r = Debian::Rules-&gt;new('debian/rules');
    my $r = Debian::Rules-&gt;new( { filename =&gt; 'debian/rules' } );
    $r-&gt;is_dhtiny &amp;&amp; print "Using the latest and greatest\n";
    $r-&gt;is_quiltified &amp;&amp; print "quilt rules the rules\n";
    # file contents changed externally
    $r-&gt;parse;
    $r-&gt;drop_quilt;
    $r-&gt;write;  # or undef($r);</code></pre><h2>DESCRIPTION</h2>
<p>Some times, one needs to know whether <i>debian/rules</i> uses the <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1) tiny variant, or whether it is integrated with <b><a href="/docs/linux/man/1-quilt/">quilt</a></b>(1). Debian::Rules provides facilities to check this, as well as adding/removing quilt integration.</p>
<p>Modified contents are written to file either vie the &quot;write&quot; method, or when the object reference goes out of scope (via DESTROY).</p> <h2>CONSTRUCTOR</h2>
<p>&quot;new&quot; is the standard Class::Accessor constructor, with the exception that if only one, non-reference argument is provided, it is treated as a value for the filename field.</p>
<p>If a file name is given, the constructor calls &quot;read&quot; to read the file contents into memory.</p>
<p>One of <b>filename</b> or <b>lines</b> is mandatory.</p> <h2>FIELDS</h2>
<dl> 
<dt>filename</dt> 
<dd>Contains the file name of the rules file.</dd> 
<dt>lines</dt> 
<dd>Reference to an array pointing to the rules file. Initialized by &quot;new&quot;.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>parse</dt> 
<dd>Parses the rules file and stores its findings for later use. Called automatically by is_dhtiny and is_quiltified. The result of the parsing is cached and subsequent calls to &quot;is_XXX&quot; use the cache. To force cache refresh (for example if the contents of the file have been changed), call &quot;parse&quot; again.</dd> 
<dt>is_dhtiny</dt> 
<dd>Returns true if the contents of the rules file seem to use the so called <i>tiny</i> variant offered by <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1). Tiny rules are detected by the presence of the following two lines:  <pre>    %:
            dh $@
    </pre> <p>(any options on the &quot;dh&quot; command line ignored).</p> </dd> 
<dt>is_quiltified</dt> 
<dd>Returns true if the contents of the rules file indicate that <b><a href="/docs/linux/man/1-quilt/">quilt</a></b>(1) is used. Various styles of &quot;quilt&quot; integration are detected:</dd>
</dl> <dl> 
<dt>dh --with=quilt</dt> 
 
<dt><i>quilt.make</i> with &quot;$(QUILT_STAMPFN)&quot; and &quot;unpatch&quot; targets.</dt> 

</dl> 
<dl> 
<dt>drop_quilt</dt> 
<dd>Removes <b><a href="/docs/linux/man/1-quilt/">quilt</a></b>(1) integration. Both <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1) <i>tiny</i> style (&quot;dh --with=quilt&quot;) and traditional (&quot;$(QUILT_STAMPFN)&quot; and &quot;unpatch&quot;) approaches are detected and removed.</dd> 
<dt>read [<i>file name</i>]</dt> 
<dd>Replaces the current rules content with the content of <i>filename</i>. If <i>filename</i> is not given, uses the value of the &quot;filename&quot; member.</dd> 
<dt>write [<i>filename</i>]</dt> 
<dd>Writes the in-memory contents <i>filename</i>. If not given, uses the value of the &quot;filename&quot; member. <p>If &quot;lines&quot; points to an empty array, the file is removed.</p> </dd>
</dl> <h2>COPYRIGHT &amp; LICENSE</h2>
<dl> 
<dt>Copyright (C) 2009, 2010 Damyan Ivanov &lt;dmn@debian.org&gt;</dt> 
 
<dt>Copyright (C) 2014, 2026 gregor herrmann &lt;gregoa@debian.org&gt;</dt> 

</dl>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p>

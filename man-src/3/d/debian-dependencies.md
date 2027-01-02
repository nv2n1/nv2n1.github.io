---
title: "Debian::Dependencies(3)"
name: "debian-dependencies"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debian-dependencies/"
description: "Debian::Dependencies – a list of Debian::Dependency objects"
---

<p>Debian::Dependencies – a list of Debian::Dependency objects</p> <h2>SYNOPSIS</h2>
<pre><code>    my $dl = Debian::Dependencies-&gt;new('perl, libfoo-perl (&gt;= 3.4)');
    print $dl-&gt;[1]-&gt;ver;      # 3.4
    print $dl-&gt;[1];           # libfoo-perl (&gt;= 3.4)
    print $dl;                # perl, libfoo-perl (&gt;= 3.4)
    $dl += 'libbar-perl';
    print $dl;                # perl, libfoo-perl (&gt;= 3.4), libbar-perl
    print Debian::Dependencies-&gt;new('perl') + 'libfoo-bar-perl';
                              # simple 'sum'
    print Debian::Dependencies-&gt;new('perl')
          + Debian::Dependencies-&gt;new('libfoo, libbar');
                              # add (concatenate) two lists
    print Debian::Dependencies-&gt;new('perl')
          + Debian::Dependency-&gt;new('foo');
                              # add dependency to a list</code></pre><h2>DESCRIPTION</h2>
<p>Debian::Dependencies a list of Debian::Dependency objects, with automatic construction and stringification.</p>
<p>Objects of this class are blessed array references. You can safely treat them as arrayrefs, as long as the elements you put in them are instances of the Debian::Dependency class.</p>
<p>When used in string context, Debian::Dependencies converts itself into a comma-delimited list of dependencies, suitable for dependency fields of <i>debian/control</i> files.</p> <h3>CLASS METHODS</h3>
<dl> 
<dt>new(dependency-string)</dt> 
<dd>Constructs a new Debian::Dependencies object. Accepts one scalar argument, which is parsed and turned into an arrayref of Debian::Dependency objects. Each dependency should be delimited by a comma and optional space. The exact regular expression is &quot;/\s*,\s*/&quot;.</dd>
</dl> <h3>OBJECT METHODS</h3>
<dl> 
<dt>add( <i>dependency</i>[, ... ] )</dt> 
<dd>Adds <i>dependency</i> (or a list of) to the list of dependencies. If the new dependency is a subset of or overlaps some of the old dependencies, it is not duplicated.  <pre>    my $d = Debian::Dependencies('foo, bar (&lt;=4)');
    $d-&gt;add('foo (&gt;= 4), bar');
    print &quot;$d&quot;;     # foo (&gt;= 4), bar (&gt;= 4)
    </pre> <p><i>dependency</i> can be either a Debian::Dependency object, a Debian::Deendencies object, or a string (in which case it is converted to an instance of the Debian::Dependencies class).</p> </dd> 
<dt>remove( <i>dependency</i>, ... )</dt> 
 
<dt>remove( <i>dependencies</i>, ... )</dt> 
<dd>Removes a dependency from the list of dependencies. Instances of Debian::Dependency and Debian::Dependencies classes are supported as arguments. <p>Any non-reference arguments are coerced to instances of Debian::Dependencies class.</p> <p>Only dependencies that are subset of the given dependencies are removed:</p>  <pre>    my $deps = Debian::Dependencies-&gt;new('foo (&gt;= 1.2), bar');
    $deps-&gt;remove('foo, bar (&gt;= 2.0)');
    print $deps;    # bar
    </pre> <p>Returns the list of the dependencies removed.</p> </dd> 
<dt>has( <i>dep</i> )</dt> 
<dd>Return true if the dependency list contains given dependency. In other words, this returns true if the list of dependencies guarantees that the given dependency will be satisfied. For example, &quot;foo, bar&quot; satisfies &quot;foo&quot;, but not &quot;foo (&gt;= 5)&quot;.</dd> 
<dt><b>prune()</b></dt> 
<dd>This method is deprecated. If you want to sort the dependency list, either call &quot;sort&quot; or use normal perl sorting stuff on the dereferenced array.</dd> 
<dt><b>sort()</b></dt> 
<dd>Sorts the dependency list by package name, version and relation.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Debian::Dependency</p> <h2>AUTHOR</h2>
<dl> 
<dt>Damyan Ivanov &lt;dmn@debian.org&gt;</dt> 

</dl> <h2>COPYRIGHT &amp; LICENSE</h2>
<dl> 
<dt>Copyright (C) 2008, 2009, 2010 Damyan Ivanov &lt;dmn@debian.org&gt;</dt> 
 
<dt>Copyright (C) 2009 gregor herrmann &lt;gregoa@debian.org&gt;</dt> 

</dl>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p>

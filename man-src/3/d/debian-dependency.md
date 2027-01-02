---
title: "Debian::Dependency(3)"
name: "debian-dependency"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debian-dependency/"
description: "Debian::Dependency – dependency relationship between Debian packages"
---

<p>Debian::Dependency – dependency relationship between Debian packages</p> <h2>SYNOPSIS</h2>
<pre><code>                                    # simple dependency
   my $d = Debian::Dependency-&gt;new( 'perl' );
                                    # also parses a single argument
   my $d = Debian::Dependency-&gt;new('perl (&gt;= 5.10)');
                                    # dependency with a version
   my $d = Debian::Dependency-&gt;new( 'perl', '5.10' );
                                    # dependency with version and relation
   my $d = Debian::Dependency-&gt;new( 'perl', '&gt;=', '5.10' );
   print $d-&gt;pkg;  # 'perl'
   print $d-&gt;ver;  # '5.10'
                                    # for people who like to type much
   my $d = Debian::Dependency-&gt;new( { pkg =&gt; 'perl', ver =&gt; '5.10', profile =&gt; '!nocheck' } );
   # stringification
   print "$d"      # 'perl (&gt;= 5.10)'
   # 'adding'
   $deps = $dep1 + $dep2;
   $deps = $dep1 + 'foo (&gt;= 1.23)'</code></pre><h3>CLASS_METHODS</h3><dl> 
<dt><b>new()</b></dt> 
<dd>Construct a new instance.</dd> 
<dt>new( { pkg =&gt; 'package', rel =&gt; '&gt;=', ver =&gt; '1.9', profile =&gt; '!nocheck' } )</dt> 
<dd>If a hash reference is passed as an argument, its contents are used to initialize the object. Only &quot;pkg&quot; is required.</dd> 
<dt>new( [ { pkg =&gt; 'foo' }, 'bar (&lt;= 3)' ] );</dt> 
<dd>If an array reference is passed as an argument, its elements are used for constructing a dependency with alternatives.</dd> 
<dt>new('foo (= 42)')</dt> 
 
<dt>new('foo (= 42) | bar')</dt> 
<dd>If a single argument is given, the construction is passed to the &quot;parse&quot; constructor.</dd> 
<dt>new( 'foo', '1.4' )</dt> 
<dd>Two arguments are interpreted as package name and version. The relation is assumed to be '&gt;='.</dd> 
<dt>new( 'foo', '=', '42' )</dt> 
<dd>Three arguments are interpreted as package name, relation and version.</dd> 
<dt>set</dt> 
<dd>Overrides the set method from Class::Accessor. Used to convert zero versions (for example <i>0</i> or <i>0.000</i>) to void versions.</dd> 
<dt><b>parse()</b></dt> 
<dd>Takes a single string argument and parses it. <p>Examples:</p> </dd>
</dl><dl> 
<dt>perl</dt> 
 
<dt>perl (&gt;= 5.8)</dt> 
 
<dt>libversion-perl (&lt;&lt; 3.4)</dt> 
 
<dt>libfoo (&gt;= 23) [amd64] &lt;stage1 !cross&gt;</dt> 

</dl><h3>FIELDS</h3><dl> 
<dt>pkg</dt> 
<dd>Contains the name of the package that is depended upon</dd> 
<dt>rel</dt> 
<dd>Contains the relation of the dependency. May be any of '&lt;&lt;', '&lt;=', '=', '&gt;=' or '&gt;&gt;'. Default is '&gt;='.</dd> 
<dt>ver</dt> 
<dd>Contains the version of the package the dependency is about. The value is an instance of Dpkg::Version class. If you set it to a scalar value, that is given to Dpkg::Version-&gt;<b>new()</b>.</dd>
</dl><p>"rel" and "ver" are either both present or both missing.</p><p>Examples</p><pre><code>    print $dep-&gt;pkg;
    $dep-&gt;ver('3.4');</code></pre><dl> 
<dt>profile</dt> 
<dd>Contains the &quot;restriction formulas&quot; (build profile) of a dependency; optional.</dd>
</dl><h2>METHODS</h2>
<dl> 
<dt>satisfies($dep)</dt> 
<dd>Returns true if <i>$dep</i><i></i> states a dependency that is already covered by this instance. In other words, if this method returns true, any package satisfying the dependency of this instance will also satisfy <i></i><i>$dep</i><i></i> ($dep is redundant in dependency lists where this instance is already present). <p><i>$dep</i><i></i> can be either an instance of the Debian::Dependency class, or a plain string.</p>  <pre>    my $dep  = Debian::Dependency-&gt;new('foo (&gt;= 2)');
    print $dep-&gt;satisfies('foo') ? 'yes' : 'no';             # no
    print $dep-&gt;satisfies('bar') ? 'yes' : 'no';             # no
    print $dep-&gt;satisfies('foo (&gt;= 2.1)') ? 'yes' : 'no';    # yes
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Debian::Dependencies</p> <h2>AUTHOR</h2>
<dl> 
<dt>Damyan Ivanov &lt;dmn@debian.org&gt;</dt> 

</dl> <h2>COPYRIGHT &amp; LICENSE</h2>
<dl> 
<dt>Copyright (C) 2008,2009,2010 Damyan Ivanov &lt;dmn@debian.org&gt;</dt> 
 
<dt>Copyright (C) 2019 gregor herrmann &lt;gregoa@debian.org&gt;</dt> 

</dl>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p>

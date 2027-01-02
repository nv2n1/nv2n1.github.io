---
title: "Debian::AptContents(3)"
name: "debian-aptcontents"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debian-aptcontents/"
description: "Debian::AptContents – parse/search through apt-file's Contents files"
---

<p>Debian::AptContents – parse/search through apt-file's Contents files</p> <h2>SYNOPSIS</h2>
<pre><code>    my $c = Debian::AptContents-&gt;new( { cache_dir =&gt; '~/.cache/dh-make-perl' } );
    my @pkgs = $c-&gt;find_file_packages('/usr/bin/foo');
    my $dep = $c-&gt;find_perl_module_package('Foo::Bar');</code></pre><h2>TODO</h2>
<p>This needs to really work not only for Perl modules.</p>
<p>A module specific to Perl modules is needed by dh-make-perl, but it can subclass Debian::AptContents, which needs to become more generic.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new</dt> 
<dd>Constructs new instance of the class. Expects at least &quot;cache_dir&quot; option.</dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>cache_dir</dt> 
<dd>(<b>mandatory</b>) Directory where the object stores its cache.</dd> 
<dt>homedir</dt> 
<dd>Legacy option to specify the cache directory.</dd> 
<dt>dist</dt> 
<dd>Used for filtering on the &quot;distributon&quot; part of the repository paths listed in sources.list. Default is empty, meaning no filtering.</dd> 
<dt>contents_files</dt> 
<dd>Arrayref of <i>Contents</i> file names. Default is to let <b>apt-file</b> find them.</dd> 
<dt>cache_file</dt> 
<dd>Path to the file with cached parsed information from all <i>Contents</i> files. Default is <i>Contents.cache</i> under &quot;cache_dir&quot;.</dd> 
<dt>cache</dt> 
<dd>Filled by &quot;read_cache&quot;. Used by &quot;find_file_packages&quot; and (obviously) &quot;store_cache&quot;</dd> 
<dt>verbose</dt> 
<dd>Verbosity level. 0 means silent, the bigger the more the jabber. Default is 1.</dd>
</dl> <h2>OBJECT METHODS</h2>
<dl> 
<dt>warning</dt> 
<dd>Used internally. Given a verbosity level and a message, prints the message to STDERR if the verbosity level is greater than or equal of the value of &quot;verbose&quot;.</dd> 
<dt>get_contents_files</dt> 
<dd>Reads <i>sources.list</i>, gives the repository paths to &quot;repo_source_to_contents_paths&quot; and returns an arrayref of file names of Contents files.</dd> 
<dt>read_cache</dt> 
<dd>Reads the cached parsed <i>Contents</i> files. If there are <i>Contents</i> files with more recent mtime than that of the cache (or if there is no cache at all), parses all <i>Contents</i> and stores the cache via &quot;store_cache&quot; for later invocation.</dd> 
<dt>store_cache</dt> 
<dd>Writes the contents of the parsed &quot;cache&quot; to the &quot;cache_file&quot;. <p>Storable is used to stream the data. Along with the information from <i>Contents</i> files, a time stamp is stored.</p> </dd> 
<dt>find_file_packages</dt> 
<dd>Returns a list of packages where the given file was found. <p><i>Contents</i> files store the package section together with package name. That is stripped.</p> <p>Returns an empty list of the file is not found in any package.</p> </dd> 
<dt>find_perl_module_package( $module, $version )</dt> 
<dd>Given Perl module name (e.g. Foo::Bar), returns a Debian::Dependency object representing the required Debian package and version. If the module is only in perl core, a suitable dependency on perl is returned. <p>For dual-lived modules, which are in perl and in a separate package, only the latter is returned, as the perl package has versioned Provides for them.</p> </dd>
</dl> <h2>AUTHOR</h2>
<dl> 
<dt>Damyan Ivanov &lt;dmn@debian.org&gt;</dt> 
 
<dt>gregor herrmann &lt;gregoa@debian.org&gt;</dt> 

</dl> <h2>COPYRIGHT &amp; LICENSE</h2>
<dl> 
<dt>Copyright (C) 2008, 2009, 2010, 2017 Damyan Ivanov &lt;dmn@debian.org&gt;</dt> 
 
<dt>Copyright (C) 2016, 2019 gregor herrmann &lt;gregoa@debian.org&gt;</dt> 

</dl>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p>

---
title: "File::BaseDir(3)"
name: "file-basedir"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-basedir/"
description: "File::BaseDir – Use the Freedesktop.org base directory specification"
---

<p>File::BaseDir – Use the Freedesktop.org base directory specification</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>SYNOPSIS</h2>
<pre><code> use File::BaseDir qw/xdg_data_files/;
 for ( xdg_data_files('mime/globs') ) {
   # do something
 }</code></pre><h2>DESCRIPTION</h2>
<p>This module can be used to find directories and files as specified by the Freedesktop.org Base Directory Specification. This specifications gives a mechanism to locate directories for configuration, application data and cache data. It is suggested that desktop applications for e.g. the GNOME, KDE or Xfce platforms follow this layout. However, the same layout can just as well be used for non-GUI applications.</p>
<p>This module forked from File::MimeInfo.</p>
<p>This module follows version 0.6 of BaseDir specification.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre> my $bd = File::BaseDir-&gt;new;
</pre>
<p>Simple constructor to allow calling functions as object oriented methods.</p> <h2>FUNCTIONS</h2>
<p>None of these are exported by default, but all functions can be exported by request. Also the groups &quot;:lookup&quot; and &quot;:vars&quot; are defined. The &quot;:vars&quot; group contains all the routines with a &quot;xdg_&quot; prefix. The &quot;:lookup&quot; group contains the routines to locate files and directories.</p> <h3>data_home</h3>
<pre> my $path = data_home(@path);
 my $path = $bd-&gt;data_home(@path);
</pre>
<p>Takes a list of file path elements and returns a new path by appending them to the data home directory. The new path does not need to exist. Use this when writing user specific application data.</p>
<p>Example:</p>

<pre> # data_home is: /home/USER/.local/share
 $path = $bd-&gt;data_home('Foo', 'Bar', 'Baz');
 # returns: /home/USER/.local/share/Foo/Bar/Baz
</pre> <h3>data_dirs</h3>
<pre> # :lookup
 my $dir = data_dirs(@path);
 my $dir = $bd-&gt;data_dirs(@path);
 my @dirs = data_dirs(@path);
 my @dirs = $bd-&gt;data_dirs(@path);
</pre>
<p>Looks for directories specified by @path in the data home and other data directories. Returns (possibly empty) list of readable directories. In scalar context only the first directory found is returned. Use this to lookup application data.</p> <h3>data_files</h3>
<pre> # :lookup
 my $file = data_files(@path);
 my $file = $bd-&gt;data_files(@path);
 my @files = data_files(@path);
 my @files = $bd-&gt;data_files(@path);
</pre>
<p>Looks for files specified by @path in the data home and other data directories. Only returns files that are readable. In scalar context only the first file found is returned. Use this to lookup application data.</p> <h3>config_home</h3>
<pre> # :lookup
 my $dir = config_home(@path);
 my $dir = $bd-&gt;config_home(@path);
</pre>
<p>Takes a list of path elements and appends them to the config home directory returning a new path. The new path does not need to exist. Use this when writing user specific configuration.</p> <h3>config_dirs</h3>
<pre> # :lookup
 my $dir = config_dirs(@path);
 my $dir = $bd-&gt;config_dirs(@path);
 my @dirs = config_dirs(@path);
 my @dirs = $bd-&gt;config_dirs(@path);
</pre>
<p>Looks for directories specified by @path in the config home and other config directories. Returns (possibly empty) list of readable directories. In scalar context only the first directory found is returned. Use this to lookup configuration.</p> <h3>config_files</h3>
<pre> # :lookup
 my $file = config_files(@path);
 my $file = $bd-&gt;config_files(@path);
 my @files = config_files(@path);
 my @files = $bd-&gt;config_files(@path);
</pre>
<p>Looks for files specified by @path in the config home and other config directories. Returns a (possibly empty) list of files that are readable. In scalar context only the first file found is returned. Use this to lookup configuration.</p> <h3>cache_home</h3>
<pre> # :lookup
 my $dir = cache_home(@path);
 my $dir = $bd-&gt;cache_home(@path);
</pre>
<p>Takes a list of path elements and appends them to the cache home directory returning a new path. The new path does not need to exist.</p> <h3>xdg_data_home</h3>
<pre> # :var
 my $dir = xdg_data_home;
 my $dir = $bd-&gt;xdg_data_home;
</pre>
<p>Returns either $ENV{XDG_DATA_HOME} or it's default value. Default is <i></i><i>$HOME</i><i>/.local/share</i>.</p> <h3>xdg_data_dirs</h3>
<pre> # :var
 my @dirs = xdg_data_dirs;
 my @dirs = $bd-&gt;xdg_data_dirs;
</pre>
<p>Returns either $ENV{XDG_DATA_DIRS} or it's default value as list. Default is <i>/usr/local/share</i>, <i>/usr/share</i>.</p> <h3>xdg_config_home</h3>
<pre> # :var
 my $dir = xdg_config_home;
 my $dir = $bd-&gt;xdg_config_home;
</pre>
<p>Returns either $ENV{XDG_CONFIG_HOME} or it's default value. Default is <i></i><i>$HOME</i><i>/.config</i>.</p> <h3>xdg_config_dirs</h3>
<pre> # :var
 my @dirs = xdg_config_dirs;
 my @dirs = $bd-&gt;xdg_config_dirs;
</pre>
<p>Returns either $ENV{XDG_CONFIG_DIRS} or it's default value as list. Default is <i>/etc/xdg</i>.</p> <h3>xdg_cache_home</h3>
<pre> # :var
 my $dir = xdg_cache_home;
 my $dir = $bd-&gt;xdg_cache_home;
</pre>
<p>Returns either $ENV{XDG_CACHE_HOME} or it's default value. Default is <i></i><i>$HOME</i><i>/.cache</i>.</p> <h2>NON-UNIX PLATFORMS</h2>
<p>The use of File::Spec ensures that all paths are returned in their native formats regardless of platform. On Windows this module will use the native environment variables, rather than the default on UNIX (which is traditionally $HOME).</p>
<p>Please note that the specification is targeting Unix platforms only and will only have limited relevance on other platforms. Any platform dependent behavior in this module should be considered an extension of the spec.</p> <h2>BACKWARDS COMPATIBILITY</h2>
<p>The methods &quot;xdg_data_files()&quot; and &quot;xdg_config_files()&quot; are exported for backwards compatibility with version 0.02. They are identical to &quot;data_files()&quot; and &quot;config_files()&quot; respectively but without the &quot;wantarray&quot; behavior.</p> <h2>AUTHORS</h2>
<ul> <li>Jaap Karssenberg || Pardus [Larus] &lt;pardus@cpan.org&gt;</li> <li>Graham Ollis &lt;plicease@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2003-2021 by Jaap Karssenberg || Pardus [Larus] &lt;pardus@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

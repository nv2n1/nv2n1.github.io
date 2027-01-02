---
title: "Config::Find(3)"
name: "config-find"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-find/"
description: "Config::Find – Find configuration files in the native OS fashion"
---

<p>Config::Find – Find configuration files in the native OS fashion</p> <h2>SYNOPSIS</h2>
<pre><code>  use Config::Find;
  my $filename=Config::Find-&gt;find;
  ...
  my $fn_foo=Config::Find-&gt;find( name =&gt; 'my_app/foo',
                                 mode =&gt; 'write',
                                 scope =&gt; 'user' );
  my $fn_bar=Config::Find-&gt;find( names =&gt; [qw(my_app/bar appbar)] );
  my $fh=Config::Find-&gt;open( name =&gt; 'foo',
                             scope =&gt; 'global',
                             mode =&gt; 'w' )
  my $fn=Config::Find-&gt;install( 'original/config/file.conf',
                                name =&gt; 'foo' );
  my $fn=Config::Find-&gt;find( file =&gt; $opt_c,
                             name =&gt; foo );</code></pre><h2>ABSTRACT</h2>
<p>Config::Find searches for configuration files using OS dependent heuristics.</p> <h2>DESCRIPTION</h2>
<p>Every OS has different rules for configuration files placement, this module allows one to easily find and create your app configuration files following those rules.</p>
<p>Config::Find references configuration files by the application name or by the application name and the configuration file name when the app uses several application files, i.e &quot;emacs&quot;, &quot;profile&quot;, &quot;apache/httpd&quot;, &quot;apache/ssl&quot;.</p>
<p>By default the $0 value is used to generate the configuration file name. To define it explicitly the keywords &quot;name&quot; or &quot;names&quot; have to be used:</p>
<dl> 
<dt>name =&gt; &quot;name&quot; or &quot;app/file&quot;</dt> 
<dd>picks the first configuration file matching that name.</dd> 
<dt>names =&gt; [qw(foo bar foo/bar)]</dt> 
<dd>picks the first configuration file matching any of the names passed.</dd>
</dl>
<p>Alternatively, the exact position for the file can be specified with the &quot;file&quot; keyword:</p>
<dl> 
<dt>file =&gt; &quot;/config/file/name.conf&quot;</dt> 
<dd>explicit position of the configuration file. <p>If undef is passed this entry is ignored and the search for the configuration file continues with the appropriate OS rules. This allows for:</p>  <pre>  use Config::Find;
  use Getopt::Std;
  our $opt_c;
  getopts('c:');
  my $fn=Config::Find-&gt;find(file =&gt; $opt_c)
    </pre> </dd>
</dl>
<p>Methods in this package also accept the optional arguments &quot;scope&quot; and &quot;mode&quot;:</p>
<dl> 
<dt>scope =&gt; &quot;user&quot; or &quot;global&quot;</dt> 
<dd>Configuration files can be private to the application user or global to the OS, i.e. in unix there is the global &quot;/etc/profile&quot; and the user &quot;~/.profile&quot;.</dd> 
<dt>mode =&gt; &quot;read&quot; or &quot;write&quot;</dt> 
<dd>In &quot;read&quot; mode already existent file names are returned, in &quot;write&quot; mode the file names point to where the configuration file has to be stored.</dd>
</dl> <h3>METHODS</h3>
<p>All the methods in this package are class methods (you don't need an object to call them).</p>
<dl> 
<dt>$fn=Config::Find-&gt;find(%opts)</dt> 
<dd>returns the name of the configuration file.</dd> 
<dt>$fh=Config::Find-&gt;open(%opts)</dt> 
<dd>returns a open file handle for the configuration file. In write mode, the file and any nonexistent parent directories are created.</dd> 
<dt>$fn=Config::Find-&gt;install($original, %opts)</dt> 
<dd>copies a configuration file to a convenient place.</dd>
</dl> <h2>BUGS</h2>
<p>Some Win32 operating systems are not completely implemented and default to inferior modes, but hey, this is a work in progress!!!</p>
<p>Contributions, bug reports, feedback and any kind of comments are welcome.</p> <h2>SEE ALSO</h2>
<p>Config::Find::Unix, Config::Find::Win32 for descriptions of the heuristics used to find the configuration files.</p>
<p>Config::Find::Any for information about adding support for a new OS.</p>
<p>Config::Auto give me the idea for this module.</p> <h2>AUTHOR</h2>
<p>Salvador Fandiño García, &lt;sfandino@yahoo.com&gt;</p> <h2>CONTRIBUTORS</h2>
<p>Barbie, &lt;barbie@missbarbell.co.uk&gt; (some bug fixes and documentation)</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2003-2015 by Salvador Fandiño García (sfandino@yahoo.com) Copyright 2015 by Barbie (barbie@missbarbell.co.uk)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

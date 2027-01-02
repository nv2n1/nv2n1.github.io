---
title: "Config::Find::Where(3)"
name: "config-find-where"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-find-where/"
description: "Config::Find::Where – Find locations in the native OS fashion"
---

<p>Config::Find::Where – Find locations in the native OS fashion</p> <h2>SYNOPSIS</h2>
<pre><code>  use Config::Find::Where;
  my $temp_dir=Config::Find::Where-&gt;temp_dir( name =&gt; 'my_app',
                                              scope =&gt; 'process',
                                              create =&gt; 1 );
  my $path=Config::Find::Where-&gt;bin_dir( scope =&gt; 'app' );
  system $path."/app_helper.exe";</code></pre><h2>ABSTRACT</h2>
<p>Config::Find searches for locations using OS dependent heuristics.</p> <h2>DESCRIPTION</h2>
<p>After releasing Config::Find I found much of its code could be reused to also find other interesting things like temporary directories, the script location, etc.</p>
<p>This module adds a public API to all the hidden functionality.</p> <h3>OPTIONS</h3>
<p>As in Config::Find, all the methods in this package accept a common set of options:</p>
<dl> 
<dt>name =&gt; &quot;name&quot; or &quot;name/more/names&quot;</dt> 
<dd>specifies the primary application name used to generate the location paths or to search for them.</dd> 
<dt>scope =&gt; &quot;user&quot;, &quot;global&quot;, &quot;app&quot; or &quot;process&quot;</dt> 
<dd>-</dd> 
<dt>create =&gt; 1</dt> 
<dd>creates any nonexistent directory in the path returned</dd>
</dl> <h3>METHODS</h3>
<p>All the methods in this package are class methods (you don't need an object to call them).</p>
<dl> 
<dt>$path=Config::Find::Where-&gt;temp_dir(%opts)</dt> 
<dd>returns a directory path inside a system temporary location. i.e.:  <pre>  Config::Find::Where-&gt;temp_dir( name =&gt;'hello/world',
                                 scope =&gt; 'process',
                                 create =&gt; 1 )
    </pre> <p>returns something similar to</p>  <pre>  '/tmp/jacks/hello/974/world/'
    </pre> <p>on unix like systems and</p>  <pre>  'C:\Windows\Temp\jacks\hello\974\world'
    </pre> <p>on some Windows ones ('jacks' is supposed to be the current user name and '974' the process number).</p> <p>The default scope for this method is &quot;user&quot;.</p> </dd> 
<dt>$path=Config::Find::Where-&gt;bin_dir(%opts)</dt> 
<dd>returns a place to find/place binary files. The default scope for this method is &quot;app&quot;. <p>i.e.</p>  <pre> Config::Find::Where-&gt;bin_dir()
    </pre> <p>returns the path to the directory where binaries are located.</p> <p>Note that this directory is not necessarily the same as the one containing the running script. See documentation for &quot;script_dir&quot; below.</p> </dd> 
<dt>$path=Config::Find::Where-&gt;var_dir(%opts)</dt> 
<dd>returns a place to find/place working files. <p>The default scope for this method is &quot;app&quot;.</p> </dd> 
<dt>$path = Config::Find::Where-&gt;lib_dir(%opts)</dt> 
<dd>returns a place to find/place library files. <p>The default scope for this method is &quot;app&quot;.</p> <p>For instance:</p>  <pre>  use lib =&gt; Config::Find::Where-&gt;lib_dir;
    </pre> </dd> 
<dt>$path = Config::Find::Where-&gt;application_dir(%opts)</dt> 
<dd>returns the application root directory.</dd> 
<dt>$name=Config::Find::Where-&gt;<b>script_name()</b></dt> 
<dd>returns the name of the running script without any path information</dd> 
<dt>$path=Config::Find::Where-&gt;<b>script_full_path()</b></dt> 
<dd>returns the name of the script as the absolute full path to it.</dd> 
<dt>$path=Config::Find::Where-&gt;<b>script_dir()</b></dt> 
<dd>returns the name of the directory containing the current script</dd> 
<dt>Config::Find::Where-&gt;create_dir($dir)</dt> 
<dd>creates directory $dir and any needed parents</dd> 
<dt>Config::Find::Where-&gt;create_parent_dir($file)</dt> 
<dd>recursively creates all the nonexistent parent directories for $file.</dd> 
<dt>Config::Find::Where-&gt;helper_path($file, %opts)</dt> 
<dd>searches for a script, based on the directories given in %opts, which are the same as <b>bin_dir()</b> method.</dd>
</dl> <h2>BUGS</h2>
<p>Some Win32 operating systems are not completely implemented and default to inferior modes, but hey, this is a work in progress!!!</p>
<p>Contributions, bug reports, feedback and any kind of comments are welcome.</p> <h2>SEE ALSO</h2>
<p>Config::Find</p> <h2>AUTHOR</h2>
<p>Salvador Fandiño García, &lt;sfandino@yahoo.com&gt;</p> <h2>CONTRIBUTORS</h2>
<p>Barbie, &lt;barbie@missbarbell.co.uk&gt; (some bug fixes and documentation)</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2003-2015 by Salvador Fandiño García (sfandino@yahoo.com) Copyright 2015 by Barbie (barbie@missbarbell.co.uk)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

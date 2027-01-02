---
title: "Poet::Environment(3)"
name: "poet-environment"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poet-environment/"
description: "Poet::Environment – Poet environment"
---

<p>Poet::Environment -- Poet environment</p> <h2>SYNOPSIS</h2>
<pre><code>    # In a script...
    use Poet::Script qw($poet);
    # In a module...
    use Poet qw($poet);
    # $poet is automatically available in Mason components
    # then...
    my $root_dir       = $poet-&gt;root_dir;
    my $file           = $poet-&gt;path("some/file.txt");
    my $path_to_script = $poet-&gt;bin_path("foo/bar.pl");
    my $path_to_lib    = $poet-&gt;lib_path("Foo/Bar.pm");</code></pre><h2>DESCRIPTION</h2>
<p>The Poet::Environment object contains information about the current environment and its directory paths.</p> <h2>PATH METHODS</h2>
<dl> 
<dt>root_dir</dt> 
<dd>Returns the root directory of the environment, i.e. where <i>.poet_root</i> is located.</dd> 
<dt>path (subpath)</dt> 
<dd>Returns the root directory with a relative <i>subpath</i> added. e.g. if the Poet environment root is &quot;/my/env/root&quot;, then  <pre>    $poet-&gt;path(&quot;somefile.txt&quot;);
       ==&gt; returns /my/env/root/somefile.txt
    </pre> </dd> 
<dt>bin_dir</dt> 
 
<dt>comps_dir</dt> 
 
<dt>conf_dir</dt> 
 
<dt>data_dir</dt> 
 
<dt>db_dir</dt> 
 
<dt>lib_dir</dt> 
 
<dt>logs_dir</dt> 
 
<dt>static_dir</dt> 
<dd>Returns the specified subdirectory, which by default will be just below the root dirctory. e.g. if the Poet environment root is &quot;/my/env/root&quot;, then  <pre>    $poet-&gt;conf_dir
       ==&gt; returns /my/env/root/conf
    $poet-&gt;lib_dir
       ==&gt; returns /my/env/root/lib
    </pre> </dd> 
<dt>bin_path (subpath)</dt> 
 
<dt>comps_path (subpath)</dt> 
 
<dt>conf_path (subpath)</dt> 
 
<dt>data_path (subpath)</dt> 
 
<dt>db_path (subpath)</dt> 
 
<dt>lib_path (subpath)</dt> 
 
<dt>logs_path (subpath)</dt> 
 
<dt>static_path (subpath)</dt> 
<dd>Returns the specified subdirectory with a relative <i>subpath</i> added. e.g. if the Poet environment root is &quot;/my/env/root&quot;, then  <pre>    $poet-&gt;conf_path(&quot;log4perl.conf&quot;);
       ==&gt; returns /my/env/root/conf/log4perl.conf
    $poet-&gt;lib_path(&quot;Data/Type.pm&quot;);
       ==&gt; returns /my/env/root/lib/Data/Type.pm
    </pre> </dd>
</dl> <h2>OTHER METHODS</h2>
<dl> 
<dt>app_class</dt> 
<dd>Returns the full class name to use for the specified class, depending on whether there is a subclass in the environment. e.g.  <pre>    $poet-&gt;app_class('Cache')
    </pre> <p>will return &quot;MyApp::Cache&quot; if that module exists, and otherwise &quot;Poet::Cache&quot;. This is used internally by Poet to implement auto subclassing.</p> </dd> 
<dt>app_name</dt> 
<dd>Returns the app name, e.g. 'MyApp', found in .poet_root.</dd> 
<dt>conf</dt> 
<dd>Returns the Poet::Conf object associated with the environment. Usually you'd access this by importing $conf.</dd> 
<dt>current_env</dt> 
<dd>A class method that returns the current (singleton) environment for the process. Usually you'd access this by importing $poet.</dd>
</dl> <h2>OBTAINING $poet SINGLETON</h2>
<p>In a script:</p>

<pre>    use Poet::Script qw($poet);
</pre>
<p>In a module:</p>

<pre>    use Poet qw($poet);
</pre>
<p>$poet is automatically available in components.</p>
<p>You can also get it via</p>

<pre>    my $poet = Poet::Environment-&gt;current_env;
</pre> <h2>CONFIGURING ENVIRONMENT SUBDIRECTORIES</h2>
<p>Any subdirectories other than conf_dir can be overridden in configuration. e.g.</p>

<pre>    # Override bin_dir
    env.bin_dir: /some/other/bin/dir
</pre>
<p>With this configuration in place,</p>

<pre>    $poet-&gt;bin_dir
       ==&gt; returns /some/other/bin/dir
    $poet-&gt;bin_path(&quot;foo/bar.pl&quot;)
       ==&gt; returns /some/other/bin/dir/foo/bar.pl
</pre> <h2>SEE ALSO</h2>
<p>Poet</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

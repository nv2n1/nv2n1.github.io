---
title: "Poet::Import(3)"
name: "poet-import"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poet-import/"
description: "Poet::Import – Import Poet quick vars and utilities"
---

<p>Poet::Import -- Import Poet quick vars and utilities</p> <h2>SYNOPSIS</h2>
<pre><code>    # In a script...
    use Poet::Script qw($conf $poet $log :file);
    # In a module...
    use Poet qw($conf $poet $log :file);</code></pre><h2>DESCRIPTION</h2>
<p>Poet makes it easy to import certain variables (known as &quot;quick vars&quot;) and utility sets into any script or module in your environment.</p>
<p>In a script:</p>

<pre>    use Poet::Script qw(...);
</pre>
<p>and in a module:</p>

<pre>    use Poet qw(...);
</pre>
<p>where &quot;...&quot; contains one or more quick var names (e.g. $conf, $poet) and/or utility tags (e.g. &quot;:file&quot;, &quot;:web&quot;).</p>
<p>(Note that &quot;use Poet::Script&quot; is also necessary for initializing the environment, even if you don't care to import anything, whereas &quot;use Poet&quot; has no effect other than importing.)</p> <h2>QUICK VARS</h2>
<p>Here is the built-in list of quick vars you can import. Some of the variables are singletons, and some of them are specific to each package they are imported into.</p>
<dl> 
<dt>$poet</dt> 
<dd>The global environment object, provided by Poet::Environment. This provides information such as the root directory and paths to subdirectories. <p>For backward compatibility this is also available as $env.</p> </dd> 
<dt>$conf</dt> 
<dd>The global configuration object, provided by Poet::Conf.</dd> 
<dt>$cache</dt> 
<dd>The cache for the current package, provided by Poet::Cache.</dd> 
<dt>$log</dt> 
<dd>The logger for the current package, provided by Poet::Log.</dd>
</dl> <h2>UTILITIES</h2> <h3>Default utilities</h3>
<p>The utilities in Poet::Util::Debug are always imported, with no tag necessary.</p> <h3>:file</h3>
<p>This tag imports all the utilities in Poet::Util::File.</p> <h3>:web</h3>
<p>This tag imports all the utilities in Poet::Util::Web. It is automatically included in all Mason components.</p> <h2>MASON COMPONENTS</h2>
<p>Every Mason component automatically gets this on top:</p>

<pre>    use Poet qw($conf $poet :web);
</pre>
<p>&quot;$m-&gt;cache&quot; and &quot;$m-&gt;log&quot; will get you the cache and log objects for a particular Mason component.</p> <h2>CUSTOMIZING</h2> <h3>Adding variables</h3>
<p>To add your own variable, define a method called provide_var_<i>varname</i> in &quot;MyApp::Import&quot;. For example to add a variable $dbh:</p>

<pre>    package MyApp::Import;
    use Poet::Moose;
    extends 'Poet::Import';
    method provide_var_dbh ($caller) {
        # Generate and return a dbh.
        # $caller is the package importing the variable.
        # $poet is the current Poet environment.
    }
</pre>
<p>&quot;provide_dbh&quot; can return a single global value, or a dynamic value depending on $caller.</p>
<p>Now your scripts and libraries can do</p>

<pre>    use Poet::Script qw($dbh);
    use Poet qw($dbh);
</pre> <h3>Adding utility tags</h3>
<p>To add your own utility tag, define a class &quot;MyApp::Util::Mytagname&quot; that exports a set of functions via the ':all' tag. For example:</p>

<pre>    package MyApp::Util::Hash;
    use Hash::Util qw(hash_seed all_keys);
    use Hash::MoreUtils qw(slice slice_def slice_exists);
    
    our @EXPORT_OK = qw(hash_seed all_keys slice slice_def slice_exists);
    our %EXPORT_TAGS = ( 'all' =&gt; \@EXPORT_OK );
    1;
</pre>
<p>Now your scripts and libraries can do</p>

<pre>    use Poet::Script qw(:hash);
    use Poet qw(:hash);
</pre> <h3>Other exports</h3>
<p>To export other general things to the calling class, you can override &quot;export_to_class&quot;, which takes the calling class as its argument. e.g.</p>

<pre>    package MyApp::Import;
    use Poet::Moose;
    extends 'Poet::Import';
    before 'export_to_class' =&gt; sub {
        my ($self, $class) = @_;
        no strict 'refs';
        %{$class . &quot;::some_name&quot;} = ...;
    }
</pre> <h2>SEE ALSO</h2>
<p>Poet</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

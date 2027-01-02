---
title: "Module::Extract::Use(3)"
name: "module-extract-use"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-extract-use/"
description: "Module::Extract::Use – Discover the modules a module explicitly uses"
---

<p>Module::Extract::Use – Discover the modules a module explicitly uses</p> <h2>SYNOPSIS</h2>
<pre><code>        use Module::Extract::Use;
        my $extor = Module::Extract::Use-&gt;new;
        my @modules = $extor-&gt;get_modules( $file );
        if( $extor-&gt;error ) { ... }
        my $details = $extor-&gt;get_modules_with_details( $file );
        foreach my $detail ( @$details ) {
                printf "%s %s imports %s\n",
                        $detail-&gt;module, $detail-&gt;version,
                        join ' ', @{ $detail-&gt;imports }
                }</code></pre><h2>DESCRIPTION</h2>
<p>Extract the names of the modules used in a file using a static analysis. Since this module does not run code, it cannot find dynamic uses of modules, such as &quot;eval &quot;require $class&quot;&quot;. It only reports modules that the file loads directly or are in the import lists for parent or base.</p>
<p>The module can handle the conventional inclusion of modules with either &quot;use&quot; or &quot;require&quot; as the statement:</p>

<pre>        use Foo;
        require Foo;
        use Foo 1.23;
        use Foo qw(this that);
</pre>
<p>It now finds &quot;require&quot; as an expression, which is useful to lazily load a module once (and may be faster):</p>

<pre>        sub do_something {
                state $rc = require Foo;
                ...
                }
</pre>
<p>Additionally, it finds module names used with &quot;parent&quot; and &quot;base&quot;, either of which establishes an inheritance relationship:</p>

<pre>        use parent qw(Foo);
        use base qw(Foo);
</pre>
<p>In the case of namespaces found in &quot;base&quot; or &quot;parent&quot;, the value of the &quot;direct&quot; method is false. In all other cases, it is true. You can then skip those namespaces:</p>

<pre>        my $details = $extor-&gt;get_modules_with_details( $file );
        foreach my $detail ( @$details ) {
                next unless $detail-&gt;direct;
                ...
                }
</pre>
<p>This module does not discover runtime machinations to load something, such as string evals:</p>

<pre>        eval &quot;use Foo&quot;;
        my $bar = 'Bar';
        eval &quot;use $bar&quot;;
</pre>
<p>If you want that, you might consider Module::ExtractUse (a confusingly similar name).</p>
<dl> 
<dt>new</dt> 
<dd>Makes an object. The object doesn't do anything just yet, but you need it to call the methods.</dd> 
<dt>init</dt> 
<dd>Set up the object. You shouldn't need to call this yourself.</dd> 
<dt>get_modules( FILE )</dt> 
<dd>Returns a list of namespaces explicity use-d in FILE. Returns the empty list if the file does not exist or if it can't parse the file. <p>Each used namespace is only in the list even if it is used multiple times in the file. The order of the list does not correspond to anything so don't use the order to infer anything.</p> </dd> 
<dt>get_modules_with_details( FILE )</dt> 
<dd>Returns a list of hash references, one reference for each namespace explicitly use-d in FILE. Each reference has keys for:  <pre>        namespace - the namespace, always defined
        version   - defined if a module version was specified
        imports   - an array reference to the import list
        pragma    - true if the module thinks this namespace is a pragma
        direct    - false if the module name came from parent or base
    </pre> <p>Each used namespace is only in the list even if it is used multiple times in the file. The order of the list does not correspond to anything so don't use the order to infer anything.</p> </dd> 
<dt>error</dt> 
<dd>Return the error from the last call to &quot;get_modules&quot;.</dd>
</dl>  <h2>SEE ALSO</h2>
<p>Module::ScanDeps, Module::Extract</p> <h2>SOURCE AVAILABILITY</h2>
<p>The source code is on GitHub:</p>

<pre>        https://github.com/briandfoy/module-extract-use
</pre> <h2>AUTHOR</h2>
<p>brian d foy, &quot;&lt;briandfoy@pobox.com&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2008-2026, brian d foy &quot;&lt;briandfoy@pobox.com&gt;&quot;. All rights reserved.</p>
<p>This project is under the Artistic License 2.0.</p>

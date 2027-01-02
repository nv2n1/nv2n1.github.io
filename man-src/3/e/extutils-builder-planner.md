---
title: "ExtUtils::Builder::Planner(3)"
name: "extutils-builder-planner"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-builder-planner/"
description: "ExtUtils::Builder::Planner – An ExtUtils::Builder Plan builder"
---

<p>ExtUtils::Builder::Planner – An ExtUtils::Builder Plan builder</p> <h2>VERSION</h2>
<p>version 0.020</p> <h2>SYNOPSIS</h2>
<pre><code> my $planner = ExtUtils::Builder::Planner-&gt;new;
 $planner-&gt;create_node(
     target       =&gt; 'foo',
     dependencies =&gt; [ 'bar' ],
     actions      =&gt; \@actions,
 );
 my $plan = $planner-&gt;materialize;</code></pre><h2>DESCRIPTION</h2>
<p>A Planner is an object that creates a Plan that can be executed.</p>
<p>The primary objective of this class is to gather a set of nodes (triplets of target, dependencies and actions), that represent building graph. To aid building this graph, this modules provides filesets to filter and transform filenames. Delegates can be mixed into the planner to aid in building these nodes and filesets. Extensions are a collection of such delegates.</p> <h2>METHODS</h2> <h3>add_node($node)</h3>
<p>This adds an ExtUtils::Builder::Node to the planner. It will also be added to the 'all-files' fileset if it's a file node.</p> <h3>create_node(%args)</h3>
<p>This creates a new node and adds it to the planner using &quot;add_node&quot;. It takes the same named arguments as &quot;ExtUtils::Builder::Node&quot;.</p>
<ul> <li>target <p>The target of the node. This is mandatory.</p> </li> <li>dependencies <p>The list of dependencies for this node.</p> </li> <li>actions <p>The actions to perform to create or update this node.</p> </li> <li>type <p>This marks the type of the node: &quot;file&quot; or &quot;phony&quot;, defaulting to the former.</p> </li>
</ul> <h3>merge_plan($plan)</h3>
<p>This merges all nodes of the plan to the planner.</p> <h3>add_delegate($name, $sub)</h3>
<p>This adds $sub as a helper method to this planner, with the name $name.</p> <h3>create_phony($target, @dependencies)</h3>
<p>This is a helper function that calls &quot;create_node&quot; for a action-free phony target.</p> <h3>create_filter(%options)</h3>
<p>This will filter an existing fileset based on a condition, and return the name of the new fileset.</p>
<ul> <li>condition <p>If this callback returns true the file will be included in the new filesets.</p> </li> <li>on <p>this sets the input fileset, it defaults to c&lt;'all-files'&gt;.</p> </li> <li>name <p>this sets the name of the new set, if none is given one will be generated.</p> </li>
</ul> <h3>create_pattern(%options)</h3>
<p>This is a wrapper for &quot;add_filter&quot; for various common constructs. It takes several named options, at the moment at least one of &quot;file&quot; or &quot;dir&quot; is mandatory.</p>
<ul> <li>file <p>A unix glob pattern that each filename is compared to, e.g. '*.pm'.</p> </li> <li>dir <p>The directory under which files should be (e.g. 'lib').</p> </li> <li>negate <p>This negates all the match.</p> </li> <li>on <p>this sets the input fileset, it defaults to 'all-files'.</p> </li> <li>name <p>this sets the name of the new set, if none is given one will be generated.</p> </li>
</ul> <h3>create_subst(%options)</h3>
<p>This creates a new node based on the old one (source).</p>
<dl> 
<dt>•</dt> 
<dd>subst <p>This callback is called for all entries in the input set. It should do two things:</p> </dd>
</dl> <dl> 
<dt>1. Return the name of the new target node.</dt> 
 
<dt>2. It should add a node to create the target from the source. The node should have source as its dependency.</dt> 

</dl> 
<ul> <li>on <p>this sets the input fileset, it defaults to c&lt;'all-files'&gt;.</p> </li> <li>name <p>this sets the name of the new set, if none is given one will be generated.</p> </li>
</ul> <h3>add_seen($filename)</h3>
<p>This marks a file as existing on the filesystem by adding it to the 'all-files' fileset.</p> <h3>load_extension($extension, $version, %options)</h3>
<p>This adds the delegate from the given module. If $version is defined it will verify if the extension is at least that version.</p>
<p>&quot;load_module&quot; is a depreciated alias for this function.</p> <h3><b>new_scope()</b></h3>
<p>This opens a new scope on the planner. It return a child planner that shared the build tree state with its parent, but any delegated added to it will not be added to the parent.</p> <h3>run_dsl($filename)</h3>
<p>This runs $filename as a DSL file. This is a script file that includes Planner methods as functions. For example:</p>

<pre> use strict;
 use warnings;
 load_extension(&quot;Foo&quot;);
 add_foo(&quot;a.foo&quot;, &quot;a.bar&quot;);
 create_subst(
     on    =&gt; create_pattern(file =&gt; '*.src'),
     subst =&gt; sub {
             my ($source) = @_;
                 my $target = $source =~ s/\.src$//r;
         return create_node(
             target       =&gt; $target,
             dependencies =&gt; [ $source ],
             actions      =&gt; [
                command('convert', $target, $source),
                function(module =&gt; 'Foo', function =&gt; 'bar'),
                code(code =&gt; 'print &quot;Hello World&quot;'),
             ],
         );
     },
 );
</pre>
<p>This will also add &quot;command&quot;, &quot;function&quot; and &quot;code&quot; helper functions that correspond to ExtUtils::Builder::Action::Command, ExtUtils::Builder::Action::Function and ExtUtils::Builder::Action::Code respectively.</p> <h3><b>materialize()</b></h3>
<p>This returns a new ExtUtils::Builder::Plan object based on the planner.</p> <h3><b>self()</b></h3>
<p>This returns the planner.</p> <h3><b>outer()</b></h3>
<p>This returns the planner matching the outer scope of the current planner object.</p> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

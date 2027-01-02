---
title: "Catalyst::Dispatcher(3)"
name: "catalyst-dispatcher"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-dispatcher/"
description: "Catalyst::Dispatcher – The Catalyst Dispatcher"
---

<p>Catalyst::Dispatcher – The Catalyst Dispatcher</p> <h2>SYNOPSIS</h2>
<pre><code>See Catalyst.</code></pre><h2>DESCRIPTION</h2>
<p>This is the class that maps public urls to actions in your Catalyst application based on the attributes you set.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Construct a new dispatcher.</p> <h3>$self-&gt;preload_dispatch_types</h3>
<p>An arrayref of pre-loaded dispatchtype classes</p>
<p>Entries are considered to be available as &quot;Catalyst::DispatchType::CLASS&quot; To use a custom class outside the regular &quot;Catalyst&quot; namespace, prefix it with a &quot;+&quot;, like so:</p>

<pre>    +My::Dispatch::Type
</pre> <h3>$self-&gt;postload_dispatch_types</h3>
<p>An arrayref of post-loaded dispatchtype classes</p>
<p>Entries are considered to be available as &quot;Catalyst::DispatchType::CLASS&quot; To use a custom class outside the regular &quot;Catalyst&quot; namespace, prefix it with a &quot;+&quot;, like so:</p>

<pre>    +My::Dispatch::Type
</pre> <h3>$self-&gt;dispatch($c)</h3>
<p>Delegate the dispatch to the action that matched the url, or return a message about unknown resource</p> <h3>$self-&gt;visit( $c, $command [, \@arguments ] )</h3>
<p>Documented in Catalyst</p> <h3>$self-&gt;go( $c, $command [, \@arguments ] )</h3>
<p>Documented in Catalyst</p> <h3>$self-&gt;forward( $c, $command [, \@arguments ] )</h3>
<p>Documented in Catalyst</p> <h3>$self-&gt;detach( $c, $command [, \@arguments ] )</h3>
<p>Documented in Catalyst</p> <h3>$self-&gt;prepare_action($c)</h3>
<p>Find an dispatch type that matches $c-&gt;req-&gt;path, and set args from it.</p> <h3>$self-&gt;get_action( $action_name, $namespace )</h3>
<p>returns a named action from a given namespace. $action_name may be a relative path on that $namespace such as</p>

<pre>    $self-&gt;get_action('../bar', 'foo/baz');
</pre>
<p>In which case we look for the action at 'foo/bar'.</p> <h3>$self-&gt;get_action_by_path( $path );</h3>
<p>Returns the named action by its full private path.</p>
<p>This method performs some normalization on $path so that if it includes '..' it will do the right thing (for example if $path is '/foo/../bar' that is normalized to '/bar'.</p> <h3>$self-&gt;get_actions( $c, $action, $namespace )</h3> <h3>$self-&gt;get_containers( $namespace )</h3>
<p>Return all the action containers for a given namespace, inclusive</p> <h3>$self-&gt;uri_for_action($action, \@captures)</h3>
<p>Takes a Catalyst::Action object and action parameters and returns a URI part such that if $c-&gt;req-&gt;path were this URI part, this action would be dispatched to with $c-&gt;req-&gt;captures set to the supplied arrayref.</p>
<p>If the action object is not available for external dispatch or the dispatcher cannot determine an appropriate URI, this method will return undef.</p> <h3>expand_action</h3>
<p>expand an action into a full representation of the dispatch. mostly useful for chained, other actions will just return a single action.</p> <h3>$self-&gt;register( $c, $action )</h3>
<p>Make sure all required dispatch types for this action are loaded, then pass the action to our dispatch types so they can register it if required. Also, set up the tree with the action containers.</p> <h3>$self-&gt;setup_actions( $class, $context )</h3>
<p>Loads all of the pre-load dispatch types, registers their actions and then loads all of the post-load dispatch types, and iterates over the tree of actions, displaying the debug information if appropriate.</p> <h3>$self-&gt;dispatch_type( $type )</h3>
<p>Get the DispatchType object of the relevant type, i.e. passing $type of &quot;Chained&quot; would return a Catalyst::DispatchType::Chained object (assuming of course it's being used.)</p> <h3>meta</h3>
<p>Provided by Moose</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>

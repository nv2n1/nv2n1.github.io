---
title: "Catalyst::Action(3)"
name: "catalyst-action"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-action/"
description: "Catalyst::Action – Catalyst Action"
---

<p>Catalyst::Action – Catalyst Action</p> <h2>SYNOPSIS</h2>
<pre><code>    &lt;form action="[%c.uri_for(c.action)%]"&gt;
    $c-&gt;forward( $action-&gt;private_path );</code></pre><h2>DESCRIPTION</h2>
<p>This class represents a Catalyst Action. You can access the object for the currently dispatched action via $c-&gt;action. See the Catalyst::Dispatcher for more information on how actions are dispatched. Actions are defined in Catalyst::Controller subclasses.</p> <h2>METHODS</h2> <h3>attributes</h3>
<p>The sub attributes that are set for this action, like Local, Path, Private and so on. This determines how the action is dispatched to.</p> <h3>class</h3>
<p>Returns the name of the component where this action is defined. Derived by calling the catalyst_component_name method on each component.</p> <h3>code</h3>
<p>Returns a code reference to this action.</p> <h3>dispatch( $c )</h3>
<p>Dispatch this action against a context.</p> <h3>execute( $controller, $c, @args )</h3>
<p>Execute this action's coderef against a given controller with a given context and arguments</p> <h3>match( $c )</h3>
<p>Check Args attribute, and makes sure number of args matches the setting. Always returns true if Args is omitted.</p> <h3>match_captures ($c, $captures)</h3>
<p>Can be implemented by action class and action role authors. If the method exists, then it will be called with the request context and an array reference of the captures for this action.</p>
<p>Returning true from this method causes the chain match to continue, returning makes the chain not match (and alternate, less preferred chains will be attempted).</p> <h3>match_captures_constraints ($c, \@captures);</h3>
<p>Does the \@captures given match any constraints (if any constraints exist). Returns true if you ask but there are no constraints.</p> <h3>match_args($c, $args)</h3>
<p>Does the Args match or not?</p> <h3>resolve_type_constraint</h3>
<p>Tries to find a type constraint if you have on on a type constrained method.</p> <h3>compare</h3>
<p>Compares 2 actions based on the value of the &quot;Args&quot; attribute, with no &quot;Args&quot; having the highest precedence.</p> <h3>equals</h3>
<pre>    if( $action-&gt;equal($other_action) ) { ... }
</pre>
<p>Returns true if the two actions are equal.</p> <h3>namespace</h3>
<p>Returns the private namespace this action lives in.</p> <h3>reverse</h3>
<p>Returns the private path for this action.</p> <h3>private_path</h3>
<p>Returns absolute private path for this action. Unlike &quot;reverse&quot;, the &quot;private_path&quot; of an action is always suitable for passing to &quot;forward&quot;.</p> <h3>name</h3>
<p>Returns the sub name of this action.</p> <h3>number_of_args</h3>
<p>Returns the number of args this action expects. This is 0 if the action doesn't take any arguments and undef if it will take any number of arguments.</p> <h3>normalized_arg_number</h3>
<p>The number of arguments (starting with zero) that the current action defines, or undefined if there is not defined number of args (which is later treated as, &quot; as many arguments as you like&quot;).</p> <h3>comparable_arg_number</h3>
<p>For the purposes of comparison we normalize 'number_of_args' so that if it is undef we mean ~0 (as many args are we can think of).</p> <h3>number_of_captures</h3>
<p>Returns the number of captures this action expects for Chained actions.</p> <h3>list_extra_info</h3>
<p>A HashRef of key-values that an action can provide to a debugging screen</p> <h3>scheme</h3>
<p>Any defined scheme for the action</p> <h3>meta</h3>
<p>Provided by Moose.</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>

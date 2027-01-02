---
title: "Catalyst::DispatchType::Path(3)"
name: "catalyst-dispatchtype-path"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-dispatchtype-path/"
description: "Catalyst::DispatchType::Path – Path DispatchType"
---

<p>Catalyst::DispatchType::Path – Path DispatchType</p> <h2>SYNOPSIS</h2>
<pre><code>See Catalyst::DispatchType.</code></pre><h2>DESCRIPTION</h2>
<p>Dispatch type managing full path matching behaviour. For more information on dispatch types, see:</p>
<ul> <li>Catalyst::Manual::Intro for how they affect application authors</li> <li>Catalyst::DispatchType for implementation information.</li>
</ul> <h2>METHODS</h2> <h3>$self-&gt;list($c)</h3>
<p>Debug output for Path dispatch points</p> <h3>$self-&gt;match( $c, $path )</h3>
<p>For each action registered to this exact path, offers the action a chance to match the path (in the order in which they were registered). Succeeds on the first action that matches, if any; if not, returns 0.</p> <h3>$self-&gt;register( $c, $action )</h3>
<p>Calls register_path for every Path attribute for the given $action.</p> <h3>$self-&gt;register_path($c, $path, $action)</h3>
<p>Registers an action at a given path.</p> <h3>$self-&gt;uri_for_action($action, $captures)</h3>
<p>get a URI part for an action; always returns undef is $captures is set since Path actions don't have captures</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>

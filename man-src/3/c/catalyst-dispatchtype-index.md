---
title: "Catalyst::DispatchType::Index(3)"
name: "catalyst-dispatchtype-index"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-dispatchtype-index/"
description: "Catalyst::DispatchType::Index – Index DispatchType"
---

<p>Catalyst::DispatchType::Index – Index DispatchType</p> <h2>SYNOPSIS</h2>
<pre><code>See Catalyst::DispatchType.</code></pre><h2>DESCRIPTION</h2>
<p>Dispatch type managing behaviour for index pages. For more information on dispatch types, see:</p>
<ul> <li>Catalyst::Manual::Intro for how they affect application authors</li> <li>Catalyst::DispatchType for implementation information.</li>
</ul> <h2>METHODS</h2> <h3>$self-&gt;match( $c, $path )</h3>
<p>Check if there's an index action for a given path, and set it up to use it if there is; only matches a full URI - if $c-&gt;req-&gt;args is already set this DispatchType is guaranteed not to match.</p> <h3>$self-&gt;register( $c, $action )</h3>
<p>Register an action with this DispatchType.</p> <h3>$self-&gt;uri_for_action( $action, $captures )</h3>
<p>get a URI part for an action; always returns undef is $captures is set since index actions don't have captures</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>

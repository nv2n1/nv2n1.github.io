---
title: "Catalyst::DispatchType::Default(3)"
name: "catalyst-dispatchtype-default"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-dispatchtype-default/"
description: "Catalyst::DispatchType::Default – Default DispatchType"
---

<p>Catalyst::DispatchType::Default – Default DispatchType</p> <h2>SYNOPSIS</h2>
<pre><code>See Catalyst::DispatchType.</code></pre><h2>DESCRIPTION</h2>
<p>Dispatch type managing default behaviour. For more information on dispatch types, see:</p>
<ul> <li>Catalyst::Manual::Intro for how they affect application authors</li> <li>Catalyst::DispatchType for implementation information.</li>
</ul> <h2>METHODS</h2> <h3>$self-&gt;match( $c, $path )</h3>
<p>If path is empty (i.e. all path parts have been converted into args), attempts to find a default for the namespace constructed from the args, or the last inherited default otherwise and will match that.</p>
<p>If path is not empty, never matches since Default will only match if all other possibilities have been exhausted.</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>

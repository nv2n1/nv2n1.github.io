---
title: "Catalyst::DispatchType(3)"
name: "catalyst-dispatchtype"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-dispatchtype/"
description: "Catalyst::DispatchType – DispatchType Base Class"
---

<p>Catalyst::DispatchType – DispatchType Base Class</p> <h2>SYNOPSIS</h2>
<pre><code>See Catalyst.</code></pre><h2>DESCRIPTION</h2>
<p>This is an abstract base class for Dispatch Types.</p>
<p>From a code perspective, dispatch types are used to find which actions to call for a given request URL. Website authors will typically work with them via subroutine names attributes; a description of dispatch at the attribute/URL level is given in Catalyst::Manual::Intro.</p> <h2>METHODS</h2> <h3>$self-&gt;list($c)</h3>
<p>abstract method, to be implemented by dispatchtypes. Called to display info in debug log.</p> <h3>$self-&gt;match( $c, $path )</h3>
<p>abstract method, to be implemented by dispatchtypes. Returns true if the dispatch type matches the given path</p> <h3>$self-&gt;register( $c, $action )</h3>
<p>abstract method, to be implemented by dispatchtypes. Takes a context object and a Catalyst::Action object.</p>
<p>Should return true if it registers something, or false otherwise.</p> <h3>$self-&gt;uri_for_action( $action, \@captures )</h3>
<p>abstract method, to be implemented by dispatchtypes. Takes a Catalyst::Action object and an arrayref of captures, and should return either a URI part which if placed in $c-&gt;req-&gt;path would cause $self-&gt;match to match this action and set $c-&gt;req-&gt;captures to the supplied arrayref, or undef if unable to do so.</p> <h3>$self-&gt;expand_action</h3>
<p>Default fallback, returns nothing. See Catalyst::Dispatcher for more info about expand_action.</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>

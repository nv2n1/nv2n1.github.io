---
title: "Catalyst::ActionContainer(3)"
name: "catalyst-actioncontainer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-actioncontainer/"
description: "Catalyst::ActionContainer – Catalyst Action Container"
---

<p>Catalyst::ActionContainer – Catalyst Action Container</p> <h2>SYNOPSIS</h2>
<pre><code>See Catalyst.</code></pre><h2>DESCRIPTION</h2>
<p>This is a container for actions. The dispatcher sets up a tree of these to represent the various dispatch points in your application.</p> <h2>METHODS</h2> <h3>new(\%data | $part)</h3>
<p>Can be called with { part =&gt; $part, actions =&gt; \%actions } for full construction or with just a part, which will result in an empty actions hashref to be populated via add_action later</p> <h3>get_action($name)</h3>
<p>Returns an action from this container based on the action name, or undef</p> <h3>add_action($action, [ $name ])</h3>
<p>Adds an action, optionally providing a name to override $action-&gt;name</p> <h3>actions</h3>
<p>Accessor to the actions hashref, containing all actions in this container.</p> <h3>part</h3>
<p>Accessor to the path part this container resolves to. Also what the container stringifies to.</p> <h3>meta</h3>
<p>Provided by Moose</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>

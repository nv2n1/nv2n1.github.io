---
title: "Catalyst::View(3)"
name: "catalyst-view"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-view/"
description: "Catalyst::View – Catalyst View base class"
---

<p>Catalyst::View – Catalyst View base class</p> <h2>SYNOPSIS</h2>
<pre><code>    package Catalyst::View::Homebrew;
    use base qw/Catalyst::View/;
    sub process {
    # template processing goes here.
    }</code></pre><h2>DESCRIPTION</h2>
<p>This is the Catalyst View base class. It's meant to be used as a base class by Catalyst views.</p>
<p>As a convention, views are expected to read template names from $c-&gt;stash-&gt;{template}, and put the output into $c-&gt;res-&gt;body. Some views default to render a template named after the dispatched action's private name. (See Catalyst::Action.)</p> <h2>METHODS</h2>
<p>Implements the same methods as other Catalyst components, see Catalyst::Component</p> <h3>process</h3>
<p>gives an error message about direct use.</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>

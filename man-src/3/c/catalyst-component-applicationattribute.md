---
title: "Catalyst::Component::ApplicationAttribute(3)"
name: "catalyst-component-applicationattribute"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-component-applicationattribute/"
description: "Catalyst::Component::ApplicationAttribute – Moose Role for components which capture the application context."
---

<p>Catalyst::Component::ApplicationAttribute – Moose Role for components which capture the application context.</p> <h2>SYNOPSIS</h2>
<pre><code>    package My::Component;
    use Moose;
    extends 'Catalyst::Component';
    with 'Catalyst::Component::ApplicationAttribute';
    # Your code here
    1;</code></pre><h2>DESCRIPTION</h2>
<p>This role provides a BUILDARGS method which captures the application context into an attribute.</p> <h2>ATTRIBUTES</h2> <h3>_application</h3>
<p>Weak reference to the application context.</p> <h2>METHODS</h2> <h3>BUILDARGS ($self, $app)</h3>
<p>BUILDARGS method captures the application context into the &quot;_application&quot; attribute.</p> <h3>_application</h3>
<p>Reader method for the application context.</p> <h2>SEE ALSO</h2>
<p>Catalyst::Component, Catalyst::Controller.</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>

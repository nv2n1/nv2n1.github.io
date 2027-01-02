---
title: "Catalyst::ScriptRole(3)"
name: "catalyst-scriptrole"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-scriptrole/"
description: "Catalyst::ScriptRole – Common functionality for Catalyst scripts."
---

<p>Catalyst::ScriptRole – Common functionality for Catalyst scripts.</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp::Script::Foo;
    use Moose;
    use namespace::autoclean;
    with 'Catalyst::ScriptRole';
    sub _application_args { ... }</code></pre><h2>DESCRIPTION</h2>
<p>Role with the common functionality of Catalyst scripts.</p> <h2>METHODS</h2> <h3>run</h3>
<p>The method invoked to run the application.</p> <h3>print_usage_text</h3>
<p>Prints out the usage text for the script you tried to invoke.</p> <h2>ATTRIBUTES</h2> <h3>application_name</h3>
<p>The name of the application class, e.g. MyApp</p> <h2>SEE ALSO</h2>
<p>Catalyst</p>
<p>MooseX::Getopt</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>

---
title: "Dancer2::Core::MIME(3)"
name: "dancer2-core-mime"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-core-mime/"
description: "Dancer2::Core::MIME – Class to ease manipulation of MIME types"
---

<p>Dancer2::Core::MIME – Class to ease manipulation of MIME types</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>SYNOPSIS</h2>
<pre><code>    use Dancer2::Core::MIME;
    my $mime = Dancer2::Core::MIME-&gt;new();
    # get mime type for an alias
    my $type = $mime-&gt;for_name('css');
    # set a new mime type
    my $type = $mime-&gt;add_type( foo =&gt; 'text/foo' );
    # set a mime type alias
    my $alias = $mime-&gt;add_alias( f =&gt; 'foo' );
    # get mime type for a file (based on extension)
    my $file = $mime-&gt;for_file( "foo.bar" );
    # set the $thing into a content $type.
    my $type = $mime-&gt;name_or_type($thing);
    # get current defined default mime type
    my $type = $mime-&gt;default;
    # set the default mime type using config.yml
    # or using the set keyword
    set default_mime_type =&gt; 'text/plain';</code></pre><h2>DESCRIPTION</h2>
<p>Dancer2::Core::MIME is a thin wrapper around MIME::Types providing helpful methods for MIME handling.</p> <h2>ATTRIBUTES</h2> <h3>custom_types</h3>
<p>Custom user-defined MIME types that are added the with &quot;add_type&quot;.</p> <h3>default</h3>
<p>Default MIME type defined by MIME::Types, set to: <b>application/data</b>.</p> <h2>METHODS</h2> <h3>reset_default</h3>
<p>Deprecated, use &quot;reset_to_default&quot;.</p> <h3>reset_to_default</h3>
<p>This method resets &quot;mime_type&quot; to the default type.</p> <h3>add_type</h3>
<p>This method adds the new MIME type.</p> <h3>add_alias</h3>
<p>The &quot;add_alias&quot; sets a MIME type alias.</p> <h3>for_name</h3>
<p>The method &quot;for_name&quot; gets MIME type for an alias.</p> <h3>for_file</h3>
<p>This method gets MIME type for a file based on extension.</p> <h3>name_or_type</h3>
<p>This method sets the customized MIME name or default MIME type into a content type.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

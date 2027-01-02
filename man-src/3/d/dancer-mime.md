---
title: "Dancer::MIME(3)"
name: "dancer-mime"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-mime/"
description: "Dancer::MIME – Singleton object to handle MimeTypes"
---

<p>Dancer::MIME – Singleton object to handle MimeTypes</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>SYNOPSIS</h2>
<pre><code>    # retrieve object instance
    my $mime = Data::MIME-&gt;instance();
    # return a hash reference of user defined types
    my $types = $mime-&gt;custom_types;
    # return the default mime-type for unknown files
    $mime-&gt;default
    # set the default mime-type with Dancer::Config or Dancer, like
    set default_mime_type =&gt; "text/plain";
    # or directly in your config.yml file.
    # add non standard mime type
    $mime-&gt;add_type( foo =&gt; "text/foo" );
    # add an alias to an existing type
    $mime-&gt;add_alias( bar =&gt; "foo" );
    # get mime type for standard or non standard types
    $nonstandard_type = $mime-&gt;for_name('foo');
    $standard_type    = $mime-&gt;for_name('svg');
    # get mime type for a file (given the extension)
    $mime_type = $mime-&gt;for_file("foo.bar");</code></pre><h2>PUBLIC API</h2> <h3>instance</h3>
<pre>    my $mime = Dancer::MIME-&gt;instance();
</pre>
<p>return the Dancer::MIME instance object.</p> <h3>add_type</h3>
<pre>    # add nonstandard mime type
    $mime-&gt;add_type( foo =&gt; &quot;text/foo&quot; );
</pre>
<p>Add a non standard mime type or overrides an existing one.</p> <h3>add_alias</h3>
<pre>    # add alias to standard or previous alias
    $mime-&gt;add_alias( my_jpg =&gt; 'jpg' );
</pre>
<p>Adds an alias to an existing mime type.</p> <h3>for_name</h3>
<pre>    $mime-&gt;for_name( 'jpg' );
</pre>
<p>Retrieve the mime type for a standard or non standard mime type.</p> <h3>for_file</h3>
<pre>    $mime-&gt;for_file( 'file.jpg' );
</pre>
<p>Retrieve the mime type for a file, based on a file extension.</p> <h3>custom_types</h3>
<pre>    my $types = $mime-&gt;custom_types;
</pre>
<p>Retrieve the full hash table of added mime types.</p> <h3>name_or_type</h3>
<pre>    my $type = $mime-&gt;name_or_type($thing);
</pre>
<p>Resolves the $thing into a content $type whether it's the name of a MIME type like &quot;txt&quot; or already a mime type like &quot;text/plain&quot;.</p> <h2>AUTHORS</h2>
<p>This module has been written and rewritten by different people from Dancer project.</p> <h2>LICENCE</h2>
<p>This module is released under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Dancer</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

---
title: "Text::MicroTemplate::File(3)"
name: "text-microtemplate-file"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-microtemplate-file/"
description: "Text::MicroTemplate::File – a file-based template manager"
---

<p>Text::MicroTemplate::File – a file-based template manager</p> <h2>SYNOPSIS</h2>
<pre><code>    use Text::MicroTemplate::File;
    our $mtf = Text::MicroTemplate::File-&gt;new(
        include_path =&gt; [ $path1, $path2, ... ],
        use_cache    =&gt; 1,
    );
    # render
    $mtf-&gt;render_file('template.file', $arg1, $arg2, ...);</code></pre><h2>DESCRIPTION</h2>
<p>Text::MicroTemplate::File is a file-based template manager for Text::MicroTemplate.</p> <h2>PROPERTIES</h2>
<p>Text::MicroTemplate provides OO-style interface with following properties.</p> <h3>include_path</h3>
<p>include path (default: ['.'])</p>
<p>This accessor is readonly.</p> <h3>use_cache</h3>
<p>cache mode (0: no cache (default), 1: cache with update check, 2: cache but do not check updates)</p> <h3>open_layer</h3>
<p>layer passed to open (default: &quot;:utf8&quot;)</p> <h3>package_name</h3>
<p>package under where template files are compiled (default: &quot;main&quot;)</p> <h2>METHODS</h2> <h3>build_file($file)</h3>
<p>Returns a subref that renders given template file.</p> <h3>render_file($file, @args)</h3>
<p>Renders the template file with given arguments.</p> <h3>wrapper_file($file, @args)-&gt;(sub { template lines })</h3>
<p>Wraps given template with wrapper file. Internally the processed template is passed as $_[0] to the wrapper template.</p> <h2>SEE ALSO</h2>
<p>Text::MicroTemplate</p> <h2>AUTHOR</h2>
<p>Kazuho Oku &lt;kazuhooku gmail.com&gt;</p> <h2>LICENSE</h2>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl 5.10.</p>

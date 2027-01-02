---
title: "Any::Template::ProcessDir(3)"
name: "any-template-processdir"
section: "3"
letter: "a"
url: "/docs/linux/man/3-any-template-processdir/"
description: "Any::Template::ProcessDir – Process a directory of templates"
---

<p>Any::Template::ProcessDir -- Process a directory of templates</p> <h2>VERSION</h2>
<p>version 0.08</p> <h2>SYNOPSIS</h2>
<pre><code>    use Any::Template::ProcessDir;
    # Process templates and generate result files in a single directory
    #
    my $pd = Any::Template::ProcessDir-&gt;new(
        dir =&gt; '/path/to/dir',
        process_text =&gt; sub {
            my $template = Any::Template-&gt;new( Backend =&gt; '...', String =&gt; $_[0] );
            $template-&gt;process({ ... });
        }
    );
    $pd-&gt;process_dir();
    # Process templates and generate result files to a separate directory
    #
    my $pd = Any::Template::ProcessDir-&gt;new(
        source_dir =&gt; '/path/to/source/dir',
        dest_dir   =&gt; '/path/to/dest/dir',
        process_file =&gt; sub {
            my $file = $_[0];
            # do something with $file, return content
        }
    );
    $pd-&gt;process_dir();</code></pre><h2>DESCRIPTION</h2>
<p>Recursively processes a directory of templates, generating a set of result files in the same directory or in a parallel directory. Each file in the source directory may be template-processed, copied, or ignored depending on its pathname.</p> <h2>CONSTRUCTOR</h2> <h3>Specifying directory/directories</h3>
<ul> <li>If you want to generate the result files in the <b>same</b> directory as the templates, just specify <i>dir</i>.  <pre>    my $pd = Any::Template::ProcessDir-&gt;new(
        dir =&gt; '/path/to/dir',
        ...
    );
    </pre> </li> <li>If you want to generate the result files in a <b>separate</b> directory from the templates, specify <i>source_dir</i> and <i>dest_dir</i>.  <pre>    my $pd = Any::Template::ProcessDir-&gt;new(
        source_dir =&gt; '/path/to/source/dir',
        dest_dir =&gt; '/path/to/dest/dir',
        ...
    );
    </pre> </li>
</ul> <h3>Specifying how to process templates</h3>
<dl> 
<dt>process_file</dt> 
<dd>A code reference that takes the full template filename and the &quot;Any::Template::ProcessDir&quot; object as arguments, and returns the result string. This can use Any::Template or another method altogether. By default it calls &quot;process_text&quot; on the contents of the file.</dd> 
<dt>process_text</dt> 
<dd>A code reference that takes the template text and the &quot;Any::Template::ProcessDir&quot; object as arguments, and returns the result string. This can use Any::Template or another method altogether.</dd>
</dl> <h3>Optional parameters</h3>
<dl> 
<dt>dir_create_mode</dt> 
<dd>Permissions mode to use when creating destination directories. Defaults to 0775. No effect if you are using a single directory.</dd> 
<dt>file_create_mode</dt> 
<dd>Permissions mode to use when creating destination files. Defaults to 0444 (read-only), so that destination files are not accidentally edited.</dd> 
<dt>ignore_files</dt> 
<dd>Coderef which takes a full pathname and returns true if the file should be ignored. By default, all files will be considered.</dd> 
<dt>readme_filename</dt> 
<dd>Name of a README file to generate in the destination directory - defaults to &quot;README&quot;. No file will be generated if you pass undef or if you are using a single directory.</dd> 
<dt>template_file_suffix</dt> 
<dd>Suffix of template files in source directory. Defaults to &quot;.src&quot;. This will be removed from the destination file name. <p>Any file in the source directory that does not have this suffix (or &quot;ignore_file_suffix&quot;) will simply be copied to the destination.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>process_dir</dt> 
<dd>Process the directory. If using multiple directories, the destination directory will be removed completely and recreated, to eliminate any old files from previous processing.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Any::Template</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

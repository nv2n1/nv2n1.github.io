---
title: "MasonX::ProcessDir(3)"
name: "masonx-processdir"
section: "3"
letter: "m"
url: "/docs/linux/man/3-masonx-processdir/"
description: "MasonX::ProcessDir – Process a directory of Mason 2 templates"
---

<p>MasonX::ProcessDir – Process a directory of Mason 2 templates</p> <h2>VERSION</h2>
<p>version 0.02</p> <h2>SYNOPSIS</h2>
<pre><code>    use MasonX::ProcessDir;
    # Generate result files in the same directory as the templates
    #
    my $pd = MasonX::ProcessDir-&gt;new(
        dir =&gt; '/path/to/dir'
    );
    $pd-&gt;process_dir();
    # Generate result files in a separate directory
    #
    my $pd = MasonX::ProcessDir-&gt;new(
        source_dir =&gt; '/path/to/source/dir',
        dest_dir   =&gt; '/path/to/dest/dir'
    );
    $pd-&gt;process_dir();</code></pre><h2>DESCRIPTION</h2>
<p>Recursively processes a directory of Mason 2 templates, generating a set of result files in the same directory or in a parallel directory.</p>
<p>Every file with suffix &quot;.mc&quot; will be processed, and the results placed in a file of the same name without the suffix. &quot;.mi&quot;, autobase and dhandler files will be used by Mason when processing the templates but will not generate files themselves.</p>
<p>For example, if the source directory contains</p>

<pre>   Base.mc
   httpd.conf.mc
   proxy.conf.mc
   etc/crontab.mc
   blah.mi
   somefile.txt
</pre>
<p>and we run</p>

<pre>    my $pd = MasonX::ProcessDir-&gt;new(
        source_dir =&gt; '/path/to/source/dir',
        dest_dir   =&gt; '/path/to/dest/dir'
    );
    $pd-&gt;process_dir();
</pre>
<p>then afterwards the destination directory will contain files</p>

<pre>    httpd.conf
    proxy.conf
    etc/crontab
    somefile.txt
</pre>
<p>where <i>foo</i> and <i>bar</i> are the results of processing <i>foo.mc</i> and <i>bar.mc</i> through Mason. <i>Base.mc</i> and <i>blah.mi</i> may be used during Mason processing but won't generate result files themselves.</p>
<p>This class is a convenience extension of Any::Template::ProcessDir.</p> <h2>CONSTRUCTOR</h2> <h3>Specifying directory/directories</h3>
<ul> <li>If you want to generate the result files in the <b>same</b> directory as the templates, just specify <i>dir</i>.  <pre>    my $pd = MasonX::ProcessDir-&gt;new(
        dir =&gt; '/path/to/dir',
        ...
    );
    </pre> </li> <li>If you want to generate the result files in a <b>separate</b> directory from the templates, specify <i>source_dir</i> and <i>dest_dir</i>.  <pre>    my $pd = MasonX::ProcessDir-&gt;new(
        source_dir =&gt; '/path/to/source/dir',
        source_dir =&gt; '/path/to/dest/dir',
        ...
    );
    </pre> </li>
</ul> <h3>Mason options</h3>
<dl> 
<dt>mason_options</dt> 
<dd>An optional hash of options to the Mason interpreter. For example, the default Mason data directory will be &quot;.mason&quot; under the source directory, but you can override this:  <pre>    mason_options =&gt; { data_dir =&gt; '/path/to/data/dir' }
    </pre> </dd>
</dl> <h3>Options inherited from Any::Template::ProcessDir</h3>
<p>See Any::Template::ProcessDir for other options, such as</p>

<pre>    dir_create_mode
    file_create_mode
    readme_filename
</pre> <h2>SUPPORT AND DOCUMENTATION</h2>
<p>Bugs and feature requests will be tracked at RT:</p>

<pre>    http://rt.cpan.org/NoAuth/Bugs.html?Dist=MasonX-ProcessDir
    bug-masonx-processdir@rt.cpan.org
</pre>
<p>The latest source code can be browsed and fetched at:</p>

<pre>    http://github.com/jonswar/perl-masonx-processdir
    git clone git://github.com/jonswar/perl-masonx-processdir.git
</pre> <h2>SEE ALSO</h2>
<p>Mason, Any::Template::ProcessDir</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

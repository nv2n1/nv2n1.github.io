---
title: "Pod::ProjectDocs(3)"
name: "pod-projectdocs"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-projectdocs/"
description: "Pod::ProjectDocs – generates CPAN like project documents from pod."
---

<p>Pod::ProjectDocs – generates CPAN like project documents from pod.</p> <h2>SYNOPSIS</h2>
<pre><code>    #!/usr/bin/perl
    use strict;
    use warnings;
    use Pod::ProjectDocs;
    my $pd = Pod::ProjectDocs-&gt;new(
        libroot =&gt; '/your/project/lib/root',
        outroot =&gt; '/output/directory',
        title   =&gt; 'ProjectName',
    );
    $pd-&gt;gen();
    # or use pod2projdocs on your shell
    pod2projdocs -out /output/directory -lib /your/project/lib/root</code></pre><h2>DESCRIPTION</h2>
<p>This module allows you to generates CPAN like pod pages from your modules for your projects. It also creates an optional index page.</p> <h2>OPTIONS</h2>
<dl> 
<dt>&quot;outroot&quot;</dt> 
<dd>output directory for the generated documentation.</dd> 
<dt>&quot;libroot&quot;</dt> 
<dd>your library's (source code) root directory. <p>You can set single path by string, or multiple by arrayref.</p>  <pre>    my $pd = Pod::ProjectDocs-&gt;new(
        outroot =&gt; '/path/to/output/directory',
        libroot =&gt; '/path/to/lib'
    );
    </pre> <p>or</p>  <pre>    my $pd = Pod::ProjectDocs-&gt;new(
        outroot =&gt; '/path/to/output/directory',
        libroot =&gt; ['/path/to/lib1', '/path/to/lib2'],
    );
    </pre> </dd> 
<dt>&quot;title&quot;</dt> 
<dd>your project's name.</dd> 
<dt>&quot;desc&quot;</dt> 
<dd>description for your project.</dd> 
<dt>&quot;index&quot;</dt> 
<dd>whether you want to create an index for all generated pages (0 or 1).</dd> 
<dt>&quot;lang&quot;</dt> 
<dd>set this language as xml:lang (default 'en')</dd> 
<dt>&quot;forcegen&quot;</dt> 
<dd>whether you want to generate HTML document even if source files are not updated (default is 0).</dd> 
<dt>&quot;nosourcecode&quot;</dt> 
<dd>whether to suppress inclusion of the original source code in the generated output (default is 0).</dd> 
<dt>&quot;except&quot;</dt> 
<dd>the files matches this regex won't be parsed.  <pre>  Pod::ProjectDocs-&gt;new(
    except =&gt; qr/^specific_dir\//,
    ...other parameters
  );
  Pod::ProjectDocs-&gt;new(
    except =&gt; [qr/^specific_dir1\//, qr/^specific_dir2\//],
    ...other parameters
  );
    </pre> </dd>
</dl> <h2>pod2projdocs</h2>
<p>You can use the command line script pod2projdocs to generate your documentation without creating a custom perl script.</p>

<pre>    pod2projdocs -help
</pre> <h2>SEE ALSO</h2>
<p>Pod::Simple::XHTML</p> <h2>AUTHORS</h2>
<dl> 
<dt>Lyo Kato &lt;lyo.kato@gmail.com&gt;</dt> 
 
<dt>Martin Gruner &lt;https://github.com/mgruner&gt; (current maintainer)</dt> 

</dl> <h2>COPYRIGHT AND LICENSE</h2>
<dl> 
<dt>© 2005 by Lyo Kato</dt> 
 
<dt>© 2018 by Martin Gruner</dt> 

</dl>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.5 or, at your option, any later version of Perl 5 you may have available.</p>

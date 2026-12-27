---
title: "Test2::Tools::GenTemp(3)"
name: "test2-tools-gentemp"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-tools-gentemp/"
description: "Test2::Tools::GenTemp – Tool for generating a populated temp directory."
---

<p>Test2::Tools::GenTemp – Tool for generating a populated temp directory.</p> <h2>DESCRIPTION</h2>
<p>This exports a tool that helps you make a temporary directory, nested directories and text files within.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Tools::GenTemp qw/gen_temp/;
    my $dir = gen_temp(
        a_file =&gt; "Contents of a_file",
        a_dir  =&gt; {
            'a_file' =&gt; 'Contents of a_dir/afile',
            a_nested_dir =&gt; { ... },
        },
        ...
    );
    done_testing;</code></pre><h2>EXPORTS</h2>
<p>All subs are exported by default.</p>
<dl> 
<dt>gen_temp(file =&gt; 'content', subdir =&gt; [ sub_dir_file =&gt; 'content', ...], ...)</dt> 
 
<dt>gen_temp(-tempdir =&gt; \@TEMPDIR_ARGS, file =&gt; 'content', subdir =&gt; [ sub_dir_file =&gt; 'content', ...], ...)</dt> 
<dd>This will generate a new temporary directory with all the files and subdirs you specify, recursively. The initial temp directory is created using File::Temp::tempdir(), you may pass arguments to tempdir using the &quot;-tempdir =&gt; [...]&quot; argument.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Suite can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>

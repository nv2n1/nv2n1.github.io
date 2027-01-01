---
title: "File::File::Rename::Options(3)"
name: "file-file-rename-options"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-file-rename-options/"
description: "File::Rename::Options – Option processing for File::Rename"
---

<p>File::Rename::Options – Option processing for File::Rename</p> <h2>SYNOPSIS</h2>
<pre><code>    use File::Rename::Options;
    my $options = File::Rename::Options::GetOptions()
        or pod2usage;
    use File::Rename::Options qw(no_require_order);</code></pre><h2>DESCRIPTION</h2> <h3>CONFIGUATION</h3>
<p>The parameters to &quot;use File::Rename::Options&quot; are configurations settings for Getopt::Long</p>
<p>The default configuration is posix_default and no_ignore_case; other settings are added to this list.</p> <h3>FUNCTIONS</h3>
<dl> 
<dt>GetOptions()</dt> 
<dd>Call Getopt::Long::GetOptions() with options for rename script, returning a HASH of options.</dd> 
<dt>bad_encoding($options)</dt> 
<dd>Test if <i>encoding</i> does not look like an encoding</dd>
</dl> <h3>OPTIONS</h3>
<p>See rename script for options (in @ARGV).</p>
<p>See File::Rename for structure of the options HASH</p> <h2>ENVIRONMENT</h2>
<p>No environment variables are used.</p> <h2>SEE ALSO</h2>
<p><b>File::Rename</b>(3), <b><a href="/docs/linux/man/1-rename/">rename</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Robin Barker &lt;RMBarker@cpan.org&gt;</p> <h2>DIAGNOSTICS</h2>
<p>Returns &quot;undef&quot; when there is an error in the options.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2018, 2022, 2023 by Robin Barker</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8 or, at your option, any later version of Perl 5 you may have available.</p>

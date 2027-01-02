---
title: "Getopt::Yath::Option::AutoPathList(3)"
name: "getopt-yath-option-autopathlist"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt-yath-option-autopathlist/"
description: "Getopt::Yath::Option::AutoPathList – Like Getopt::Yath::Option::PathList with autofill."
---

<p>Getopt::Yath::Option::AutoPathList – Like Getopt::Yath::Option::PathList with autofill.</p> <h2>DESCRIPTION</h2>
<p>Like Getopt::Yath::Option::PathList with autofill.</p> <h2>SYNOPSIS</h2>
<pre><code>    option dev_libs =&gt; (
        type        =&gt; 'AutoPathList',
        short       =&gt; 'D',
        name        =&gt; 'dev-lib',
        autofill =&gt; sub { 'lib', 'blib/lib', 'blib/arch' },
        description =&gt; 'find the local code instead of the installed versions of the same code. You can provide an argument (-Dfoo) to provide a custom path, or you can just use -D without and arg to add lib, blib/lib and blib/arch.',
        long_examples  =&gt; ['', '=lib', '="lib/*"'],
        short_examples =&gt; ['', 'lib', '=lib', 'lib', '"lib/*"'],
    );</code></pre><h2>METHODS</h2>
<p>All methods from Getopt::Yath::Option::AutoList are inherited, with &quot;normalize_value&quot; from Getopt::Yath::Option::PathList (glob expansion).</p>
<dl> 
<dt>requires_arg: false</dt> 
 
<dt>allows_autofill: true</dt> 
 
<dt>requires_autofill: true</dt> 
<dd>&quot;--opt&quot; adds the autofill paths. &quot;--opt=GLOB&quot; expands the glob and adds matching paths.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Getopt-Yath can be found at &lt;http://github.com/Test-More/Getopt-Yath/&gt;.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt;</p>

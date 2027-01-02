---
title: "Getopt::Yath::Option::PathList(3)"
name: "getopt-yath-option-pathlist"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt-yath-option-pathlist/"
description: "Getopt::Yath::Option::PathList – Option that takes one or more paths, wild cards allowed."
---

<p>Getopt::Yath::Option::PathList – Option that takes one or more paths, wild cards allowed.</p> <h2>DESCRIPTION</h2>
<p>Option that lets you specify multiple files and/or paths including wildcards that get expanded.</p> <h2>SYNOPSIS</h2>
<pre><code>    option changed =&gt; (
        type          =&gt; 'PathList',
        split_on      =&gt; ',',
        description   =&gt; "Specify one or more files as having been changed.",
        long_examples =&gt; [' path/to/file'],
    );</code></pre><h2>METHODS</h2>
<p>All methods from Getopt::Yath::Option::List are inherited. The following are overridden or noteworthy:</p>
<dl> 
<dt>normalize_value(@input)</dt> 
<dd>Values containing wildcard characters (&quot;*&quot;) are expanded using Perl's glob() function. All other processing is delegated to the parent class.</dd>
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

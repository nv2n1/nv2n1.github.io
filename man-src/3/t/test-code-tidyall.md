---
title: "Test::Code::TidyAll(3)"
name: "test-code-tidyall"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-code-tidyall/"
description: "Test::Code::TidyAll – Check that all your files are tidy and valid according to tidyall"
---

<p>Test::Code::TidyAll – Check that all your files are tidy and valid according to tidyall</p> <h2>VERSION</h2>
<p>version 0.85</p> <h2>SYNOPSIS</h2>
<pre><code>  In a file like 't/tidyall.t':
    #!/usr/bin/perl
    use Test::Code::TidyAll;
    tidyall_ok();</code></pre><h2>DESCRIPTION</h2>
<p>Uses Code::TidyAll's &quot;check_only&quot; mode to check that all the files in your project are in a tidied and valid state, i.e. that no plugins throw errors or would change the contents of the file. Does not actually modify any files.</p>
<p>By default, we look for the config file &quot;tidyall.ini&quot; or &quot;.tidyallrc&quot; in the current directory and parent directories, which is generally the right place if you are running prove.</p>
<p>When invoking Code::TidyAll, we pass &quot;mode =&gt; 'test'&quot; by default; see modes.</p> <h2>EXPORTS</h2>
<p>This module exports one subroutine, which is exported by default:</p> <h3>tidyall_ok(...)</h3>
<p>Most options given to this subroutine will be passed along to the Code::TidyAll constructor. For example, if you don't want to use the tidyall cache and instead check all files every time:</p>

<pre>    tidyall_ok( no_cache =&gt; 1 );
</pre>
<p>or if you need to specify the config file:</p>

<pre>    tidyall_ok( conf_file =&gt; '/path/to/conf/file' );
</pre>
<p>By default, this subroutine will test every file that matches the config you specify. However, you can pass a &quot;files&quot; parameter as an array reference to override this, in which case only the files you specify will be tested. These files are still filtered based on the &quot;select&quot; and &quot;exclude&quot; rules defined in your config.</p> <h2>SEE ALSO</h2>
<p>tidyall</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/perl-code-tidyall/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Code-TidyAll can be found at &lt;https://github.com/houseabsolute/perl-code-tidyall&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 - 2025 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>

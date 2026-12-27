---
title: "Test2::Tools::Target(3)"
name: "test2-tools-target"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-tools-target/"
description: "Test2::Tools::Target – Alias the testing target package."
---

<p>Test2::Tools::Target – Alias the testing target package.</p> <h2>DESCRIPTION</h2>
<p>This lets you alias the package you are testing into a constant and a package variable.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Tools::Target 'Some::Package';
    CLASS()-&gt;xxx; # Call 'xxx' on Some::Package
    $CLASS-&gt;xxx;  # Same</code></pre><p>Or you can specify names:</p><pre><code>    use Test2::Tools::Target pkg =&gt; 'Some::Package';
    pkg()-&gt;xxx; # Call 'xxx' on Some::Package
    $pkg-&gt;xxx;  # Same</code></pre><h2>SOURCE</h2>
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

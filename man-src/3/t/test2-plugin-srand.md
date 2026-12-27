---
title: "Test2::Plugin::SRand(3)"
name: "test2-plugin-srand"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-plugin-srand/"
description: "Test2::Plugin::SRand – Control the random seed for more controlled test environments."
---

<p>Test2::Plugin::SRand – Control the random seed for more controlled test environments.</p> <h2>DESCRIPTION</h2>
<p>This module gives you control over the random seed used for your unit tests. In some testing environments the random seed can play a major role in results.</p>
<p>The default configuration for this module will seed srand with the local date. Using the date as the seed means that on any given day the random seed will always be the same, this means behavior will not change from run to run on a given day. However the seed is different on different days allowing you to be sure the code still works with actual randomness.</p>
<p>The seed is printed for you on failure, or when the harness is verbose. You can use the &quot;T2_RAND_SEED&quot; environment variable to specify the seed. You can also provide a specific seed as a load-time argument to the plugin.</p> <h2>SYNOPSIS</h2>
<p>Loading the plugin is easy, and the defaults are sane:</p><pre><code>    use Test2::Plugin::SRand;</code></pre><p>Custom seed:</p><pre><code>    use Test2::Plugin::SRand seed =&gt; 42;</code></pre><h2>NOTE ON LOAD ORDER</h2>
<p>If you use this plugin you probably want to use it as the first, or near-first plugin. &quot;srand&quot; is not called until the plugin is loaded, so other plugins loaded first may already be making use of random numbers before your seed takes effect.</p> <h2>CAVEATS</h2>
<p>When srand is on (default) it can cause problems with things like File::Temp which will end up attempting the same &quot;random&quot; filenames for every test process started on a given day (or sharing the same seed).</p> <h2>SOURCE</h2>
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

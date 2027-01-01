---
title: "Regexp::Pattern::Example(3)"
name: "regexp-pattern-example"
section: "3"
letter: "r"
url: "/docs/linux/man/3-regexp-pattern-example/"
description: "Regexp::Pattern::Example – An example Regexp::Pattern::* module"
---

<p>Regexp::Pattern::Example – An example Regexp::Pattern::* module</p> <h2>VERSION</h2>
<p>This document describes version 0.2.14 of Regexp::Pattern::Example (from Perl distribution Regexp-Pattern), released on 2020-04-01.</p> <h2>SYNOPSIS</h2>
<pre><code> use Regexp::Pattern; # exports re()
 my $re = re("Example::re1");</code></pre><h2>DESCRIPTION</h2>
<p>Regexp::Pattern is a convention for organizing reusable regex patterns.</p> <h2>PATTERNS</h2>
<ul> <li>re1</li> <li>re2 <p>This is regexp for blah.</p> <p>A longer description in <i>Markdown</i> format.</p> <p>Examples:</p>  <pre> &quot;123-456&quot; =~ re(&quot;Example::re2&quot;);  # matches
    </pre> <p>Another example that matches.</p>  <pre> &quot;123-456-78901&quot; =~ re(&quot;Example::re2&quot;);  # matches
    </pre> <p>An example that does not match.</p>  <pre> 123456 =~ re(&quot;Example::re2&quot;);  # doesn't match
    </pre> <p>An example that does not get tested.</p>  <pre> 123456 =~ re(&quot;Example::re2&quot;);  # doesn't match
    </pre> </li> <li>re3 <p>This is a regexp for blah blah.</p> <p>...</p> <p>This is a dynamic pattern which will be generated on-demand.</p> <p>The following arguments are available to customize the generated pattern:</p> </li>
</ul> <dl> 
<dt>•</dt> 
<dd>variant <p>Choose variant.</p> </dd>
</dl> <p>Examples:</p>
<p>An example that matches.</p>

<pre> &quot;123-456&quot; =~ re(&quot;Example::re3&quot;, {variant=&gt;&quot;A&quot;});  # matches
</pre>
<p>An example that doesn't match.</p>

<pre> &quot;123-456&quot; =~ re(&quot;Example::re3&quot;, {variant=&gt;&quot;B&quot;});  # doesn't match
</pre> <ul> <li>re4 <p>This is a regexp that does capturing.</p> <p>Examples:</p>  <pre> &quot;123-456&quot; =~ re(&quot;Example::re4&quot;); # matches, $1=123, $2=456
 &quot;foo-bar&quot; =~ re(&quot;Example::re4&quot;);  # doesn't match
    </pre> </li> <li>re5 <p>This is another regexp that is anchored and does (named) capturing.</p> <p>Examples:</p>  <pre> &quot;123-456&quot; =~ re(&quot;Example::re5&quot;); # matches, $+{&quot;cap1&quot;}=123, $+{&quot;cap2&quot;}=456
 &quot;something 123-456&quot; =~ re(&quot;Example::re5&quot;);  # doesn't match
    </pre> </li>
</ul> <h2>HOMEPAGE</h2>
<p>Please visit the project's homepage at &lt;https://metacpan.org/release/Regexp-Pattern&gt;.</p> <h2>SOURCE</h2>
<p>Source repository is at &lt;https://github.com/perlancar/perl-Regexp-Pattern&gt;.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Regexp-Pattern&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>perlancar &lt;perlancar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020, 2019, 2018, 2016 by perlancar@cpan.org.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

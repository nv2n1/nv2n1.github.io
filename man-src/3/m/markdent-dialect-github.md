---
title: "Markdent::Dialect::GitHub(3)"
name: "markdent-dialect-github"
section: "3"
letter: "m"
url: "/docs/linux/man/3-markdent-dialect-github/"
description: "Markdent::Dialect::GitHub – Markdown extensions implemented on GitHub"
---

<p>Markdent::Dialect::GitHub – Markdown extensions implemented on GitHub</p> <h2>SYNOPSIS</h2>
<pre><code>  use Markdent::Parser;
  my $parser = Markdent::Parser-&gt;new( dialect =&gt; 'GitHub', handler =&gt; ... );</code></pre><h2>DESCRIPTION</h2>
<p>The GitHub roles add parsing for some of the Markdown extensions used on GitHub. See &lt;http://github.github.com/github-flavored-markdown/&gt; for details.</p> <h3>DEVIATIONS</h3>
<p>The dialect differs from the GitHub implementation in a few ways.</p>
<ul> <li>It doesn't yet implement the newline handling that GitHub specifies.</li> <li>It does not implement the GitHub specific auto-linking for SHAs, users, or projects. This is intentional.</li>
</ul> <h3>IMPLEMENTATION DETAILS</h3>
<p>When the start of a fenced code block includes a language indicator (&quot;```perl&quot;), the HTML output will include that language as part of a class name on the &quot;&lt;code&gt;&quot; tag:</p>

<pre>  &lt;pre&gt;&lt;code class=&quot;language-perl&quot;&gt;...&lt;/code&gt;&lt;/pre&gt;
</pre> <h2>BUGS</h2>
<p>See Markdent for bug reporting details.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2012 Dave Rolsky, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

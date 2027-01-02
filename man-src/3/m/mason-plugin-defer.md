---
title: "Mason::Plugin::Defer(3)"
name: "mason-plugin-defer"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mason-plugin-defer/"
description: "Mason::Plugin::Defer – Defer computing parts of output until the end of the request"
---

<p>Mason::Plugin::Defer – Defer computing parts of output until the end of the request</p> <h2>SYNOPSIS</h2>
<pre><code>    &lt;head&gt;
    &lt;title&gt;&lt;% $m-&gt;defer(sub { $m-&gt;page-&gt;title }) %&gt;&lt;/title&gt;
    % $.Defer {{
    %   my $content = join(", ", @{ $m-&gt;page-&gt;meta_content });
    &lt;meta name="description" content="&lt;% $content %&gt;"&gt;
    % }}
    &lt;body&gt;
    ...</code></pre><h2>DESCRIPTION</h2>
<p>The <i>defer</i> feature allows sections of output to be deferred til the end of the request. You can set up multiple deferred code blocks which will execute and insert themselves into the output stream at request end.</p> <h2>REQUEST METHOD</h2>
<dl> 
<dt>defer (code)</dt> 
<dd>Returns a marker string that is unique and will not appear in normal output. At the end of the request, each marker string is replaced with the output of its associated code. e.g.  <pre>    &lt;title&gt;&lt;% $m-&gt;defer(sub { $m-&gt;page-&gt;title }) %&gt;&lt;/title&gt;
    </pre> </dd>
</dl> <h2>FILTER</h2>
<dl> 
<dt>Defer</dt> 
<dd>Applies &quot;$m-&gt;defer&quot; to the content block. e.g.  <pre>    % $.Defer {{
    %   my $content = join(&quot;, &quot;, @{ $m-&gt;page-&gt;meta_content });
    &lt;meta name=&quot;description&quot; content=&quot;&lt;% $content %&gt;&quot;&gt;
    % }}
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Mason</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

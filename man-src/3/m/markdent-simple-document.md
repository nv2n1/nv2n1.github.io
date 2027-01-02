---
title: "Markdent::Simple::Document(3)"
name: "markdent-simple-document"
section: "3"
letter: "m"
url: "/docs/linux/man/3-markdent-simple-document/"
description: "Markdent::Simple::Document – Convert Markdown to an HTML Document"
---

<p>Markdent::Simple::Document – Convert Markdown to an HTML Document</p> <h2>VERSION</h2>
<p>version 0.40</p> <h2>SYNOPSIS</h2>
<pre><code>    use Markdent::Simple::Document;
    my $mds  = Markdent::Simple::Document-&gt;new;
    my $html = $mds-&gt;markdown_to_html(
        title    =&gt; 'My Document',
        markdown =&gt; $markdown,
    );</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a very simple interface for converting Markdown to a complete HTML document.</p> <h2>METHODS</h2>
<p>This class provides the following methods:</p> <h3>Markdent::Simple::Document-&gt;new</h3>
<p>Creates a new Markdent::Simple::Document object.</p> <h3>$mds-&gt;markdown_to_html( title =&gt; $title, markdown =&gt; $markdown )</h3>
<p>This method turns Markdown into HTML. It accepts the following parameters:</p>
<ul> <li>title =&gt; $title <p>The title of the document. This is required.</p> </li> <li>charset =&gt; $charset <p>If provided, a &quot;&lt;meta charset=&quot;...&quot;&gt;&quot; tag will be added to the document's &quot;&lt;head&gt;&quot;.</p> </li> <li>language =&gt; $language <p>If provided, a &quot;lang&quot; attribute will be added to the document's &quot;&lt;html&gt;&quot; tag.</p> </li> <li>dialects =&gt; [...] <p>This can either be a single string or an array ref of strings containing the class names of dialects. This parameter is optional.</p> </li>
</ul> <h2>ROLES</h2>
<p>This class does the Markdent::Role::Simple role.</p> <h2>BUGS</h2>
<p>See Markdent for bug reporting details.</p>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Markdent/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for Markdent can be found at &lt;https://github.com/houseabsolute/Markdent&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Dave Rolsky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>

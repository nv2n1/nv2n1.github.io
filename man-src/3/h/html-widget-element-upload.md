---
title: "HTML::Widget::Element::Upload(3)"
name: "html-widget-element-upload"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-widget-element-upload/"
description: "HTML::Widget::Element::Upload – Upload Element"
---

<p>HTML::Widget::Element::Upload – Upload Element</p> <h2>SYNOPSIS</h2>
<pre><code>    my $e = $widget-&gt;element( 'Upload', 'foo' );
    $e-&gt;comment('(Required)');
    $e-&gt;label('Foo');
    $e-&gt;accept('text/html');
    $e-&gt;maxlength(1000);
    $e-&gt;size(23);</code></pre><h2>DESCRIPTION</h2>
<p>Upload Element.</p>
<p>Adding an Upload element automatically calls &quot;$widget-&quot;enctype('multipart/form-data')&gt; for you.</p> <h2>METHODS</h2> <h3>accept</h3>
<p>Arguments: $type</p>
<p>A comma-separated list of media types, as per &quot;RFC2045&quot;.</p> <h3>prepare</h3> <h3>containerize</h3> <h2>SEE ALSO</h2>
<p>HTML::Widget::Element</p> <h2>AUTHOR</h2>
<p>Sebastian Riedel, &quot;sri@oook.de&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>

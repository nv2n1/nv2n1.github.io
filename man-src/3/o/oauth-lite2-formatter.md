---
title: "OAuth::Lite2::Formatter(3)"
name: "oauth-lite2-formatter"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oauth-lite2-formatter/"
description: "OAuth::Lite2::Formatter – OAuth 2.0 formatter base class"
---

<p>OAuth::Lite2::Formatter – OAuth 2.0 formatter base class</p> <h2>SYNOPSIS</h2>
<pre><code>    package OAuth::Lite2::Formatter::Foo;
    use parent 'OAuth::Lite2::Formatter';
    ...
    my $formatter = OAuth::Lite2::Formatter::Foo-&gt;new;
    my $obj = $formatter-&gt;parse( $string );
    $string = $formatter-&gt;format( $obj );</code></pre><h2>DESCRIPTION</h2>
<p>OAuth 2.0 formatter base class</p> <h2>METHODS</h2> <h3>name</h3>
<p>Accessor for name of this format.</p> <h3>type</h3>
<p>Accessor for content-type of this format.</p> <h3>format( $object )</h3>
<pre>    my $formatted_string = $formatter-&gt;format( $obj );
</pre> <h3>parse( $formatted_string )</h3>
<pre>    my $obj = $formatter-&gt;parse( $formatted_string );
</pre> <h2>SEE ALSO</h2>
<p>OAuth::Lite2::Formatters OAuth::Lite2::Formatter::JSON OAuth::Lite2::Formatter::XML OAuth::Lite2::Formatter::FormURLEncoded</p> <h2>AUTHOR</h2>
<p>Lyo Kato, &lt;lyo.kato@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010 by Lyo Kato</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>

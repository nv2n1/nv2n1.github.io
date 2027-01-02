---
title: "OAuth::Lite2::Formatters(3)"
name: "oauth-lite2-formatters"
section: "3"
letter: "o"
url: "/docs/linux/man/3-oauth-lite2-formatters/"
description: "OAuth::Lite2::Formatters – OAuth 2.0 formatters store"
---

<p>OAuth::Lite2::Formatters – OAuth 2.0 formatters store</p> <h2>SYNOPSIS</h2>
<pre><code>    my $formatter = OAuth::Lite2::Formatter-&gt;get_formatter_by_name("json");
    my $formatter = OAuth::Lite2::Formatter-&gt;get_formatter_by_type("application/json");
    my $obj = $formatter-&gt;parse( $string );
    $string = $formatter-&gt;format( $obj );</code></pre><h2>DESCRIPTION</h2>
<p>OAuth 2.0 formatters store. from draft-v8, specification requires only JSON format. This library leaves the other formatters for interop.</p> <h2>METHODS</h2> <h3>get_formatter_by_name( $name )</h3>
<p>return formatter by name</p> <h3>get_formatter_by_type( $content_type )</h3>
<p>return formatter by content type</p> <h2>SEE ALSO</h2>
<p>OAuth::Lite2::Formatter OAuth::Lite2::Formatter::JSON OAuth::Lite2::Formatter::XML OAuth::Lite2::Formatter::FormURLEncoded</p> <h2>AUTHOR</h2>
<p>Lyo Kato, &lt;lyo.kato@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010 by Lyo Kato</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>

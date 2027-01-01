---
title: "WWW::Form::UrlEncoded::PP(3)"
name: "www-form-urlencoded-pp"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-form-urlencoded-pp/"
description: "WWW::Form::UrlEncoded::PP – pure-perl parser and builder for application/x-www-form-urlencoded"
---

<p>WWW::Form::UrlEncoded::PP – pure-perl parser and builder for application/x-www-form-urlencoded</p> <h2>SYNOPSIS</h2>
<pre><code>    use WWW::Form::UrlEncoded::PP qw/parse_urlencoded build_urlencoded/;
    
    my $query_string = "foo=bar&amp;baz=param";
    my @params = parse_urlencoded($query_string);
    # ('foo','bar','baz','param')
    
    my $query_string = build_urlencoded('foo','bar','baz','param');
    # "foo=bar&amp;baz=param";</code></pre><h2>DESCRIPTION</h2>
<p>WWW::Form::UrlEncoded::PP provides pure-perl application/x-www-form-urlencoded parser and builder. see WWW::Form::UrlEncoded's document.</p> <h2>LICENSE</h2>
<p>Copyright (C) Masahiro Nagano.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Masahiro Nagano &lt;kazeburo@gmail.com&gt;</p>

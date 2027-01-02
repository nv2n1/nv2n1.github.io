---
title: "TOML::Parser(3)"
name: "toml-parser"
section: "3"
letter: "t"
url: "/docs/linux/man/3-toml-parser/"
description: "TOML::Parser – simple toml parser"
---

<p>TOML::Parser – simple toml parser</p> <h2>SYNOPSIS</h2>
<pre><code>    use TOML::Parser;
    my $parser = TOML::Parser-&gt;new;
    my $data   = $parser-&gt;parse($toml);</code></pre><h2>DESCRIPTION</h2>
<p>TOML::Parser is a simple toml parser.</p>
<p>This data structure complies with the tests provided at &lt;https://github.com/toml-lang/toml/tree/v0.4.0/tests&gt;.</p>
<p>The v0.4.0 specification is supported.</p> <h2>METHODS</h2>
<dl> 
<dt>my $parser = TOML::Parser-&gt;new(\%args)</dt> 
<dd>Creates a new TOML::Parser instance.  <pre>    use TOML::Parser;
    # create new parser
    my $parser = TOML::Parser-&gt;new();
    </pre> <p>Arguments can be:</p> </dd>
</dl> <ul> <li>&quot;inflate_datetime&quot; <p>If use it, You can replace inflate &quot;datetime&quot; process. The subroutine of default is &quot;identity&quot;. &quot;e.g.) sub { $_[0] }&quot;</p>  <pre>    use TOML::Parser;
    use DateTime;
    use DateTime::Format::ISO8601;
    # create new parser
    my $parser = TOML::Parser-&gt;new(
        inflate_datetime =&gt; sub {
            my $dt = shift;
            return DateTime::Format::ISO8601-&gt;parse_datetime($dt);
        },
    );
    </pre> </li> <li>&quot;inflate_boolean&quot; <p>If use it, You can replace inflate boolean process. The return value of default subroutine is &quot;Types::Serialiser::true&quot; or &quot;Types::Serialiser::false&quot;.</p>  <pre>    use TOML::Parser;
    # create new parser
    my $parser = TOML::Parser-&gt;new(
        inflate_boolean =&gt; sub {
            my $boolean = shift;
            return $boolean eq 'true' ? 1 : 0;
        },
    );
    </pre> </li> <li>&quot;strict_mode&quot; <p>TOML::Parser is using a more flexible rule for compatibility with old TOML of default. If make this option true value, You can parse a toml with strict rule.</p>  <pre>    use TOML::Parser;
    # create new parser
    my $parser = TOML::Parser-&gt;new(
        strict_mode =&gt; 1
    );
    </pre> </li>
</ul> 
<dl> 
<dt>my $data = $parser-&gt;parse_file($path)</dt> 
 
<dt>my $data = $parser-&gt;parse_fh($fh)</dt> 
 
<dt>my $data = $parser-&gt;parse($src)</dt> 
<dd>Transforms a string containing toml to a perl data structure or vice versa.</dd>
</dl> <h2>SEE ALSO</h2>
<p>TOML</p> <h2>LICENSE</h2>
<p>Copyright (C) karupanerura.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>karupanerura &lt;karupa@cpan.org&gt;</p> <h2>CONTRIBUTOR</h2>
<p>Olivier Mengue &lt;dolmen@cpan.org&gt; yowcow &lt;yowcow@cpan.org&gt; Syohei YOSHIDA &lt;syohex@gmail.com&gt;</p>

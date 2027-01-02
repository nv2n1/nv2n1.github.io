---
title: "TOML(3)"
name: "toml"
section: "3"
letter: "t"
url: "/docs/linux/man/3-toml/"
description: "TOML – Parser for Tom's Obvious, Minimal Language."
---

<p>TOML – Parser for Tom's Obvious, Minimal Language.</p> <h2>SYNOPSIS</h2>
<pre><code>    use TOML qw(from_toml to_toml);
    # Parsing toml
    my $toml = slurp("~/.foo.toml");
    my $data = from_toml($toml);
    # With error checking
    my ($data, $err) = from_toml($toml);
    unless ($data) {
        die "Error parsing toml: $err";
    }
    # Creating toml
    my $toml = to_toml($data);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;TOML&quot; implements a parser for Tom's Obvious, Minimal Language, as defined at &lt;https://github.com/mojombo/toml&gt;. &quot;TOML&quot; exports two subroutines, &quot;from_toml&quot; and &quot;to_toml&quot;,</p> <h2>FAQ</h2>
<dl> 
<dt>How change how to de-serialize?</dt> 
<dd>You can change $TOML::PARSER for change how to de-serialize. <p>example:</p>  <pre>    use TOML;
    use TOML::Parser;
    local $TOML::PARSER = TOML::Parser-&gt;new(
        inflate_boolean =&gt; sub { $_[0] eq 'true' ? \1 : \0 },
    );
    my $data = TOML::from_toml('foo = true');
    </pre> </dd>
</dl> <h2>FUNCTIONS</h2>
<dl> 
<dt>from_toml</dt> 
<dd>&quot;from_toml&quot; transforms a string containing toml to a perl data structure or vice versa. This data structure complies with the tests provided at &lt;https://github.com/mojombo/toml/tree/master/tests&gt;. <p>If called in list context, &quot;from_toml&quot; produces a (&quot;hash&quot;, &quot;error_string&quot;) tuple, where &quot;error_string&quot; is &quot;undef&quot; on non-errors. If there is an error, then &quot;hash&quot; will be undefined and &quot;error_string&quot; will contains (scant) details about said error.</p> </dd> 
<dt>to_toml</dt> 
<dd>&quot;to_toml&quot; transforms a perl data structure into toml-formatted string.</dd>
</dl> <h2>SEE ALSO</h2>
<p>TOML::Parser</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; version 2.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02111-1301 USA</p> <h2>AUTHOR</h2>
<p>Darren Chamberlain &lt;darren@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<dl> 
<dt>Tokuhiro Matsuno &lt;tokuhirom@cpan.org&gt;</dt> 
 
<dt>Matthias Bethke &lt;matthias@towiski.de&gt;</dt> 
 
<dt>Sergey Romanov &lt;complefor@rambler.ru&gt;</dt> 
 
<dt>karupanerura &lt;karupa@cpan.org&gt;</dt> 

</dl>

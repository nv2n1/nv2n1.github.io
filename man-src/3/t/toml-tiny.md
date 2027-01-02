---
title: "TOML::Tiny(3)"
name: "toml-tiny"
section: "3"
letter: "t"
url: "/docs/linux/man/3-toml-tiny/"
description: "TOML::Tiny – a minimal, pure perl TOML parser and serializer"
---

<p>TOML::Tiny – a minimal, pure perl TOML parser and serializer</p> <h2>VERSION</h2>
<p>version 0.22</p> <h2>SYNOPSIS</h2>
<pre><code>  use TOML::Tiny qw(from_toml to_toml);
  binmode STDIN,  ':encoding(UTF-8)';
  binmode STDOUT, ':encoding(UTF-8)';
  # Decoding TOML
  my $toml = do{ local $/; &lt;STDIN&gt; };
  my ($parsed, $error) = from_toml $toml;
  # Encoding TOML
  say to_toml({
    stuff =&gt; {
      about =&gt; ['other', 'stuff'],
    },
  });
  # Object API
  my $parser = TOML::Tiny-&gt;new;
  my $data = $parser-&gt;decode($toml);
  say $parser-&gt;encode($data);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;TOML::Tiny&quot; implements a pure-perl parser and generator for the TOML &lt;https://github.com/toml-lang/toml&gt; data format. It conforms to TOML v1.0 (with a few caveats; see &quot;strict&quot;).</p>
<p>&quot;TOML::Tiny&quot; strives to maintain an interface compatible to the TOML and TOML::Parser modules, and could even be used to override $TOML::Parser:</p>

<pre>  use TOML;
  use TOML::Tiny;
  local $TOML::Parser = TOML::Tiny-&gt;new(...);
  say to_toml(...);
</pre> <h2>EXPORTS</h2>
<p>&quot;TOML::Tiny&quot; exports the following to functions for compatibility with the TOML module. See &quot;FUNCTIONS&quot; in TOML.</p> <h3>from_toml</h3>
<p>Parses a string of &quot;TOML&quot;-formatted source and returns the resulting data structure. Any arguments after the first are passed to TOML::Tiny::Parser's constructor.</p>
<p>If there is a syntax error in the &quot;TOML&quot; source, &quot;from_toml&quot; will die with an explanation which includes the line number of the error.</p>

<pre>  my $result = eval{ from_toml($toml_string) };
</pre>
<p>Alternately, this routine may be called in list context, in which case syntax errors will result in returning two values, &quot;undef&quot; and an error message.</p>

<pre>  my ($result, $error) = from_toml($toml_string);
</pre>
<p>Additional arguments may be passed after the toml source string; see &quot;new&quot;.</p>
<p><i>GOTCHAS</i></p>
<dl> 
<dt>Big integers and floats</dt> 
<dd>&quot;TOML&quot; supports integers and floats larger than what many perls support. When &quot;TOML::Tiny&quot; encounters a value it may not be able to represent as a number, it will instead return a Math::BigInt or Math::BigFloat. This behavior can be overridden by providing inflation routines:  <pre>  my $toml = TOML::Tiny-&gt;new(
    inflate_float =&gt; sub{
      return do_something_else_with_floats( $_[0] );
    };
  );
    </pre> </dd>
</dl> <h3>to_toml</h3>
<p>Encodes a hash ref as a &quot;TOML&quot;-formatted string.</p>

<pre>  my $toml = to_toml({foo =&gt; {'bar' =&gt; 'bat'}});
  # [foo]
  # bar=&quot;bat&quot;
</pre>
<p><i>mapping perl to TOML types</i></p>
<p>table</p>
<dl> 
<dt>&quot;HASH&quot; ref</dt> 

</dl>
<p>array</p>
<dl> 
<dt>&quot;ARRAY&quot; ref</dt> 

</dl>
<p>boolean</p>
<dl> 
<dt>&quot;\0&quot; or &quot;\1&quot;</dt> 
 
<dt>JSON::PP::Boolean</dt> 
 
<dt>Types::Serializer::Boolean</dt> 

</dl>
<p>numeric types</p>
<p>These are tricky in perl. When encountering a &quot;Math::Big[Int|Float]&quot;, that representation is used.</p>
<p>If the value is a defined (non-ref) scalar with the &quot;SVf_IOK&quot; or &quot;SVf_NOK&quot; flags set, the value will be emitted unchanged. This is in line with most other packages, so the normal hinting hacks for typed output apply:</p>

<pre>  number =&gt; 0 + $number,
  string =&gt; &quot;&quot; . $string,
</pre>
<dl> 
<dt>Math::BigInt</dt> 
 
<dt>Math::BigFloat</dt> 
 
<dt>numerical scalars</dt> 

</dl>
<p>datetime</p>
<dl> 
<dt>RFC3339-formatted string</dt> 
<dd>e.g., &quot;1985-04-12T23:20:50.52Z&quot;</dd> 
<dt>DateTime</dt> 
<dd>DateTimes are formatted as &quot;RFC3339&quot;, as expected by &quot;TOML&quot;. However, &quot;TOML&quot; supports the concept of a &quot;local&quot; time zone, which strays from &quot;RFC3339&quot; by allowing a datetime without a time zone offset. This is represented in perl by a &quot;DateTime&quot; with a <b>floating time zone</b>.</dd>
</dl>
<p>string</p>
<p>All other non-ref scalars are treated as strings.</p> <h2>OBJECT API</h2> <h3>new</h3>
<dl> 
<dt>inflate_datetime</dt> 
<dd>By default, &quot;TOML::Tiny&quot; treats TOML datetimes as strings in the generated data structure. The &quot;inflate_datetime&quot; parameter allows the caller to provide a routine to intercept those as they are generated:  <pre>  use DateTime::Format::RFC3339;
  my $parser = TOML::Tiny-&gt;new(
    inflate_datetime =&gt; sub{
      my ($dt_string) = @_;
      # DateTime::Format::RFC3339 will set the resulting DateTime's formatter
      # to itself. Fallback is the DateTime default, ISO8601, with a possibly
      # floating time zone.
      return eval{ DateTime::Format::RFC3339-&gt;parse_datetime($dt_string) }
          || DateTime::Format::ISO8601-&gt;parse_datetime($dt_string);
    },
  );
    </pre> </dd> 
<dt>inflate_boolean</dt> 
<dd>By default, boolean values in a &quot;TOML&quot; document result in a 1 or 0. If Types::Serialiser is installed, they will instead be &quot;Types::Serialiser::true&quot; or &quot;Types::Serialiser::false&quot;. <p>If you wish to override this, you can provide your own routine to generate values:</p>  <pre>  my $parser = TOML::Tiny-&gt;new(
    inflate_boolean =&gt; sub{
      my $bool = shift;
      if ($bool eq 'true') {
        return 'The Truth';
      } else {
        return 'A Lie';
      }
    },
  );
    </pre> </dd> 
<dt>inflate_integer</dt> 
<dd>TOML integers are 64 bit and may not match the size of the compiled perl's internal integer type. By default, &quot;TOML::Tiny&quot; coerces numbers that fit within a perl number by adding 0. For bignums, a Math::BigInt is returned. This may be overridden by providing an inflation routine:  <pre>  my $parser = TOML::Tiny-&gt;new(
    inflate_integer =&gt; sub{
      my $parsed = shift;
      return sprintf 'the number &quot;%d&quot;', $parsed;
    };
  );
    </pre> </dd> 
<dt>inflate_float</dt> 
<dd>TOML floats are 64 bit and may not match the size of the compiled perl's internal float type. As with integers, floats are coerced to numbers and large floats are upgraded to Math::BigFloats. The special strings &quot;NaN&quot; and &quot;inf&quot; may also be returned. You can override this by specifying an inflation routine.  <pre>  my $parser = TOML::Tiny-&gt;new(
    inflate_float =&gt; sub{
      my $parsed = shift;
      return sprintf '&quot;%0.8f&quot; is a float', $parsed;
    };
  );
    </pre> </dd> 
<dt>strict</dt> 
<dd>&quot;strict&quot; imposes some miscellaneous strictures on &quot;TOML&quot; input, such as disallowing trailing commas in inline tables and failing on invalid UTF8 input. <p><b>Note:</b> &quot;strict&quot; was previously called &quot;strict_arrays&quot;. Both are accepted for backward compatibility, although enforcement of homogenous arrays is no longer supported as it has been dropped from the spec.</p> </dd>
</dl> <h3>decode</h3>
<p>Decodes &quot;TOML&quot; and returns a hash ref. Dies on parse error.</p> <h3>encode</h3>
<p>Encodes a perl hash ref as a &quot;TOML&quot;-formatted string.</p> <h3>parse</h3>
<p>Alias for &quot;decode&quot; to provide compatibility with &quot;TOML::Parser&quot; when overriding the parser by setting $TOML::Parser.</p> <h2>DIFFERENCES FROM TOML AND TOML::Parser</h2>
<p>&quot;TOML::Tiny&quot; differs in a few significant ways from the TOML module, particularly in adding support for newer &quot;TOML&quot; features and strictness.</p>
<p>TOML defaults to lax parsing and provides &quot;strict_mode&quot; to (slightly) tighten things up. &quot;TOML::Tiny&quot; defaults to (somewhat) stricter parsing, enabling some extra strictures with &quot;strict&quot;.</p>
<p>&quot;TOML::Tiny&quot; supports a number of options which do not exist in TOML: &quot;inflate_integer&quot;, &quot;inflate_float&quot;, and &quot;strict&quot;.</p>
<p>&quot;TOML::Tiny&quot; ignores invalid surrogate pairs within basic and multiline strings (TOML may attempt to decode an invalid pair). Additionally, only those character escapes officially supported by TOML are interpreted as such by &quot;TOML::Tiny&quot;.</p>
<p>&quot;TOML::Tiny&quot; supports stripping initial whitespace and handles lines terminating with a backslash correctly in multilne strings:</p>

<pre>  # TOML input
  x=&quot;&quot;&quot;
  foo&quot;&quot;&quot;
  y=&quot;&quot;&quot;\
     how now \
       brown \
  bureaucrat.\
  &quot;&quot;&quot;
  # Perl output
  {x =&gt; 'foo', y =&gt; 'how now brown bureaucrat.'}
</pre>
<p>&quot;TOML::Tiny&quot; includes support for integers specified in binary, octal or hex as well as the special float values &quot;inf&quot; and &quot;nan&quot;.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>TOML::Tiny::Grammar</dt> 
<dd>Regexp scraps used by &quot;TOML::Tiny&quot; to parse TOML source.</dd>
</dl> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to ZipRecruiter &lt;https://www.ziprecruiter.com&gt; for encouraging their employees to contribute back to the open source ecosystem. Without their dedication to quality software development this distribution would not exist.</p>
<p>A big thank you to those who have contributed code or bug reports:</p>
<dl> 
<dt>ijackson &lt;https://github.com/ijackson&gt;</dt> 
 
<dt>noctux &lt;https://github.com/noctux&gt;</dt> 
 
<dt>oschwald &lt;https://github.com/oschwald&gt;</dt> 
 
<dt>jjatria &lt;https://metacpan.org/author/JJATRIA&gt;</dt> 

</dl> <h2>AUTHOR</h2>
<p>Jeff Ober &lt;sysread@fastmail.fm&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Jeff Ober.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

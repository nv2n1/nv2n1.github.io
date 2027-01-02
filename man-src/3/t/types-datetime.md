---
title: "Types::DateTime(3)"
name: "types-datetime"
section: "3"
letter: "t"
url: "/docs/linux/man/3-types-datetime/"
description: "Types::DateTime – type constraints and coercions for datetime objects"
---

<p>Types::DateTime – type constraints and coercions for datetime objects</p> <h2>SYNOPSIS</h2>
<pre><code>   package FroobleGala;
   
   use Moose;
   use Types::DateTime -all;
   
   has start_date =&gt; (
      is      =&gt; 'ro',
      isa     =&gt; DateTimeUTC-&gt;plus_coercions( Format['ISO8601'] ),
      coerce  =&gt; 1,
   );</code></pre><h2>DESCRIPTION</h2>
<p>Types::DateTime is a type constraint library suitable for use with Moo/Moose attributes, Kavorka sub signatures, and so forth.</p> <h3>Types</h3>
<p>This module provides some type constraints broadly compatible with those provided by MooseX::Types::DateTime, plus a couple of extra type constraints.</p>
<dl> 
<dt>&quot;DateTime&quot;</dt> 
<dd>A class type for DateTime. Coercions from:</dd>
</dl> <dl> 
<dt>from &quot;Num&quot;</dt> 
<dd>Uses &quot;from_epoch&quot; in DateTime. Floating values will be used for sub-second precision, see DateTime for details.</dd> 
<dt>from &quot;HashRef&quot;</dt> 
<dd>Calls &quot;new&quot; in DateTime or &quot;from_epoch&quot; in DateTime as appropriate, passing the hash as arguments.</dd> 
<dt>from &quot;Now&quot;</dt> 
<dd>Uses &quot;now&quot; in DateTime.</dd> 
<dt>from &quot;InstanceOf['DateTime::Tiny']&quot;</dt> 
<dd>Inflated using &quot;DateTime&quot; in DateTime::Tiny.</dd>
</dl> 
<dl> 
<dt>&quot;Duration&quot;</dt> 
<dd>A class type for DateTime::Duration. Coercions from:</dd>
</dl> <dl> 
<dt>from &quot;Num&quot;</dt> 
<dd>Uses &quot;new&quot; in DateTime::Duration and passes the number as the &quot;seconds&quot; argument.</dd> 
<dt>from &quot;HashRef&quot;</dt> 
<dd>Calls &quot;new&quot; in DateTime::Duration with the hash entries as arguments.</dd>
</dl> 
<dl> 
<dt>&quot;Locale&quot;</dt> 
<dd>A class type for DateTime::Locale. Coercions from:</dd>
</dl> <dl> 
<dt>from &quot;Str&quot;</dt> 
<dd>The string is treated as a language tag (e.g. &quot;en&quot; or &quot;he_IL&quot;) and given to &quot;load&quot; in DateTime::Locale.</dd> 
<dt>from &quot;InstanceOf['Locale::Maketext']&quot;</dt> 
<dd>The &quot;Locale::Maketext/language_tag&quot; attribute will be used with &quot;load&quot; in DateTime::Locale.</dd>
</dl> 
<dl> 
<dt>&quot;TimeZone&quot;</dt> 
<dd>A class type for DateTime::TimeZone. Coercions from:</dd>
</dl> <dl> 
<dt>from &quot;Str&quot;</dt> 
<dd>Treated as a time zone name or offset. See &quot;USAGE&quot; in DateTime::TimeZone for more details on the allowed values. <p>Delegates to &quot;new&quot; in DateTime::TimeZone with the string as the &quot;name&quot; argument.</p> </dd>
</dl> 
<dl> 
<dt>&quot;Now&quot;</dt> 
<dd>Type constraint with only one allowed value, the string &quot;now&quot;. <p>This is exported for compatibility with MooseX::Types::DateTime, which exports such a constraint, even though it is not documented.</p> </dd> 
<dt>&quot;DateTimeWithZone&quot;</dt> 
<dd>A subtype of &quot;DateTime&quot; for objects with a defined (non-floating) time zone. <p>This type constraint inherits its coercions from &quot;DateTime&quot;.</p> </dd> 
<dt>&quot;DateTimeWithZone[`a]&quot;</dt> 
<dd>The &quot;DateTimeWithZone&quot; type constraint may be parameterized with a DateTime::TimeZone object, or a string that can be coerced into one.  <pre>   has start_date =&gt; (
      is      =&gt; 'ro',
      isa     =&gt; DateTimeWithZone['Europe/London'],
      coerce  =&gt; 1,
   );
    </pre> <p>This type constraint inherits its coercions from &quot;DateTime&quot;, and will additionally call &quot;set_time_zone&quot; in DateTime to shift objects into the correct timezone.</p> </dd> 
<dt>&quot;DateTimeUTC&quot;</dt> 
<dd>Shortcut for &quot;DateTimeWithZone[&quot;UTC&quot;]&quot;.</dd>
</dl> <h3>Named Coercions</h3>
<p>It is hoped that Type::Tiny will help avoid the proliferation of modules like MooseX::Types::DateTimeX, MooseX::Types::DateTime::ButMaintained, and MooseX::Types::DateTime::MoreCoercions. It makes it very easy to add coercions to a type constraint at the point of use:</p>

<pre>   has start_date =&gt; (
      is      =&gt; 'ro',
      isa     =&gt; DateTime-&gt;plus_coercions(
         InstanceOf['MyApp::DT'] =&gt; sub { $_-&gt;to_DateTime }
      ),
      coerce  =&gt; 1,
   );
</pre>
<p>Even easier, this module exports some named coercions.</p>
<dl> 
<dt>&quot;Format[`a]&quot;</dt> 
<dd>May be passed an object providing a &quot;parse_datetime&quot; method, or a class name from the &quot;DateTime::Format::&quot; namespace (upon which &quot;new&quot; will be called). <p>For example:</p>  <pre>   DateTime-&gt;plus_coercions( Format['ISO8601'] )
    </pre> <p>Or:</p>  <pre>   DateTimeUTC-&gt;plus_coercions(
      Format[
         DateTime::Format::Natural-&gt;new(lang =&gt; 'en')
      ]
   )
    </pre> </dd> 
<dt>&quot;Strftime[`a]&quot;</dt> 
<dd>A pattern for serializing a DateTime object into a string using &quot;strftime&quot; in DateTime.  <pre>   Str-&gt;plus_coercions( Strftime['%a %e %b %Y'] );
    </pre> </dd> 
<dt>&quot;ToISO8601&quot;</dt> 
<dd>A coercion for serializing a DateTime object into a string using &quot;iso8601&quot; in DateTime.  <pre>   Str-&gt;plus_coercions( ToISO8601 );
    </pre> </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=Types-DateTime&gt;.</p> <h2>SEE ALSO</h2>
<p>MooseX::Types::DateTime, Type::Tiny::Manual, DateTime, DateTime::Duration, DateTime::Locale, DateTime::TimeZone.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2014, 2017 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>

---
title: "Types::Common::String(3)"
name: "types-common-string"
section: "3"
letter: "t"
url: "/docs/linux/man/3-types-common-string/"
description: "Types::Common::String – drop-in replacement for MooseX::Types::Common::String"
---

<p>Types::Common::String – drop-in replacement for MooseX::Types::Common::String</p> <h2>STATUS</h2>
<p>This module is covered by the Type-Tiny stability policy.</p> <h2>DESCRIPTION</h2>
<p>A drop-in replacement for MooseX::Types::Common::String.</p> <h3>Types</h3>
<p>The following types are similar to those described in MooseX::Types::Common::String.</p>
<ul> <li><b>SimpleStr</b></li> <li><b>NonEmptySimpleStr</b></li> <li><b>NumericCode</b></li> <li><b>LowerCaseSimpleStr</b></li> <li><b>UpperCaseSimpleStr</b></li> <li><b>Password</b></li> <li><b>StrongPassword</b></li> <li><b>NonEmptyStr</b></li> <li><b>LowerCaseStr</b></li> <li><b>UpperCaseStr</b></li>
</ul>
<p>This module also defines some extra type constraints not found in MooseX::Types::Common::String.</p>
<ul> <li><b>StrLength[`min, `max]</b> <p>Type constraint for a string between min and max characters long. For example:</p>  <pre>  StrLength[4, 20]
    </pre> <p>It is sometimes useful to combine this with another type constraint in an intersection.</p>  <pre>  (LowerCaseStr) &amp; (StrLength[4, 20])
    </pre> <p>The max length can be omitted.</p>  <pre>  StrLength[10]   # at least 10 characters
    </pre> <p>Lengths are inclusive.</p> </li> <li><b>DelimitedStr[`delimiter, `type, `min, `max, `ws]</b> <p>Parameterized constraint for delimited strings, such as comma-delimited.</p> <p><b>DelimitedStr[&quot;,&quot;, Int, 1, 3]</b> will allow between 1 and 3 integers, separated by commas. So &quot;1,42,-999&quot; will pass the type constraint, but &quot;Hello,45&quot; will fail.</p> <p>The ws parameter allows optional whitespace surrounding the delimiters, as well as optional leading and trailing whitespace.</p> <p>The type, min, max, and ws parameters are optional.</p> <p>Parameterized <b>DelimitedStr</b> type constraints will automatically have a coercion from <b>ArrayRef[`type]</b> which uses &quot;join&quot; to join by the delimiter. The plain unparameterized type constraint <b>DelimitedStr</b> has a coercion from <b>ArrayRef[Str]</b> which joins the strings using the list separator $&quot; (which is a space by default).</p> </li>
</ul> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-type-tiny/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Types::Standard, Types::Common::Numeric.</p>
<p>MooseX::Types::Common, MooseX::Types::Common::Numeric, MooseX::Types::Common::String.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>

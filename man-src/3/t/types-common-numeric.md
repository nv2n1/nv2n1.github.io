---
title: "Types::Common::Numeric(3)"
name: "types-common-numeric"
section: "3"
letter: "t"
url: "/docs/linux/man/3-types-common-numeric/"
description: "Types::Common::Numeric – drop-in replacement for MooseX::Types::Common::Numeric"
---

<p>Types::Common::Numeric – drop-in replacement for MooseX::Types::Common::Numeric</p> <h2>STATUS</h2>
<p>This module is covered by the Type-Tiny stability policy.</p> <h2>DESCRIPTION</h2>
<p>A drop-in replacement for MooseX::Types::Common::Numeric.</p> <h3>Types</h3>
<p>The following types are similar to those described in MooseX::Types::Common::Numeric.</p>
<ul> <li><b>PositiveNum</b></li> <li><b>PositiveOrZeroNum</b></li> <li><b>PositiveInt</b></li> <li><b>PositiveOrZeroInt</b></li> <li><b>NegativeNum</b></li> <li><b>NegativeOrZeroNum</b></li> <li><b>NegativeInt</b></li> <li><b>NegativeOrZeroInt</b></li> <li><b>SingleDigit</b> <p>&quot;SingleDigit&quot; interestingly accepts the numbers -9 to -1; not just 0 to 9.</p> </li>
</ul>
<p>This module also defines an extra pair of type constraints not found in MooseX::Types::Common::Numeric.</p>
<ul> <li><b>IntRange[`min, `max]</b> <p>Type constraint for an integer between min and max. For example:</p>  <pre>  IntRange[1, 10]
    </pre> <p>The maximum can be omitted.</p>  <pre>  IntRange[10]   # at least 10
    </pre> <p>The minimum and maximum are inclusive.</p> </li> <li><b>NumRange[`min, `max]</b> <p>Type constraint for a number between min and max. For example:</p>  <pre>  NumRange[0.1, 10.0]
    </pre> <p>As with IntRange, the maximum can be omitted, and the minimum and maximum are inclusive.</p> <p>Exclusive ranges can be useful for non-integer values, so additional parameters can be given to make the minimum and maximum exclusive.</p>  <pre>  NumRange[0.1, 10.0, 0, 0]  # both inclusive
  NumRange[0.1, 10.0, 0, 1]  # exclusive maximum, so 10.0 is invalid
  NumRange[0.1, 10.0, 1, 0]  # exclusive minimum, so 0.1 is invalid
  NumRange[0.1, 10.0, 1, 1]  # both exclusive
    </pre> <p>Making one of the limits exclusive means that a &quot;&lt;&quot; or &quot;&gt;&quot; operator will be used instead of the usual &quot;&lt;=&quot; or &quot;&gt;=&quot; operators.</p> </li>
</ul> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-type-tiny/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Types::Standard, Types::Common::String.</p>
<p>MooseX::Types::Common, MooseX::Types::Common::Numeric, MooseX::Types::Common::String.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>

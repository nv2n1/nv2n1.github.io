---
title: "Perl::Critic::Policy::RegularExpressions::RequireLineBoundaryMatching(3)"
name: "perl-critic-policy-regularexpressions-requirelineboundarymatching"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-regularexpressions-requirelineboundarymatching/"
description: "Perl::Critic::Policy::RegularExpressions::RequireLineBoundaryMatching – Always use the \"/m\" modifier with regular expressions."
---

<p>Perl::Critic::Policy::RegularExpressions::RequireLineBoundaryMatching – Always use the &quot;/m&quot; modifier with regular expressions.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Folks coming from a &quot;sed&quot; or &quot;awk&quot; background tend to assume that '$' and '^' match the beginning and end of the line, rather than then beginning and end of the string. Adding the '/m' flag to your regex makes it behave as most people expect it should.</p>

<pre>    my $match = m{ ^ $pattern $ }x;  #not ok
    my $match = m{ ^ $pattern $ }xm; #ok
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>NOTES</h2>
<p>For common regular expressions like e-mail addresses, phone numbers, dates, etc., have a look at the Regexp::Common module. Also, be cautions about slapping modifier flags onto existing regular expressions, as they can drastically alter their meaning. See &lt;http://www.perlmonks.org/?node_id=484238&gt; for an interesting discussion on the effects of blindly modifying regular expression flags.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>

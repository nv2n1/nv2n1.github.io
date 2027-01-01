---
title: "Perl::Critic::Policy::RegularExpressions::RequireExtendedFormatting(3)"
name: "perl-critic-policy-regularexpressions-requireextendedformatting"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-regularexpressions-requireextendedformatting/"
description: "Perl::Critic::Policy::RegularExpressions::RequireExtendedFormatting – Always use the \"/x\" modifier with regular expressions."
---

<p>Perl::Critic::Policy::RegularExpressions::RequireExtendedFormatting – Always use the &quot;/x&quot; modifier with regular expressions.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Extended regular expression formatting allows you mix whitespace and comments into the pattern, thus making them much more readable.</p>

<pre>    # Match a single-quoted string efficiently...
    m{'[^\\']*(?:\\.[^\\']*)*'};  #Huh?
    # Same thing with extended format...
    m{
        '           # an opening single quote
        [^\\']      # any non-special chars (i.e. not backslash or single quote)
        (?:         # then all of...
            \\ .    #    any explicitly backslashed char
            [^\\']* #    followed by a non-special char
        )*          # ...repeated zero or more times
        '           # a closing single quote
    }x;
</pre> <h2>CONFIGURATION</h2>
<p>You might find that putting a &quot;/x&quot; on short regular expressions to be excessive. An exception can be made for them by setting &quot;minimum_regex_length_to_complain_about&quot; to the minimum match length you'll allow without a &quot;/x&quot;. The length only counts the regular expression, not the braces or operators.</p>

<pre>    [RegularExpressions::RequireExtendedFormatting]
    minimum_regex_length_to_complain_about = 5
    $num =~ m&lt;(\d+)&gt;;              # ok, only 5 characters
    $num =~ m&lt;\d\.(\d+)&gt;;          # not ok, 9 characters
</pre>
<p>This option defaults to 0.</p>
<p>Because using &quot;/x&quot; on a regex which has whitespace in it can make it harder to read (you have to escape all that innocent whitespace), by default, you can have a regular expression that only contains whitespace and word characters without the modifier. If you want to restrict this, turn on the &quot;strict&quot; option.</p>

<pre>    [RegularExpressions::RequireExtendedFormatting]
    strict = 1
    $string =~ m/Basset hounds got long ears/;  # no longer ok
</pre>
<p>This option defaults to false.</p> <h2>NOTES</h2>
<p>For common regular expressions like e-mail addresses, phone numbers, dates, etc., have a look at the Regexp::Common module. Also, be cautions about slapping modifier flags onto existing regular expressions, as they can drastically alter their meaning. See &lt;http://www.perlmonks.org/?node_id=484238&gt; for an interesting discussion on the effects of blindly modifying regular expression flags.</p> <h2>TO DO</h2>
<p>Add an exemption for regular expressions that contain &quot;\Q&quot; at the front and don't use &quot;\E&quot; until the very end, if at all.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>

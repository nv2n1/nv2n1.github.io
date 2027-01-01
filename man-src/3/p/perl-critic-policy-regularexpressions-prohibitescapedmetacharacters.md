---
title: "Perl::Critic::Policy::RegularExpressions::ProhibitEscapedMetacharacters(3)"
name: "perl-critic-policy-regularexpressions-prohibitescapedmetacharacters"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-regularexpressions-prohibitescapedmetacharacters/"
description: "Perl::Critic::Policy::RegularExpressions::ProhibitEscapedMetacharacters – Use character classes for literal meta-characters instead of escapes."
---

<p>Perl::Critic::Policy::RegularExpressions::ProhibitEscapedMetacharacters – Use character classes for literal meta-characters instead of escapes.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Ever heard of leaning toothpick syndrome? That comes from writing regular expressions that match on characters that are significant in regular expressions. For example, the expression to match four forward slashes looks like:</p>

<pre>    m/\/\/\/\//;
</pre>
<p>Well, this policy doesn't solve that problem (write it as &quot;m{////}&quot; instead!) but solves a related one. As seen above, the escapes make the expression hard to parse visually. One solution is to use character classes. You see, inside of character classes, the only characters that are special are &quot;\&quot;, &quot;]&quot;, &quot;^&quot; and &quot;-&quot;, so you don't need to escape the others. So instead of the following loose IPv4 address matcher:</p>

<pre>    m/ \d+ \. \d+ \. \d+ \. \d+ /x;
</pre>
<p>You could write:</p>

<pre>    m/ \d+ [.] \d+ [.] \d+ [.] \d+ /x;
</pre>
<p>which is certainly more readable, if less recognizable prior the publication of Perl Best Practices. (Of course, you should really use Regexp::Common::net to match IPv4 addresses!)</p>
<p>Specifically, this policy forbids backslashes immediately prior to the following characters:</p>

<pre>    { } ( ) . * + ? | #
</pre>
<p>We make special exception for &quot;$&quot; because &quot;/[$]/&quot; turns into &quot;/[5.008006/&quot; for Perl 5.8.6. We also make an exception for &quot;^&quot; because it has special meaning (negation) in a character class. Finally, &quot;[&quot; and &quot;]&quot; are exempt, of course, because they are awkward to represent in character classes.</p>
<p>Note that this policy does not forbid unnecessary escaping. So go ahead and (pointlessly) escape &quot;!&quot; characters.</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>BUGS</h2>
<p>Perl treats &quot;m/[#]/x&quot; in unexpected ways. I think it's a bug in Perl itself, but am not 100% sure that I have not simply misunderstood...</p>
<p>This part makes sense:</p>

<pre>    &quot;#f&quot; =~ m/[#]f/x;     # match
    &quot;#f&quot; =~ m/[#]a/x;     # no match
</pre>
<p>This doesn't:</p>

<pre>    $qr  = qr/f/;
    &quot;#f&quot; =~ m/[#]$qr/x; # no match
</pre>
<p>Neither does this:</p>

<pre>    print qr/[#]$qr/x;  # yields '(?x-ism:[#]$qr
                                )'
</pre> <h2>CREDITS</h2>
<p>Initial development of this policy was supported by a grant from the Perl Foundation.</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2023 Chris Dolan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module</p>

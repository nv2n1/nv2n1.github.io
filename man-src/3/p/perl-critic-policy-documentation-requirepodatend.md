---
title: "Perl::Critic::Policy::Documentation::RequirePodAtEnd(3)"
name: "perl-critic-policy-documentation-requirepodatend"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-documentation-requirepodatend/"
description: "Perl::Critic::Policy::Documentation::RequirePodAtEnd – All POD should be after \"__END__\"."
---

<p>Perl::Critic::Policy::Documentation::RequirePodAtEnd – All POD should be after &quot;__END__&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Perl stops processing code when it sees an &quot;__END__&quot; statement. So, to save processing time, it's faster to put documentation after the &quot;__END__&quot;. Also, writing all the POD in one place usually leads to a more cohesive document, rather than being forced to follow the layout of your code. This policy issues violations if any POD is found before an &quot;__END__&quot;.</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>NOTES</h2>
<p>Some folks like to use &quot;=for&quot;, and &quot;=begin&quot;, and &quot;=end&quot; tags to create block comments in-line with their code. Since those tags aren't usually part of the documentation, this Policy does allows them to appear before the &quot;__END__&quot; statement.</p>

<pre>    =begin comments
    frobulate()
    Accepts:  A list of things to frobulate
    Returns:  True if successful
    =end comments
    sub frobulate { ... }
</pre> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2011 Chris Dolan.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module</p>

---
title: "CPAN::API::HOWTO(3)"
name: "cpan-api-howto"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-api-howto/"
description: "CPAN::API::HOWTO – a recipe book for programming with CPAN.pm"
---

<p>CPAN::API::HOWTO – a recipe book for programming with CPAN.pm</p> <h2>RECIPES</h2>
<p>All of these recipes assume that you have put &quot;use CPAN&quot; at the top of your program.</p> <h3>What distribution contains a particular module?</h3>
<pre>    my $distribution = CPAN::Shell-&gt;expand(
        &quot;Module&quot;, &quot;Data::UUID&quot;
    )-&gt;distribution()-&gt;pretty_id();
</pre>
<p>This returns a string of the form &quot;AUTHORID/TARBALL&quot;. If you want the full path and filename to this distribution on a CPAN mirror, then it is &quot;.../authors/id/A/AU/AUTHORID/TARBALL&quot;.</p> <h3>What modules does a particular distribution contain?</h3>
<pre>    CPAN::Index-&gt;reload();
    my @modules = CPAN::Shell-&gt;expand(
        &quot;Distribution&quot;, &quot;JHI/Graph-0.83.tar.gz&quot;
    )-&gt;containsmods();
</pre>
<p>You may also refer to a distribution in the form A/AU/AUTHORID/TARBALL.</p> <h2>SEE ALSO</h2>
<p>the main CPAN.pm documentation</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p> <h2>AUTHOR</h2>
<p>David Cantrell</p>

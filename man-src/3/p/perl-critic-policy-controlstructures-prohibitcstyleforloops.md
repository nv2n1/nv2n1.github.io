---
title: "Perl::Critic::Policy::ControlStructures::ProhibitCStyleForLoops(3)"
name: "perl-critic-policy-controlstructures-prohibitcstyleforloops"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-controlstructures-prohibitcstyleforloops/"
description: "Perl::Critic::Policy::ControlStructures::ProhibitCStyleForLoops – Write \"for(0..20)\" instead of \"for($i=0; $i<=20; $i++)\"."
---

<p>Perl::Critic::Policy::ControlStructures::ProhibitCStyleForLoops – Write &quot;for(0..20)&quot; instead of &quot;for($i=0; $i&lt;=20; $i++)&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>The 3-part &quot;for&quot; loop that Perl inherits from C is butt-ugly, and only really necessary if you need irregular counting. The very Perlish &quot;..&quot; operator is much more elegant and readable.</p>

<pre>    for($i=0; $i&lt;=$max; $i++){      #ick!
        do_something($i);
    }
    for(0..$max){                   #very nice
        do_something($_);
    }
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>

---
title: "Perl::Critic::Policy::ControlStructures::ProhibitLabelsWithSpecialBlockNames(3)"
name: "perl-critic-policy-controlstructures-prohibitlabelswithspecialblocknames"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-controlstructures-prohibitlabelswithspecialblocknames/"
description: "Perl::Critic::Policy::ControlStructures::ProhibitLabelsWithSpecialBlockNames – Don't use labels that are the same as the special block names."
---

<p>Perl::Critic::Policy::ControlStructures::ProhibitLabelsWithSpecialBlockNames – Don't use labels that are the same as the special block names.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>When using one of the special Perl blocks &quot;BEGIN&quot;, &quot;END&quot;, &quot;CHECK&quot;, &quot;INIT&quot;, and &quot;UNITCHECK&quot;, it is easy to mistakenly add a colon to the end of the block name. E.g.:</p>

<pre>    # a BEGIN block that gets executed at compile time.
    BEGIN { &lt;...code...&gt; }
    # an ordinary labeled block that gets executed at run time.
    BEGIN: { &lt;...code...&gt; }
</pre>
<p>The labels &quot;BEGIN:&quot;, &quot;END:&quot;, etc. are probably errors. This policy prohibits the special Perl block names from being used as labels.</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>SEE ALSO</h2>
<p>The Perl Buzz article on this issue at &lt;http://perlbuzz.com/2008/05/colons-invalidate-your-begin-and-end-blocks.html&gt;.</p> <h2>ACKNOWLEDGMENT</h2>
<p>Randy Lauen for identifying the problem.</p> <h2>AUTHOR</h2>
<p>Mike O'Regan</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2008-2011 Mike O'Regan. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

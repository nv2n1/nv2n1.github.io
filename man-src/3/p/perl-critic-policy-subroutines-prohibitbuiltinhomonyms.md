---
title: "Perl::Critic::Policy::Subroutines::ProhibitBuiltinHomonyms(3)"
name: "perl-critic-policy-subroutines-prohibitbuiltinhomonyms"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-subroutines-prohibitbuiltinhomonyms/"
description: "Perl::Critic::Policy::Subroutines::ProhibitBuiltinHomonyms – Don't declare your own \"open\" function."
---

<p>Perl::Critic::Policy::Subroutines::ProhibitBuiltinHomonyms – Don't declare your own &quot;open&quot; function.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Common sense dictates that you shouldn't declare subroutines with the same name as one of Perl's built-in functions or keywords. See perlfunc for a list of built-in functions; see perlsyn for keywords.</p>

<pre>  sub open {}    #not ok
  sub exit {}    #not ok
  sub print {}   #not ok
  sub foreach {} #not ok
  sub if {}      #not ok
  #You get the idea...
</pre>
<p>Exceptions are made for &quot;BEGIN&quot;, &quot;END&quot;, &quot;INIT&quot; and &quot;CHECK&quot; blocks, as well as &quot;AUTOLOAD&quot;, &quot;DESTROY&quot;, and &quot;import&quot; subroutines.</p> <h2>CONFIGURATION</h2>
<p>You can configure additional builtin homonyms to accept by specifying them in a space-delimited list to the &quot;allow&quot; option:</p>

<pre>    [Subroutines::ProhibitBuiltinHomonyms]
    allow = default index
</pre>
<p>These are added to the default list of exemptions from this policy. So the above allows &quot;sub default {}&quot; and &quot;sub index {}&quot;.</p> <h2>CAVEATS</h2>
<p>It is reasonable to declare an <b>object</b> method with the same name as a Perl built-in function, since they are easily distinguished from each other. However, at this time, Perl::Critic cannot tell whether a subroutine is static or an object method.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2022 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>

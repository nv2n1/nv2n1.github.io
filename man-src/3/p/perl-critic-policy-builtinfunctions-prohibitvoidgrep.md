---
title: "Perl::Critic::Policy::BuiltinFunctions::ProhibitVoidGrep(3)"
name: "perl-critic-policy-builtinfunctions-prohibitvoidgrep"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-builtinfunctions-prohibitvoidgrep/"
description: "Perl::Critic::Policy::BuiltinFunctions::ProhibitVoidGrep – Don't use \"grep\" in void contexts."
---

<p>Perl::Critic::Policy::BuiltinFunctions::ProhibitVoidGrep – Don't use &quot;grep&quot; in void contexts.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>&quot;map&quot; and &quot;grep&quot; are intended to be pure functions, not mutators. If you want to iterate with side-effects, then you should use a proper &quot;for&quot; or &quot;foreach&quot; loop.</p>

<pre>    grep{ print frobulate($_) } @list;           #not ok
    print map{ frobulate($_) } @list;            #ok
    grep{ $_ = lc $_ } @list;                    #not ok
    for( @list ){ $_ = lc $_  };                 #ok
    map{ push @frobbed, frobulate($_) } @list;   #not ok
    @frobbed = map { frobulate($_) } @list;      #ok
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>

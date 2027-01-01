---
title: "Perl::Critic::Policy::BuiltinFunctions::RequireBlockGrep(3)"
name: "perl-critic-policy-builtinfunctions-requireblockgrep"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-builtinfunctions-requireblockgrep/"
description: "Perl::Critic::Policy::BuiltinFunctions::RequireBlockGrep – Write \"grep { /$pattern/ } @list\" instead of \"grep /$pattern/, @list\"."
---

<p>Perl::Critic::Policy::BuiltinFunctions::RequireBlockGrep – Write &quot;grep { /$pattern/ } @list&quot; instead of &quot;grep /$pattern/, @list&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>The expression forms of &quot;grep&quot; and &quot;map&quot; are awkward and hard to read. Use the block forms instead.</p>

<pre>    @matches = grep  /pattern/,    @list;        #not ok
    @matches = grep { /pattern/ }  @list;        #ok
    @mapped = map  transform($_),    @list;      #not ok
    @mapped = map { transform($_) }  @list;      #ok
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic::Policy::BuiltinFunctions::ProhibitStringyEval</p>
<p>Perl::Critic::Policy::BuiltinFunctions::RequireBlockMap</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2013 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>

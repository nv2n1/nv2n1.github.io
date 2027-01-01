---
title: "Perl::Critic::Policy::BuiltinFunctions::RequireGlobFunction(3)"
name: "perl-critic-policy-builtinfunctions-requireglobfunction"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-builtinfunctions-requireglobfunction/"
description: "Perl::Critic::Policy::BuiltinFunctions::RequireGlobFunction – Use \"glob q{*}\" instead of <*>."
---

<p>Perl::Critic::Policy::BuiltinFunctions::RequireGlobFunction – Use &quot;glob q{*}&quot; instead of &lt;*&gt;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Conway discourages the use of the &quot;&lt;..&gt;&quot; construct for globbing, as it is easily confused with the angle bracket file input operator. Instead, he recommends the use of the glob() function as it makes it much more obvious what you're attempting to do.</p>

<pre>    @files = &lt;*.pl&gt;;              # not ok
    @files = glob '*.pl';         # ok
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Graham TerMarsch &lt;graham@howlingfrog.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Graham TerMarsch. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

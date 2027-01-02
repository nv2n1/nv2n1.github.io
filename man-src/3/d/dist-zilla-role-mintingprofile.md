---
title: "Dist::Zilla::Role::MintingProfile(3)"
name: "dist-zilla-role-mintingprofile"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-role-mintingprofile/"
description: "Dist::Zilla::Role::MintingProfile – something that can find a minting profile dir"
---

<p>Dist::Zilla::Role::MintingProfile – something that can find a minting profile dir</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>DESCRIPTION</h2>
<p>Plugins implementing this role should provide &quot;profile_dir&quot; method, which, given a minting profile name, returns its directory.</p>
<p>The minting profile is a directory, containing arbitrary files used during creation of new distribution. Among other things notably, it should contain the 'profile.ini' file, listing the plugins used for minter initialization.</p>
<p>The default implementation &quot;profile_dir&quot; looks in the module's ShareDir.</p>
<p>After installing your profile, users will be able to start a new distribution, based on your profile with the:</p>

<pre>  $ dzil new -P Provider -p profile_name Distribution::Name
</pre> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

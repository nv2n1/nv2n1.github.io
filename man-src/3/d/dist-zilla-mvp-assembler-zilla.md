---
title: "Dist::Zilla::MVP::Assembler::Zilla(3)"
name: "dist-zilla-mvp-assembler-zilla"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-mvp-assembler-zilla/"
description: "Dist::Zilla::MVP::Assembler::Zilla – Dist::Zilla::MVP::Assembler for the Dist::Zilla object"
---

<p>Dist::Zilla::MVP::Assembler::Zilla – Dist::Zilla::MVP::Assembler for the Dist::Zilla object</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>OVERVIEW</h2>
<p>This is a subclass of Dist::Zilla::MVP::Assembler used when assembling the Dist::Zilla object.</p>
<p>It has a &quot;zilla_class&quot; attribute, which is used to determine what class of Dist::Zilla object to create. (This isn't very useful now, but will be in the future when minting and building use different subclasses of Dist::Zilla.)</p>
<p>Upon construction, the assembler will create a Dist::Zilla::MVP::RootSection as the initial section.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>zilla</h3>
<p>This method is a shortcut for retrieving the &quot;zilla&quot; from the root section. If called before that section has been finalized, it will result in an exception.</p> <h3>register_stash</h3>
<pre>  $assembler-&gt;register_stash($name =&gt; $stash_object);
</pre>
<p>This adds a stash to the assembler's zilla's stash registry -- unless the name is already taken, in which case an exception is raised.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

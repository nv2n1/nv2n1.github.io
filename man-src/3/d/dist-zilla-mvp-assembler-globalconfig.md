---
title: "Dist::Zilla::MVP::Assembler::GlobalConfig(3)"
name: "dist-zilla-mvp-assembler-globalconfig"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-mvp-assembler-globalconfig/"
description: "Dist::Zilla::MVP::Assembler::GlobalConfig – Dist::Zilla::MVP::Assembler for global configuration"
---

<p>Dist::Zilla::MVP::Assembler::GlobalConfig – Dist::Zilla::MVP::Assembler for global configuration</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>OVERVIEW</h2>
<p>This is a subclass of Dist::Zilla::MVP::Assembler used when assembling the global configuration. It has a &quot;stash_registry&quot; attribute, a hashref, into which stashes will be registered.</p>
<p>They get registered via the &quot;register_stash&quot; method, below, generally called by the &quot;register_component&quot; method on Dist::Zilla::Role::Stash-performing class.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>register_stash</h3>
<pre>  $assembler-&gt;register_stash($name =&gt; $stash_object);
</pre>
<p>This adds a stash to the assembler's stash registry -- unless the name is already taken, in which case an exception is raised.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

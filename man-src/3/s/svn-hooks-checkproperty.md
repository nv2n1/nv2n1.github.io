---
title: "SVN::Hooks::CheckProperty(3)"
name: "svn-hooks-checkproperty"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-hooks-checkproperty/"
description: "SVN::Hooks::CheckProperty – Check properties in added files."
---

<p>SVN::Hooks::CheckProperty – Check properties in added files.</p> <h2>VERSION</h2>
<p>version 1.36</p> <h2>SYNOPSIS</h2>
<p>This SVN::Hooks plugin checks if some files added to the repository have some properties set.</p><p>It's active in the "pre-commit" hook.</p><p>It's configured by the following directive.</p><h3>CHECK_PROPERTY(WHERE, PROPERTY[, VALUE])</h3><p>This directive enables the checking, causing the commit to abort if it doesn't comply.</p><p>The WHERE argument must be a qr/Regexp/ matching all files that must comply to this rule.</p><p>The PROPERTY argument is the name of the property that must be set for the files matching WHERE.</p><p>The optional VALUE argument specifies the value for PROPERTY depending on its type:</p><dl> 
<dt>UNDEF or not present</dt> 
<dd>The PROPERTY must be set.</dd> 
<dt>NUMBER</dt> 
<dd>If non-zero, the PROPERTY must be set. If zero, the PROPERTY must NOT be set.</dd> 
<dt>STRING</dt> 
<dd>The PROPERTY must be set with a value equal to the string.</dd> 
<dt>qr/Regexp/</dt> 
<dd>The PROPERTY must be set with a value that matches the Regexp.</dd>
</dl><p>Example:</p><pre><code>        CHECK_PROPERTY(qr/\.(?:do[ct]|od[bcfgimpst]|ot[ghpst]|pp[st]|xl[bst])$/i
               =&gt; 'svn:needs-lock');</code></pre><h2>AUTHOR</h2>
<p>Gustavo L. de M. Chaves &lt;gnustavo@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by CPqD &lt;www.cpqd.com.br&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

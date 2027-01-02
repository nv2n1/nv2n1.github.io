---
title: "SVN::Hooks::CheckCapability(3)"
name: "svn-hooks-checkcapability"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-hooks-checkcapability/"
description: "SVN::Hooks::CheckCapability – Check the svn client capabilities."
---

<p>SVN::Hooks::CheckCapability – Check the svn client capabilities.</p> <h2>VERSION</h2>
<p>version 1.36</p> <h2>SYNOPSIS</h2>
<p>This SVN::Hooks plugin checks if the Subversion client implements the required capabilities.</p><p>It's active in the "start-commit" hook.</p><p>It's configured by the following directive.</p><h3>CHECK_CAPABILITY(CAPABILITY...)</h3><p>This directive enables the checking, causing the commit to abort if it doesn't comply.</p><p>The arguments are a list of capability names. Every capability specified must be supported by the client in order to the hook to succeed.</p><p>Example:</p><pre><code>        CHECK_CAPABILITY('mergeinfo');</code></pre><h2>AUTHOR</h2>
<p>Gustavo L. de M. Chaves &lt;gnustavo@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by CPqD &lt;www.cpqd.com.br&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

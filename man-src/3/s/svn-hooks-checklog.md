---
title: "SVN::Hooks::CheckLog(3)"
name: "svn-hooks-checklog"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-hooks-checklog/"
description: "SVN::Hooks::CheckLog – Check log messages in commits."
---

<p>SVN::Hooks::CheckLog – Check log messages in commits.</p> <h2>VERSION</h2>
<p>version 1.36</p> <h2>SYNOPSIS</h2>
<p>This SVN::Hooks plugin allows one to check if the log message in a 'svn commit' conforms to a Regexp.</p><p>It's active in the "pre-commit" hook.</p><p>It's configured by the following directive.</p><h3>CHECK_LOG(REGEXP[, MESSAGE])</h3><p>The REGEXP argument must be a qr/quoted regexp/ which must match the commit log messages. If it doesn't, then the commit is aborted.</p><p>The MESSAGE argument is an optional error message that is shown to the user in case the check fails.</p><pre><code>        CHECK_LOG(qr/.../ =&gt; "The log message cannot be empty!");
        CHECK_LOG(qr/^\[(prj1|prj2|prj3)\]/
                  =&gt; "The log message must start with a project tag.");</code></pre><h2>AUTHOR</h2>
<p>Gustavo L. de M. Chaves &lt;gnustavo@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by CPqD &lt;www.cpqd.com.br&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

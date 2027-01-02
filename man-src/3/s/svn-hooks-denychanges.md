---
title: "SVN::Hooks::DenyChanges(3)"
name: "svn-hooks-denychanges"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-hooks-denychanges/"
description: "SVN::Hooks::DenyChanges – Deny some changes in a repository."
---

<p>SVN::Hooks::DenyChanges – Deny some changes in a repository.</p> <h2>VERSION</h2>
<p>version 1.36</p> <h2>SYNOPSIS</h2>
<p>This SVN::Hooks plugin is used to disallow the addition, deletion, or modification of parts of the repository structure.</p><p>It's active in the "pre-commit" hook.</p><p>It's configured by the following directives.</p><h3>DENY_ADDITION(REGEXP, ...)</h3><p>This directive denies the addition of new files matching the Regexps passed as arguments.</p><pre><code>        DENY_ADDITION(qr/\.(doc|xls|ppt)$/); # ODF only, please</code></pre><h3>DENY_DELETION(REGEXP, ...)</h3><p>This directive denies the deletion of files matching the Regexps passed as arguments.</p><pre><code>        DENY_DELETION(qr/contract/); # Can't delete contracts</code></pre><h3>DENY_UPDATE(REGEXP, ...)</h3><p>This directive denies the modification of files matching the Regexps passed as arguments.</p><pre><code>        DENY_UPDATE(qr/^tags/); # Can't modify tags</code></pre><h3>DENY_EXCEPT_USERS(LIST)</h3><p>This directive receives a list of user names which are to be exempt from the rules specified by the other directives.</p><pre><code>        DENY_EXCEPT_USERS(qw/john mary/);</code></pre><p>This rule exempts users "john" and "mary" from the other deny rules.</p><h2>AUTHOR</h2>
<p>Gustavo L. de M. Chaves &lt;gnustavo@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by CPqD &lt;www.cpqd.com.br&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

---
title: "SVN::Hooks::AllowLogChange(3)"
name: "svn-hooks-allowlogchange"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-hooks-allowlogchange/"
description: "SVN::Hooks::AllowLogChange – Allow changes in revision log messages."
---

<p>SVN::Hooks::AllowLogChange – Allow changes in revision log messages.</p> <h2>VERSION</h2>
<p>version 1.36</p> <h2>SYNOPSIS</h2>
<p>This SVN::Hooks plugin is used to allow revision log changes by some users.</p><p>It's deprecated. You should use SVN::Hooks::AllowPropChange instead.</p><p>It's active in the "pre-revprop-change" hook.</p><p>It's configured by the following directive.</p><h3>ALLOW_LOG_CHANGE(WHO, ...)</h3><p>This directive enables the change of revision log messages, which are maintained in the "svn:log" revision property.</p><p>The optional WHO argument specifies the users that are allowed to make those changes. If absent, any user can change a log message. Otherwise, it specifies the allowed users depending on its type.</p><dl> 
<dt>STRING</dt> 
<dd>Specify a single user by name.</dd> 
<dt>REGEXP</dt> 
<dd>Specify the class of users whose names are matched by the Regexp.</dd>
</dl><pre><code>        ALLOW_LOG_CHANGE();
        ALLOW_LOG_CHANGE('jsilva');
        ALLOW_LOG_CHANGE(qr/silva$/);</code></pre><h2>AUTHOR</h2>
<p>Gustavo L. de M. Chaves &lt;gnustavo@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by CPqD &lt;www.cpqd.com.br&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

---
title: "SVN::Hooks::Notify(3)"
name: "svn-hooks-notify"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-hooks-notify/"
description: "SVN::Hooks::Notify – Subversion activity notification."
---

<p>SVN::Hooks::Notify – Subversion activity notification.</p> <h2>VERSION</h2>
<p>version 1.36</p> <h2>SYNOPSIS</h2>
<p>This SVN::Hooks plugin sends notification emails for Subversion repository activity. It is actually a simple wrapper around the SVN::Notify module.</p><p>It's active in the "post-commit" hook.</p><p>It's configured by the following directives.</p><h3>NOTIFY_DEFAULTS(%HASH)</h3><p>This directive allows you to specify default arguments for the SVN::Notify constructor.</p><pre><code>        NOTIFY_DEFAULTS(
            user_domain =&gt; 'cpqd.com.br',
            sendmail    =&gt; '/usr/sbin/sendmail',
            language    =&gt; 'pt_BR',
        );
        NOTIFY_DEFAULTS(smtp =&gt; 'smtp.cpqd.com.br');</code></pre><p>Please, see the SVN::Notify documentation to know about all the available options.</p><h3>NOTIFY(%HASH)</h3><p>This directive merges the options received with the defaults obtained from NOTIFY_DEFAULTS and passes the result to the SVN::Notify constructor.</p><p>Note that neither the "repos_path" nor the "revision" options need to be specified. They are grokked automatically.</p><pre><code>        NOTIFY(
            to        =&gt; 'commit-list@example.com',
            with_diff =&gt; 1,
        );
        NOTIFY(
            to_email_map =&gt; {
                '^trunk/produtos|^branches' =&gt; 'commit-list@example.com',
                '^conf' =&gt; 'admin@example.com',
            },
            subject_prefix =&gt; '[REPO] ',
            attach_diff  =&gt; 1,
        );</code></pre><h2>AUTHOR</h2>
<p>Gustavo L. de M. Chaves &lt;gnustavo@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by CPqD &lt;www.cpqd.com.br&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

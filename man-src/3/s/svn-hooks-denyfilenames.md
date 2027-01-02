---
title: "SVN::Hooks::DenyFilenames(3)"
name: "svn-hooks-denyfilenames"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-hooks-denyfilenames/"
description: "SVN::Hooks::DenyFilenames – Deny some file names."
---

<p>SVN::Hooks::DenyFilenames – Deny some file names.</p> <h2>VERSION</h2>
<p>version 1.36</p> <h2>SYNOPSIS</h2>
<p>This SVN::Hooks plugin is used to disallow the addition of some file names.</p><p>It's active in the "pre-commit" hook.</p><p>It's configured by the following directives.</p><h3>DENY_FILENAMES(REGEXP, [REGEXP =&gt; MESSAGE], ...)</h3><p>This directive denies the addition of new files matching the Regexps passed as arguments. If any file or directory added in the commit matches one of the specified Regexps the commit is aborted with an error message telling about every denied file.</p><p>The arguments may be compiled Regexps or two-element arrays consisting of a compiled Regexp and a specific error message. If a file matches one of the lone Regexps an error message like this is produced:</p><pre><code>        DENY_FILENAMES: filename not allowed: filename</code></pre><p>If a file matches a Regexp associated with an error message, the specified error message is substituted for the 'filename not allowed' default.</p><p>Note that this directive specifies a default restriction. If there are any DENY_FILENAMES_PER_PATH directives (see below) being used, this one is only used for files that don't match any specific rules there.</p><p>Example:</p><pre><code>        DENY_FILENAMES(
            qr/\.(doc|xls|ppt)$/i, # ODF only, please
            [qr/\.(exe|zip|jar)/i =&gt; 'No binaries, please!'],
        );</code></pre><h3>DENY_FILENAMES_PER_PATH(REGEXP =&gt; REGEXP, REGEXP =&gt; [REGEXP =&gt; MESSAGE], ...)</h3><p>This directive is more specific than the DENY_FILENAMES, because it allows one to specify different restrictions in different regions of the repository tree.</p><p>Its arguments are a sequence of rules, each one consisting of a pair. The first element of each pair is a regular expression specifying where in the repository this rule applies. It applies if any file being added matches the regexp. The second element specifies the restrictions that should be imposed, just like the arguments to DENY_FILENAMES.</p><p>The first rule matching an added file is used to check it. The following rules aren't tried.</p><p>Only if no rules match a particular file will the restrictions defined by DENY_FILENAMES be imposed.</p><p>Example:</p><pre><code>        DENY_FILENAMES_PER_PATH(
            qr:/src/:   =&gt; [qr/[^\w.-]/ =&gt; 'source files must be strict'],
            qr:/doc/:   =&gt; qr/[^\w\s.-]/i, # document files allow spaces too.
            qr:/notes/: =&gt; qr/^$/,         # notes directory allows anything.
        );</code></pre><h2>AUTHOR</h2>
<p>Gustavo L. de M. Chaves &lt;gnustavo@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by CPqD &lt;www.cpqd.com.br&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

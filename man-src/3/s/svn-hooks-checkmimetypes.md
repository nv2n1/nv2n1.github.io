---
title: "SVN::Hooks::CheckMimeTypes(3)"
name: "svn-hooks-checkmimetypes"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-hooks-checkmimetypes/"
description: "SVN::Hooks::CheckMimeTypes – Require the svn:mime-type property."
---

<p>SVN::Hooks::CheckMimeTypes – Require the svn:mime-type property.</p> <h2>VERSION</h2>
<p>version 1.36</p> <h2>SYNOPSIS</h2>
<p>This SVN::Hooks plugin checks if the files added to the repository have the svn:mime-type property set. Moreover, for text files, it checks if the properties svn:eol-style and svn:keywords are also set.</p><p>The plugin was based on the check-mime-type.pl &lt;http://svn.digium.com/view/repotools/check-mime-type.pl&gt; script.</p><p>It's active in the "pre-commit" hook.</p><p>It's configured by the following directive.</p><h3>CHECK_MIMETYPES([MESSAGE])</h3><p>This directive enables the checking, causing the commit to abort if it doesn't comply.</p><p>The MESSAGE argument is an optional help message shown to the user in case the commit fails. Note that by default the plugin already inserts a rather verbose help message in case of errors.</p><pre><code>        CHECK_MIMETYPES("Use TortoiseSVN -&gt; Properties menu option to set properties.");</code></pre><h2>AUTHOR</h2>
<p>Gustavo L. de M. Chaves &lt;gnustavo@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by CPqD &lt;www.cpqd.com.br&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

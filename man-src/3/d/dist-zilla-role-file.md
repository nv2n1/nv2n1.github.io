---
title: "Dist::Zilla::Role::File(3)"
name: "dist-zilla-role-file"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-role-file/"
description: "Dist::Zilla::Role::File – something that can act like a file"
---

<p>Dist::Zilla::Role::File – something that can act like a file</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>DESCRIPTION</h2>
<p>This role describes a file that may be written into the shipped distribution.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>name</h3>
<p>This is the name of the file to be written out.</p> <h3>added_by</h3>
<p>This is a list of strings describing when and why the file was added to the distribution and when it was updated (its content, filename, or other attributes). It will generally be updated by a plugin implementing the FileMunger role. Its accessor will return the list of strings, concatenated with '; '.</p> <h3>mode</h3>
<p>This is the mode with which the file should be written out. It's an integer with the usual &quot;chmod&quot; semantics. It defaults to 0644.</p> <h2>METHODS</h2> <h3>is_bytes</h3>
<p>Returns true if the &quot;encoding&quot; is bytes. When true, accessing &quot;content&quot; will be an error.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

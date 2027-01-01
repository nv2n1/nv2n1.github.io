---
title: "Perl::Critic::Command(3)"
name: "perl-critic-command"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-command/"
description: "Perl::Critic::Command – Guts of perlcritic."
---

<p>Perl::Critic::Command – Guts of perlcritic.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Perl::Critic::Command qw&lt; run &gt;;
    local @ARGV = qw&lt; --statistics-only lib bin &gt;;
    run();</code></pre><h2>DESCRIPTION</h2>
<p>This is the implementation of the perlcritic command. You can use this to run the command without going through a command interpreter.</p> <h2>INTERFACE SUPPORT</h2>
<p>This is considered to be a public class. However, its interface is experimental, and will likely change.</p> <h2>IMPORTABLE SUBROUTINES</h2>
<dl> 
<dt>run()</dt> 
<dd>Does the equivalent of the perlcritic command. Unfortunately, at present, this doesn't take any parameters but uses @ARGV to get its input instead. Count on this changing; don't count on the current interface.</dd>
</dl> <h2>TO DO</h2>
<p>Make run() take parameters. The equivalent of @ARGV should be passed as a reference.</p>
<p>Turn this into an object.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2023 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>

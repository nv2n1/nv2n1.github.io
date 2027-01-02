---
title: "Dist::Zilla::Plugin::Run::BeforeArchive(3)"
name: "dist-zilla-plugin-run-beforearchive"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-run-beforearchive/"
description: "Dist::Zilla::Plugin::Run::BeforeArchive – execute a command of the distribution before creating the archive"
---

<p>Dist::Zilla::Plugin::Run::BeforeArchive – execute a command of the distribution before creating the archive</p> <h2>VERSION</h2>
<p>version 0.050</p> <h2>SYNOPSIS</h2>
<pre><code>  [Run::BeforeArchive]
  run = script/do_this.pl --dir %d --version %v
  run = script/do_that.pl</code></pre><h2>DESCRIPTION</h2>
<p>This plugin executes the specified command before the archive file is built.</p> <h2>POSITIONAL PARAMETERS</h2>
<p>See &quot;CONVERSIONS&quot; in Dist::Zilla::Plugin::Run for the list of common formatting variables available to all plugins.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Dist-Zilla-Plugin-Run&gt; (or bug-Dist-Zilla-Plugin-Run@rt.cpan.org &lt;mailto:bug-Dist-Zilla-Plugin-Run@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://dzil.org/#mailing-list&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#distzilla&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#distzilla&gt;.</p> <h2>AUTHOR</h2>
<p>Torsten Raudssus &lt;torsten@raudss.us&gt; &lt;https://raudss.us/&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2010 by Raudssus Social Software &lt;https://raudss.us/&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

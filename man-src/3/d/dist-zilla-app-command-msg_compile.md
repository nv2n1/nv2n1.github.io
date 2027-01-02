---
title: "Dist::Zilla::App::Command::msg_compile(3)"
name: "dist-zilla-app-command-msg_compile"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-app-command-msg_compile/"
description: "Dist::Zilla::App::Command::msg_compile – Compile language translation files"
---

<p>Dist::Zilla::App::Command::msg_compile - Compile language translation files</p> <h2>Synopsis</h2>
<p>In dist.ini:</p><pre><code>  [LocaleTextDomain]
  textdomain = My-App
  lang_dir = po</code></pre><p>On the command line:</p><pre><code>  dzil msg-compile po/fr.po</code></pre><h2>Description</h2>
<p>This command compiles one or more GNU gettext &lt;http://www.gnu.org/software/gettext/&gt;-style language catalogs into a directory in your distribution. The idea is to be able to easily compile a catalog while working on it, to see how it works, without having to compile the entire distribution. It can either compile the specified translation files, or will scan the language directory to compile all the translation files in the distribution. It relies on the settings from the &quot;LocaleTextDomain&quot; plugin for its settings, and requires that the GNU gettext utilities be available.</p> <h3>Options</h3>
<p><i>&quot;-d&quot;</i><i></i></p>
<p><i>&quot;--dest-dir&quot;</i><i></i></p>
<p>Destination directory for the compiled catalogs. The compiled language files will be stored in this directory as <i>LocaleData/$language/LC_MESSAGES/$textdomain.mo</i>. As long as the specified directory is in Perl's @INC, Locale::TextDomain should be able to find them there. Defaults to the current directory.</p>
<p><i>&quot;--msgfmt&quot;</i><i></i></p>
<p>The location of the &quot;msgfmt&quot; program, which is distributed with GNU gettext &lt;http://www.gnu.org/software/gettext/&gt;. Defaults to just &quot;msgfmt&quot; (or &quot;msgfmt.exe&quot; on Windows), which should work if it's in your path.</p> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>Contributor</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>Copyright and License</h2>
<p>This software is copyright (c) 2012-2017 by David E. Wheeler.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

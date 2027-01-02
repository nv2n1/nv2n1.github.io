---
title: "Dist::Zilla::App::Command::msg_init(3)"
name: "dist-zilla-app-command-msg_init"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-app-command-msg_init/"
description: "Dist::Zilla::App::Command::msg_init – Add language translation catalogs to a dist"
---

<p>Dist::Zilla::App::Command::msg_init - Add language translation catalogs to a dist</p> <h2>Synopsis</h2>
<p>In dist.ini:</p><pre><code>  [LocaleTextDomain]
  textdomain = My-App
  lang_dir = po</code></pre><p>On the command line:</p><pre><code>  dzil msg-init fr</code></pre><h2>Description</h2>
<p>This command initializes and adds one or more GNU gettext &lt;http://www.gnu.org/software/gettext/&gt;-style language catalogs to your distribution. It can either use an existing template file (such as can be created with the &quot;msg-scan&quot; command) or will scan your distribution's Perl modules directly to create the catalog. It relies on the settings from the &quot;LocaleTextDomain&quot; plugin for its settings, and requires that the GNU gettext utilities be available.</p> <h3>Options</h3>
<p><i>&quot;--xgettext&quot;</i><i></i></p>
<p>The location of the &quot;xgettext&quot; program, which is distributed with GNU gettext &lt;http://www.gnu.org/software/gettext/&gt;. Defaults to just &quot;xgettext&quot; (or &quot;xgettext.exe&quot; on Windows), which should work if it's in your path. Not used if &quot;--pot-file&quot; points to an existing template file.</p>
<p><i>&quot;--msginit&quot;</i><i></i></p>
<p>The location of the &quot;msginit&quot; program, which is distributed with GNU gettext &lt;http://www.gnu.org/software/gettext/&gt;. Defaults to just &quot;msginit&quot; (or &quot;msginit.exe&quot; on Windows), which should work if it's in your path.</p>
<p><i>&quot;--encoding&quot;</i><i></i></p>
<p>The encoding to assume the Perl modules are encoded in. Defaults to &quot;UTF-8&quot;.</p>
<p><i>&quot;--pot-file&quot;</i><i></i></p>
<p>The name of the template file to use to generate the message catalogs. If not specified, &quot;$lang_dir/$textdomain.pot&quot; will be used if it exists. Otherwise, a temporary template file will be created by scanning the Perl sources.</p>
<p><i>&quot;--copyright-holder&quot;</i><i></i></p>
<p>Name of the application copyright holder. Defaults to the copyright holder defined in <i>dist.ini</i>. Used only to generate a temporary template file.</p>
<p><i>&quot;--bugs-email&quot;</i><i></i></p>
<p>Email address to which translation bug reports should be sent. Defaults to the email address of the first distribution author, if available. Used only to generate a temporary template file.</p> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>Contributor</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>Copyright and License</h2>
<p>This software is copyright (c) 2012-2017 by David E. Wheeler.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

---
title: "Dist::Zilla::App::Command::msg_merge(3)"
name: "dist-zilla-app-command-msg_merge"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-app-command-msg_merge/"
description: "Dist::Zilla::App::Command::msg_merge – Merge localization strings into translation catalogs"
---

<p>Dist::Zilla::App::Command::msg_merge - Merge localization strings into translation catalogs</p> <h2>Synopsis</h2>
<p>In dist.ini:</p><pre><code>  [LocaleTextDomain]
  textdomain = My-App
  lang_dir = po</code></pre><p>On the command line:</p><pre><code>  dzil msg-init fr de</code></pre><p>Later, after adding or modifying localizations strings:</p><pre><code>  dzil msg-merge</code></pre><h2>Description</h2>
<p>This command merges localization strings into translation catalog files. The strings are merged from a GNU gettext &lt;http://www.gnu.org/software/gettext/&gt;-style language translation template, which can be created by the &quot;msg-scan&quot; command. If no template file is found or can be found, the Perl sources will be scanned to create a temporary one.</p>
<p>This command relies on the settings from the &quot;LocaleTextDomain&quot; plugin for its settings, and requires that the GNU gettext utilities be available.</p> <h3>Options</h3>
<p><i>&quot;--xgettext&quot;</i><i></i></p>
<p>The location of the &quot;xgettext&quot; program, which is distributed with GNU gettext &lt;http://www.gnu.org/software/gettext/&gt;. Defaults to just &quot;xgettext&quot; (or &quot;xgettext.exe&quot; on Windows), which should work if it's in your path. Not used if &quot;--pot-file&quot; is specified.</p>
<p><i>&quot;--msgmerge&quot;</i><i></i></p>
<p>The location of the &quot;msgmerge&quot; program, which is distributed with GNU gettext &lt;http://www.gnu.org/software/gettext/&gt;. Defaults to just &quot;msgmerge&quot; (or &quot;msgmerge.exe&quot; on Windows), which should work if it's in your path.</p>
<p><i>&quot;--encoding&quot;</i><i></i></p>
<p>The encoding to assume the Perl modules are encoded in. Defaults to &quot;UTF-8&quot;.</p>
<p><i>&quot;--pot-file&quot;</i><i></i></p>
<p>The name of the template file to use to merge the message catalogs. If not specified, &quot;$lang_dir/$textdomain.pot&quot; will be used if it exists. Otherwise, a temporary template file will be created by scanning the Perl sources.</p>
<p><i>&quot;--copyright-holder&quot;</i><i></i></p>
<p>Name of the application copyright holder. Defaults to the copyright holder defined in <i>dist.ini</i>. Used only to generate a temporary template file.</p>
<p><i>&quot;--bugs-email&quot;</i><i></i></p>
<p>Email address to which translation bug reports should be sent. Defaults to the email address of the first distribution author, if available. Used only to generate a temporary template file.</p>
<p><i>&quot;--backup&quot;</i><i></i></p>
<p>Back up each language file before merging it. The backup files will have the suffix <i>~</i>.</p> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>Contributor</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>Copyright and License</h2>
<p>This software is copyright (c) 2012-2017 by David E. Wheeler.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

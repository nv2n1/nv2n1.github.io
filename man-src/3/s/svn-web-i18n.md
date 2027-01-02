---
title: "SVN::Web::I18N(3)"
name: "svn-web-i18n"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-web-i18n/"
description: "SVN::Web::I18N – SVN::Web internationalisation class"
---

<p>SVN::Web::I18N – SVN::Web internationalisation class</p> <h2>SYNOPSIS</h2>
<pre><code>  use SVN::Web::I18N;                    # Nothing exported
  # Add a directory that contains .po and/or .mo files
  SVN::Web::I18N::add_directory('/path/to/directory');
  # Specify the current language
  SVN::Web::I18N::loc_lang('en');
  # Get a translated string
  my $xlated = SVN::Web::I18N::loc('(a string to translate)');</code></pre><h2>DESCRIPTION</h2>
<p>SVN::Web::I18N provides the interface through which SVN::Web is internationalised, and how different localisations are implemented.</p> <h2>SUBROUTINES</h2> <h3>SVN::Web::I18N::add_directory($path)</h3>
<p>Adds a new directory to the list of directories in which localisations will be found. Any <i>*.po</i> and <i>*.mo</i> files in this directory will automatically be scanned for localisations, and added to the language key given by the file's basename.</p>
<p>In case where two different directories both contain a localisation file that defines the same localisation key for the same language, the localisation key from the most recently added directory will be used.</p> <h3>SVN::Web::I18N::loc_lang($lang)</h3>
<p>Selects the language to use for subsequent calls to loc(). The $lang parameter should be a valid language name -- i.e., there must exist at least one <i>$lang</i><i>.po</i> file in one of the directories used in a call to SVN::Web::I18N::add_directory().</p> <h3>SVN::Web::I18N::loc($text)</h3>
<p>and</p> <h3>SVN::Web::I18N::loc($text, $param1, ...)</h3>
<p>Returns the localised form of $text according to the localisation selected by the most recent call to loc_lang().</p>
<p>If the localisation expects parameters to <i>fill in</i> the localisation result they should be passed as the second and subsequent arguments.</p>
<p>If $text does not have a defined localised form it is returned with the parameters interpolated in to it.</p> <h2>SEE ALSO</h2>
<p>Locale::Maketext, Locale::Maketext::Lexicon, SVN::Web</p> <h2>AUTHORS</h2>
<p>Nik Clayton &quot;&lt;nik@FreeBSD.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2007 by Nik Clayton &quot;&lt;nik@FreeBSD.org&gt;&quot;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>

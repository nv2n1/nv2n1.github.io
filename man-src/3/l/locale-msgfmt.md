---
title: "Locale::Msgfmt(3)"
name: "locale-msgfmt"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-msgfmt/"
description: "Locale::Msgfmt – Compile .po files to .mo files"
---

<p>Locale::Msgfmt – Compile .po files to .mo files</p> <h2>SYNOPSIS</h2>
<p>This module does the same thing as msgfmt from GNU gettext-tools, except this is pure Perl. The interface is best explained through examples:</p><pre><code>  use Locale::Msgfmt;
  # Compile po/fr.po into po/fr.mo
  msgfmt({in =&gt; "po/fr.po", out =&gt; "po/fr.mo"});
  
  # Compile po/fr.po into po/fr.mo and include fuzzy translations
  msgfmt({in =&gt; "po/fr.po", out =&gt; "po/fr.mo", fuzzy =&gt; 1});
  
  # Compile all the .po files in the po directory, and write the .mo
  # files to the po directory
  msgfmt("po/");
  
  # Compile all the .po files in the po directory, and write the .mo
  # files to the po directory, and include fuzzy translations
  msgfmt({in =&gt; "po/", fuzzy =&gt; 1});
  
  # Compile all the .po files in the po directory, and write the .mo
  # files to the output directory, creating the output directory if
  # it doesn't already exist
  msgfmt({in =&gt; "po/", out =&gt; "output/"});
  
  # Compile all the .po files in the po directory, and write the .mo
  # files to the output directory, and include fuzzy translations
  msgfmt({in =&gt; "po/", out =&gt; "output/", fuzzy =&gt; 1});
  
  # Compile po/fr.po into po/fr.mo
  msgfmt("po/fr.po");
  
  # Compile po/fr.po into po/fr.mo and include fuzzy translations
  msgfmt({in =&gt; "po/fr.po", fuzzy =&gt; 1});</code></pre><h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009 Ryan Niebur, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

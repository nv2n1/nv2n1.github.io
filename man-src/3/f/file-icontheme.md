---
title: "File::IconTheme(3)"
name: "file-icontheme"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-icontheme/"
description: "File::IconTheme – Find icon directories"
---

<p>File::IconTheme – Find icon directories</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>SYNOPSIS</h2>
<pre><code> use File::IconTheme qw(xdg_icon_theme_search_dirs);
 print join "\n", xdg_icon_theme_search_dirs;</code></pre><h2>DESCRIPTION</h2>
<p>This module can be used to find directories as specified by the Freedesktop.org Icon Theme Specification. Currently only a tiny (but most useful) part of the specification is implemented.</p>
<p>In case you want to <b>store</b> an icon theme, use the directory returned by:</p>

<pre> use File::BaseDir qw(data_dirs);
 print scalar data_dirs('icons');
</pre> <h2>FUNCTIONS</h2>
<p>Can be exported on request.</p> <h3>xdg_icon_theme_search_dirs</h3>
<pre> my @dirs = xdg_icon_theme_search_dir;
</pre>
<p>Returns a list of the base directories of icon themes.</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>$XDG_DATA_HOME, $XDG_DATA_DIRS</p> <h2>SEE ALSO</h2>
<p>&lt;http://standards.freedesktop.org/icon-theme-spec/&gt;</p> <h2>AUTHORS</h2>
<ul> <li>Jaap Karssenberg || Pardus [Larus] &lt;pardus@cpan.org&gt;</li> <li>Graham Ollis &lt;plicease@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2003-2021 by Jaap Karssenberg || Pardus [Larus] &lt;pardus@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

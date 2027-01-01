---
title: "Devel::Cover::Web(3)"
name: "devel-cover-web"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-cover-web/"
description: "Devel::Cover::Web – Files for JavaScript or CSS"
---

<p>Devel::Cover::Web – Files for JavaScript or CSS</p> <h2>VERSION</h2>
<p>version 1.52</p> <h2>SYNOPSIS</h2>
<pre><code> use Devel::Cover::Web "write_file";
 write_file $directory, $file;
 write_file $directory, "all";
 write_file $directory, "js";
 write_file $directory, "css";</code></pre><h2>DESCRIPTION</h2>
<p>This module allows JavaScript and CSS files to be written to a specified directory.</p> <h2>SUBROUTINES</h2> <h3>write_file($directory, $file)</h3>
<p>Output the specified file to the specified directory.</p> <h2>SEE ALSO</h2>
<pre> Devel::Cover::Report::Html_basic
 cpancover
</pre> <h2>LICENCE</h2>
<p>Copyright 2007-2026, Paul Johnson (paul@pjcj.net) except where otherwise noted.</p>
<p>This software is free. It is licensed under the same terms as Perl itself, except where otherwise noted.</p>
<p>The latest version of this software should be available from my homepage: https://pjcj.net</p>

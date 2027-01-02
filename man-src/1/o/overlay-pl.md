---
title: "overlay.pl(1)"
name: "overlay-pl"
section: "1"
letter: "o"
url: "/docs/linux/man/1-overlay-pl/"
description: "overlay.pl – overlay a couple of images, offsetting the hue in each"
---

<p>overlay.pl – overlay a couple of images, offsetting the hue in each</p> <h2>SYNOPSIS</h2>
<pre><code>overlay.pl [file1] [file2 [file3 ... ]]</code></pre><h2>OPTIONS</h2>
<p>--output - force output to go to some particular file (otherwise it's automatically derived from the input filenames)</p>
<p>--mode - specify a mode to use for compose. Valid modes are: clear src dst src-over dst-over src-in dst-in src-out dst-out src-atop dst-atop xor plus multiply screen overlay darken lighten color-dodge color-burn hard-light soft-light difference exclusion change-mask</p>
<p>For information on each mode, consult http://www.imagemagick.org/script/command-line-options.php#compose</p>

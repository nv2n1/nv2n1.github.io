---
title: "git-icdiff(1)"
name: "git-icdiff"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-icdiff/"
description: "icdiff – terminal side-by-side colorized word diff"
---

<p>icdiff – terminal side-by-side colorized word diff</p> <h2>SYNOPSIS</h2>
<pre><code>icdiff [options] left_file right_file</code></pre><h2>DESCRIPTION</h2>
<p>Show differences between files in a two column view.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--cols</b>=<i>COLS</i></dt> 
<dd>specify the width of the screen. Autodetection is Unix only</dd> 
<dt><b>--encoding</b>=<i>ENCODING</i></dt> 
<dd>specify the file encoding; defaults to utf8</dd> 
<dt><b>-E</b> MATCHER, <b>--exclude-lines</b>=<i>MATCHER</i></dt> 
<dd>Do not diff lines that match this regex. Not compatible with the 'line-numbers' option</dd> 
<dt><b>--head</b>=<i>HEAD</i></dt> 
<dd>consider only the first N lines of each file</dd> 
<dt><b>-H</b>, <b>--highlight</b></dt> 
<dd>color by changing the background color instead of the foreground color. Very fast, ugly, displays all changes</dd> 
<dt><b>-L</b> LABELS, <b>--label</b>=<i>LABELS</i></dt> 
<dd>override file labels with arbitrary tags. Use twice, one for each file. You may include the formatting strings '{path}' and '{basename}'</dd> 
<dt><b>-N</b>, <b>--line-numbers</b></dt> 
<dd>generate output with line numbers. Not compatible with the 'exclude-lines' option.</dd> 
<dt><b>--no-bold</b></dt> 
<dd>use non-bold colors; recommended for solarized</dd> 
<dt><b>--no-headers</b></dt> 
<dd>don't label the left and right sides with their file names</dd> 
<dt><b>--output-encoding</b>=<i>OUTPUT_ENCODING</i></dt> 
<dd>specify the output encoding; defaults to utf8</dd> 
<dt><b>-r</b>, <b>--recursive</b></dt> 
<dd>recursively compare subdirectories</dd> 
<dt><b>-s</b>, <b>--report-identical-files</b></dt> 
<dd>report when two files are the same</dd> 
<dt><b>--show-all-spaces</b></dt> 
<dd>color all non-matching whitespace including that which is not needed for drawing the eye to changes. Slow, ugly, displays all changes</dd> 
<dt><b>--show-no-spaces</b></dt> 
<dd>don't color whitespace-only changes</dd> 
<dt><b>--tabsize</b>=<i>TABSIZE</i></dt> 
<dd>tab stop spacing</dd> 
<dt><b>-t</b>, <b>--truncate</b></dt> 
<dd>truncate long lines instead of wrapping them</dd> 
<dt><b>-u</b>, <b>--patch</b></dt> 
<dd>generate patch. This is always true, and only exists for compatibility</dd> 
<dt><b>-U</b> NUM, <b>--unified</b>=<i>NUM</i>, <b>--numlines</b>=<i>NUM</i></dt> 
<dd>how many lines of context to print; can't be combined with <b>--whole-file</b></dd> 
<dt><b>-W</b>, <b>--whole-file</b></dt> 
<dd>show the whole file instead of just changed lines and context</dd> 
<dt><b>-P</b>, <b>--permissions</b></dt> 
<dd>compare the file permissions as well as the content of the file</dd> 
<dt><b>--strip-trailing-cr</b></dt> 
<dd>strip any trailing carriage return at the end of an input line</dd> 
<dt><b>--color-map</b>=<i>COLOR_MAP</i></dt> 
<dd>choose which colors are used for which items. Default is <b>--color-map=</b>'add:green_bold,change:yellow_bold,desc ription:blue,line-numbers:white,meta:magenta,permissio ns:yellow,separator:blue,subtract:red_bold'. You don't have to override all of them: '--colormap=separator:white,description:cyan</dd> 
<dt><b>--is-git-diff</b></dt> 
<dd>Show the real file name when displaying git-diff result</dd> 
<dt><b>-x</b> PAT, <b>--exclude</b>=<i>PAT</i></dt> 
<dd>exclude files that match PAT</dd>
</dl>

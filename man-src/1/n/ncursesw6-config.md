---

title: "ncursesw6-config(1)"
name: "ncursesw6-config"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ncursesw6-config/"
description: "ncursesw6-config – helper script for ncurses libraries"
---

<p> ncursesw6-config &#8211; helper script for ncurses libraries </p>
<h2>SYNOPSIS</h2>
<p> <code>ncursesw6-config</code> [<i>options</i>]</p>
<h2>DESCRIPTION</h2>
<p> This is a shell script which simplifies configuring applications against a particular set of ncurses libraries.</p>
<h2>OPTIONS</h2>
<dl>
<dt><code>--prefix</code></dt>
<dd> echos the package-prefix of ncurses</dd>
<dt><code>--exec-prefix</code></dt>
<dd> echos the executable-prefix of ncurses</dd>
<dt><code>--cflags</code></dt>
<dd> echos the C compiler flags needed to compile with ncurses</dd>
<dt><code>--libs</code></dt>
<dd> echos the libraries needed to link with ncurses</dd>
<dt><code>--version</code></dt>
<dd> echos the release+patchdate version of ncurses</dd>
<dt><code>--abi-version</code></dt>
<dd> echos the ABI version of ncurses</dd>
<dt><code>--mouse-version</code></dt>
<dd> echos the mouse-interface version of ncurses</dd>
<dt><code>--bindir</code></dt>
<dd> echos the directory containing ncurses programs</dd>
<dt><code>--datadir</code></dt>
<dd> echos the directory containing ncurses data</dd>
<dt><code>--includedir</code></dt>
<dd> echos the directory containing ncurses header files</dd>
<dt><code>--libdir</code></dt>
<dd> echos the directory containing ncurses libraries</dd>
<dt><code>--mandir</code></dt>
<dd> echos the directory containing ncurses manpages</dd>
<dt><code>--terminfo</code></dt>
<dd> echos the $TERMINFO terminfo database path, e.g.,</dd>
<dl>
<dd> /etc/terminfo</dd></dl>
<dt><code>--terminfo-dirs</code></dt>
<dd> echos the $TERMINFO_DIRS directory list, e.g.,</dd>
<dl>
<dd> /etc/terminfo:/lib/terminfo:/usr/share/terminfo</dd></dl>
<dt><code>--termpath</code></dt>
<dd> echos the $TERMPATH termcap list, if support for termcap is configured.</dd>
<dt><code>--help</code></dt>
<dd> prints this message</dd></dl>
<h2>SEE ALSO</h2>
<p> <code>ncurses</code>(3NCURSES) </p>
<p> This describes <code>ncurses</code> version 6.3 (patch 20211021). </p>

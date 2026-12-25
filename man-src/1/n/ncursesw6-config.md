---

title: "ncursesw6-config(1)"
name: "ncursesw6-config"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ncursesw6-config/"
description: "ncursesw6-config – configuration helper for ncurses libraries"
---

<p><b>ncursesw6-config</b> - configuration helper for <i>ncurses</i> libraries</p> <h2>SYNOPSIS</h2>
<p>ncursesw6-config option ...</p><p>ncursesw6-config --version</p><p>ncursesw6-config --help</p><h2>DESCRIPTION</h2>
<p>This program development aid simplifies the process of configuring applications against a particular set of <i>ncurses</i> libraries.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--prefix</b></dt> 
<dd>reports the package prefix of <i>ncurses</i>.</dd> 
<dt><b>--exec-prefix</b></dt> 
<dd>reports the executable prefix of <i>ncurses</i>.</dd> 
<dt><b>--cflags</b></dt> 
<dd>reports the C compiler flags needed to compile with <i>ncurses</i>.</dd> 
<dt><b>--libs</b></dt> 
<dd>reports the libraries needed to link with <i>ncurses</i>.</dd> 
<dt><b>--abi-version</b></dt> 
<dd>reports the ABI version of <i>ncurses</i>.</dd> 
<dt><b>--mouse-version</b></dt> 
<dd>reports the mouse-interface version of <i>ncurses</i>.</dd> 
<dt><b>--bindir</b></dt> 
<dd>reports the directory containing <i>ncurses</i> programs.</dd> 
<dt><b>--datadir</b></dt> 
<dd>reports the directory containing <i>ncurses</i> data.</dd> 
<dt><b>--includedir</b></dt> 
<dd>reports the directory containing <i>ncurses</i> header files.</dd> 
<dt><b>--libdir</b></dt> 
<dd>reports the directory containing <i>ncurses</i> libraries.</dd> 
<dt><b>--mandir</b></dt> 
<dd>reports the directory containing <i>ncurses</i> man pages.</dd> 
<dt><b>--terminfo</b></dt> 
<dd>reports the <i>TERMINFO</i> <i>terminfo</i> database path, for example <i>/etc/terminfo</i>.</dd> 
<dt><b>--terminfo-dirs</b></dt> 
<dd>reports the <i>TERMINFO_DIRS</i> supplemental search path for the <i>terminfo</i> database, for example <i>/etc/terminfo:/lib/terminfo:/usr/share/terminfo</i>.</dd> 
<dt><b>--termpath</b></dt> 
<dd>reports the <i>TERMPATH</i> supplemental search path for the <i>termcap</i> database, if support for <i>termcap</i> is configured.</dd>
</dl>
<p>The following options cause all others to be ignored.</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>issues a usage message and exits successfully.</dd> 
<dt><b>--version</b></dt> 
<dd>issues the release and patch date information of <i>ncurses</i> and exits successfully.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES)</p>

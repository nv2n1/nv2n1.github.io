---

title: "pinentry-curses(1)"
name: "pinentry-curses"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pinentry-curses/"
description: "pinentry-curses – PIN or pass-phrase entry dialog for GnuPG"
---

<p>pinentry-curses – PIN or pass-phrase entry dialog for GnuPG</p> <h2>SYNOPSIS</h2>
<pre><code>pinentry-curses [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p><b>pinentry-curses</b> is a program that allows for secure entry of PINs or pass phrases. That means it tries to take care that the entered information is not swapped to disk or temporarily stored anywhere. This functionality is particularly useful for entering pass phrases when using encryption software such as GnuPG or e-mail clients using the same. It uses an open protocol and is therefore not tied to particular software.</p>
<p><b>pinentry-curses</b> implements a PIN entry dialog using the curses tool kit, meaning that it is useful for users working in text mode without the X Window System. There are other flavors that implement PIN entry dialogs that use an X tool kit. If you have installed any of the latter programs then this program is not necessary because the X flavors automatically fall back to text mode if X is not active.</p>
<p><b>pinentry-curses</b> is typically used internally by <b>gpg-agent</b>. Users don't normally have a reason to call it directly.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print the program version and licensing information.</dd> 
<dt><b>--help</b></dt> 
<dd>Print a usage message summarizing the most useful command-line options.</dd> 
<dt><b>--debug</b>, <b>-d</b></dt> 
<dd>Turn on some debugging. Mostly useful for the maintainers. Note that this may reveal sensitive information like the entered pass phrase.</dd> 
<dt><b>--enhanced</b>, <b>-e</b></dt> 
<dd>Ask for timeouts and insurance, too. Note that this is currently not fully supported.</dd> 
<dt><b>--no-global-grab</b>, <b>-g</b></dt> 
<dd>Grab the keyboard only when the window is focused. Use this option if you are debugging software using <b>pinentry-curses</b>; otherwise you may not be able to to access your X session anymore (unless you have other means to connect to the machine to kill <b>pinentry-curses</b>).</dd> 
<dt><b>--parent-wid</b> <i>N</i></dt> 
<dd>Use window ID <i>N</i> as the parent window for positioning the window. Note, that this is not fully supported by all flavors of <b>pinentry</b>.</dd> 
<dt><b>--display</b> <i>STRING</i>, <b>--ttyname</b> <i>STRING</i>, <b>--ttytype</b> <i>STRING</i>, <b>--lc-ctype</b> <i>STRING</i>, <b>--lc-messages</b> <i>STRING</i></dt> 
<dd>These options are used to pass localization information to <b>pinentry-curses</b>. They are required because <b>pinentry-curses</b> is usually called by some background process which does not have any information on the locale and terminal to use. Assuan protocol options are an alternative way to pass these information.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pinentry-gtk-2</b>(1), <b>pinentry-qt</b>(1), <b>pinentry-fltk</b>(1), <b><a href="/docs/linux/man/1-pinentry-gnome3/">pinentry-gnome3</a></b>(1), <b>pinentry-tty</b>(1), <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1), <b><a href="/docs/linux/man/1-gpg-agent/">gpg-agent</a></b>(1)</p>
<p>The full documentation for <b>pinentry-curses</b> is maintained as a Texinfo manual. If the <b>pinentry-doc</b> package is installed, the command</p>
<div><b>info pinentry</b></div>
<p>should give you access to the complete manual.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Peter Eisentraut for the Debian project.</p>

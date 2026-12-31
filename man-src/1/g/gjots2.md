---

title: "gjots2(1)"
name: "gjots2"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gjots2/"
description: "gjots2 – A gnome-2/X11 jotter"
---

<p>gjots2 – A gnome-2/X11 jotter</p> <h2>SYNOPSIS</h2>
<pre><code>gjots2 [options] gjotsfile</code></pre><h2>DESCRIPTION</h2>
<p><b>gjots2</b> is a fairly simple jotter application for your desktop. It displays your data organised in a tree with each leaf being your text.</p>
<p>Getting data into <b>gjots2</b> is fairly easy - you can type it in, cut and paste text or use an editor to convert other text files to the simple <b>gjots2</b> format (see below for details). You can also convert an existing DOCBOOK file into <b>gjots2</b> format with <b><a href="/docs/linux/man/1-docbook2gjots/">docbook2gjots</a></b>(1).</p>
<p><b>gjots2</b> files can be simply converted into HTML using <b><a href="/docs/linux/man/1-gjots2html/">gjots2html</a></b>(1) or into DOCBOOK with <b><a href="/docs/linux/man/1-gjots2docbook/">gjots2docbook</a></b>(1)</p>
<p>Sensitive data can be encrypted by <b><a href="/docs/linux/man/1-ccrypt/">ccrypt</a></b>(1), <b>openssl</b>(1) or <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1) simply by saving with an appropriate file suffix and providing a password:</p>
 <dl> 
<dt><b>ccrypt</b></dt> 
<dd>.cpt</dd> 
<dt><b>openssl</b></dt> 
<dd>.ssl</dd> 
<dt><b>gpg</b></dt> 
<dd>.gpg</dd>
</dl> <p>Don't forget your passwords. Obviously, the appropriate encryption utility must have been installed.</p>
<p>Simple text formatting is provided with the usual cut &amp; paste operations and paragraph formatting (line wrapping) according to the line length set in <i>Settings-&gt;Preferences.</i> Lines are formatted by pressing the <i>Wrap</i> button or ^L. This requires the <b><a href="/docs/linux/man/1-fmt/">fmt</a></b>(1) command which is in the <i>coreutils</i> package in <b>fedora</b> and in the <i>sys-apps/textutils</i> directory on <b>Gentoo</b>.</p>
<p>An external editor (configured in <i>Settings-&gt;Preferences</i>) can be invoked by pressing the <b>Ext.Ed</b> button. <b>gjots2</b> is suspended while the editing is carried on.</p>
<p>File locking is implemented by a lockfile (<i>.#filename</i>) in the same directory as the file being edited. Multiple users can open the file readonly but only one user can open the file for writing. Since the locking is done with a lockfile even NFS-mounted files can be protected.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Prints help.</dd> 
<dt><b>-g</b>, <b>--geometry</b> <i>WIDTHxHEIGHT</i>[<i>+X+Y</i>]</dt> 
<dd>Initial window geometry for <b>gjots2.</b> Note that the X and Y components are presently ignored.</dd> 
<dt><b>-p</b>, <b>--purge-password</b></dt> 
<dd>When opening an encrypted file, <b>gjots</b> now remembers the password for subsequent writes. To restore the old behaviour where <b>gjots</b> purged the password, use this option.</dd> 
<dt><b>-r</b>, <b>--readonly</b></dt> 
<dd>Opens the gjotsfile in readonly mode (with no locking and no ability to write)</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>debug to stdout</dd> 
<dt><b>-t</b>, <b>--trace</b></dt> 
<dd>trace lines as they execute</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the version and quit</dd>
</dl> <h2>FILES</h2>
<p><b>$HOME/.gjotsfile</b> The default data file</p>
<dl> 
<dt>`<b>dirname </b><i>filename</i>`<i>/.#</i>`<b>basename</b> <i>filename</i>`</dt> 
<dd>The lock file for the file called <i>filename</i>.</dd>
</dl> <h2>FILE FORMAT</h2>
<p><b>gjots2</b> uses a simple text file format with the addition of a hierarchy of items introduced by keywords. The keywords need to be at the start of line to be recognised. Only 3 keywords are presently used:</p>
<dl> 
<dt><b>\NewEntry</b></dt> 
<dd>Starts a new entry</dd> 
<dt><b>\NewFolder</b></dt> 
<dd>Promotes the current item to a folder</dd> 
<dt><b>\EndFolder</b></dt> 
<dd>Ends a folder</dd>
</dl>
<p>The first line in every entry is used as the 'title' for the tree.</p>
<p>In a future release the <b>\Option</b> keyword may be added.</p> <h2>EXAMPLE</h2>
<pre>\NewEntry 
title1
this is the stuff that goes into title1
\NewFolder
\NewEntry 
title3
title 3's stuff
\EndFolder</pre> <h2>AUTHOR</h2>
<p>Written by Bob Hepple &lt;bhepple@freeshell.org&gt;</p>
<p>http://bhepple.freeshell.org/gjots</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002-2011 Robert Hepple <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gjots2html/">gjots2html</a></b>(1), <b><a href="/docs/linux/man/1-gjots2docbook/">gjots2docbook</a></b>(1), <b><a href="/docs/linux/man/1-docbook2gjots/">docbook2gjots</a></b>(1).</p>
<p>Also, see the <b><a href="/docs/linux/man/1-gjots2/">gjots2</a></b>(1) README, probably as something like:</p>
 <pre>gjots /usr/share/doc/gjots-0.8/gjots2.gjots
</pre> <pre>or</pre>
 <pre>netscape /usr/share/doc/gjots-0.8/gjots2.html
</pre>

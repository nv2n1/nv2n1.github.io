---
title: "mk_modmap(8)"
name: "mk_modmap"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mk_modmap/"
description: "mk_modmap – translate a Linux keytable file into an xmodmap file"
---

<p>mk_modmap – translate a Linux keytable file into an xmodmap file</p>
 <h2>SYNOPSIS</h2>
<pre><code>mk_modmap [ -v ] keymap_file</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mk_modmap</b> command tries to translate a Linux console keytable file into a file that can be parsed by xmodmap, and used within X. It outputs the results to standard out.</p>
<p>If the <b>-v</b> flag is used, verbose output is given.</p>
<p>It requires the X header files to be installed. (In Debian, these are in the &quot;xlibs-dev&quot; package).</p> <h2>NOTES</h2>
<p>Since XFree version 2.1, X initialises its keymap using the Linux keymap, so xmodmap will often be superfluous.</p>
 <h2>AUTHORS</h2>
<p>Kjetil T. Homme &lt;kjetilho@ifi.uio.no&gt; <br/> Pablo Saratxaga &lt;pablo@mandrakesoft.com&gt; <br/> Manpage by Alastair McKinstry, &lt;mckinstry@computer.org&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dumpkeys/">dumpkeys</a></b>(1), <b><a href="/docs/linux/man/5-keymaps/">keymaps</a></b>(5), <b><a href="/docs/linux/man/1-xmodmap/">xmodmap</a></b>(1)</p>

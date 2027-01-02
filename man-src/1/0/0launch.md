---
title: "0launch(1)"
name: "0launch"
section: "1"
letter: "0"
url: "/docs/linux/man/1-0launch/"
description: "0launch – download and run programs by URL"
---

<p>0launch – download and run programs by URL</p>
 <h2>SYNOPSIS</h2>
<pre><code>0launch [OPTION]... PROGRAM [ARG]...</code></pre><h2>DESCRIPTION</h2>
<p>0launch runs the given program. PROGRAM is either a URL in the form `http://site/program.xml' or a local path name like `/path/to/program.xml'.</p>

<p>If the program is not already on your computer, 0launch downloads information about which versions are available, and lets you choose one to download. It will also (automatically) do the same for any libraries the program needs.</p>

<p>Note that much of the functionality that was originally in 0launch has now moved to 0install(1).</p>
<p><b>0launch PROGRAM ARGS</b></p>

<p>is roughly equivalent to</p>
<p><b>0install run PROGRAM ARGS</b></p>
<p>See the 0install(1) man-page for more information.</p>
 <h2>EXAMPLES</h2>
<p>When a program is available using 0launch, it will have an associated URL. To run the program, simply invoke 0launch with this as an argument:</p>
<p><b>0launch http://rox.sourceforge.net/2005/interfaces/Edit</b></p>

<p>The first time you do this, details about the program are downloaded and cached, and you will be prompted to confirm the versions to use. In future, the program will run directly from the cache without confirmation.</p>

<p>To check for new versions:</p>
<p><b>0launch --refresh http://rox.sourceforge.net/2005/interfaces/Edit</b></p>

<p>To avoid having to keep typing the full URI, use the `0install add' command to create shortcuts to run your programs.</p>
 <h2>COMMAND-LINE OPTIONS</h2>
<dl> 
<dt>0launch takes the same options as &quot;0install run&quot;.</dt> 

</dl> <h2>DEBUGGING TIPS</h2>
<p>To debug 0launch itself, use the --verbose and --console options. For example:</p>
<p><b>$ 0launch -vvc http://myprog</b></p>

<p>To trace or debug programs run by 0launch, use the --wrapper option. For example, to run <b>myprog --help</b>, displaying all calls to <a href="/docs/linux/man/2-open/">open</a>(2):</p>
<p><b>$ 0launch --wrapper=&quot;strace -e open&quot; http://myprog --help</b></p>
<p>If your program is interpreted (e.g. a Python program), and you wish to debug the interpreter running it, you can do it like this:</p>
<p><b>$ 0launch --wrapper=&quot;gdb --args python&quot; http://myprog --help</b></p>
 <h2>FILES</h2>
<p>Configuration files (see freedesktop.org basedir spec):</p>

<dl> 
<dt>~/.config/0install.net/injector/global</dt> 
<dd>Global configuration settings.  </dd> 
<dt>~/.config/0install.net/injector/trustdb.xml</dt> 
<dd>List of trusted keys.  </dd> 
<dt>~/.config/0install.net/injector/interfaces</dt> 
<dd>Per-interface settings, and extra feeds.  </dd>
</dl>
<p>Cached data (can be re-downloaded if lost):</p>

<dl> 
<dt>~/.cache/0install.net/interfaces</dt> 
<dd>Downloaded cached feed files.  </dd> 
<dt>~/.cache/0install.net/implementations</dt> 
<dd>Downloaded cached implementations, indexed by manifest digest.  </dd>
</dl>
<p>See the 0store(1) man page for more information.</p>
 <h2>LICENSE</h2>
<p>Copyright (C) 2011 Thomas Leonard.</p>

<p>You may redistribute copies of this program under the terms of the GNU Lesser General Public License.</p> <h2>BUGS</h2>
<p>Please report bugs to the developer mailing list:</p>
<p>http://0install.net/support.html</p>
 <h2>AUTHOR</h2>
<p>Zero Install was created by Thomas Leonard.</p>
 <h2>SEE ALSO</h2>
<p>0install(1), 0store(1)</p>
<p>The Zero Install web-site:</p>
<p><b>http://0install.net</b></p>

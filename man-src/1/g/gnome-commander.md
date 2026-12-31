---

title: "gnome-commander(1)"
name: "gnome-commander"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnome-commander/"
description: "gnome-commander – a GNOME file manager"
---

<p>gnome-commander – a GNOME file manager</p> <h2>SYNOPSIS</h2>
<pre><code>gnome-commander [-d STRING] [options] [gtk,gnome,bonobo options]</code></pre><h2>DESCRIPTION</h2>
<p><b>GNOME Commander</b> is a fast and powerful graphical filemanager for the GNOME desktop environment, it has a &quot;two-pane&quot; interface in the tradition of Norton and Midnight Commander.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version of program.</dd> 
<dt><b>-l, --start-left-dir=STRING</b></dt> 
<dd>Specify the start directory for the left pane</dd> 
<dt><b>-r, --start-right-dir=STRING</b></dt> 
<dd>Specify the start directory for the right pane</dd> 
<dt><b>  --config-dir=STRING</b></dt> 
<dd>Specify the directory for configuration files</dd> 
<dt><b>-d, --debug=STRING</b></dt> 
<dd>Specify debug flags to use. Debug output will be written to STDOUT. <br/> Possible flags: <br/> a: set all debug flags <br/> c: file and directory counting <br/> d: directory ref-counting <br/> f: file ref-counting <br/> g: run_command debugging <br/> i: imageloader <br/> k: directory pool <br/> l: directory listings <br/> m: connection debugging <br/> n: directory monitoring <br/> p: script monitoring <br/> s: SMB network browser <br/> t: metadata tags <br/> u: user actions debugging <br/> v: internal viewer <br/> w: widget_lookup <br/> x: xfer <br/> y: brief MIME based imageload <br/> z: detailed MIME based imageload</dd> 
<dt><b>[gtk,gnome,bonobo options]</b></dt> 
<dd>Standard gtk, gnome, bonobo options are supported. Use <b>--help</b> to see possible options.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>gnome-commander -d nvl</b></dt> 
<dd>Starts <b>GNOME Commander</b> with debugging of directory listings, internal viewer and directory monitoring facilities.</dd>
</dl> <h2>FOLDERS</h2>
<dl> 
<dt><b>~/.config/gnome-commander/scripts</b></dt> 
<dd>User specific scripts, used in the file popup menu.</dd> 
<dt><b>/usr/lib/gnome-commander/plugins</b></dt> 
<dd>System-wide plugins.</dd>
</dl> <h2>BUGS</h2>
<p>If you find any bugs, please report them (or better yet, fix them and send a patch). See the <b>GNOME Commander</b> home page for more information: <br/> https://gcmd.github.io/</p> <h2>AUTHOR</h2>
<p><b>GNOME Commander</b> was originally developed by Marcus Bjurman from 2001 till 2004. Assaf Gordon added the internal viewer code and other features. Piotr Eljasiak was the project manager from 2006 until 2012. Since 2013 till now, Uwe Scholz &lt;u.scholz83@gmx.de&gt; is the current project manager. <br/> Translations and other contributions where made by numerous people. See <br/> https://gitlab.gnome.org/GNOME/gnome-commander/-/graphs/master</p>
<p>The original manual page was written by Michael Vogt &lt;mvo@debian.org&gt;, for the Debian GNU/Linux system. Current manual page is maintained as the part of the <b>GNOME Commander</b> project.</p>

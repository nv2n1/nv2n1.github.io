---
title: "gtk2hsHookGenerator(1)"
name: "gtk2hshookgenerator"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gtk2hshookgenerator/"
description: "gtk2hsHookGenerator – Program to generate callback hook for Gtk signals"
---

<p>gtk2hsHookGenerator – Program to generate callback hook for Gtk signals</p>
 <h2>SYNOPSIS</h2>
<pre><code>gtk2hsHookGenerator [--template=template-file] --types=types-file [--import=import] --modname=moduleName &gt; outFile</code></pre><h2>DESCRIPTION</h2>
<p>This manual page briefly describes the <b>gtk2hsHookGenerator</b> command. It's a helper program necessary to build the Gtk2Hs suite of libraries.</p> <h2>OPTIONS</h2>
<p>The programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options are included below. For a complete description, see the other documentation.</p>
<p><b>gtk2hsHookGenerator</b> accepts the following options:</p>
<dl> 
<dt><b>--template=</b><i>template-file</i></dt> 
<dd>specify a path to the Signal.chs.template file</dd> 
<dt><b>--types=</b><i>types-file</i></dt> 
<dd>specify a path a gtkmarshal.list file</dd> 
<dt><b>--import=</b><i>import</i></dt> 
<dd>specify a module to be imported into the template file</dd> 
<dt><b>--modname=</b><i>moduleName</i></dt> 
<dd>the module name for <i>outFile</i>  </dd>
</dl> <h2>BUGS</h2>
<p>Please report bugs and feature requests in the Gtk2Hs trac</p>
<p><i>http://hackage.haskell.org/trac/gtk2hs/</i></p>
<p>or to the Gtk2Hs mailing list <i>gtk2hs-devel@lists.sourceforge.net</i></p>
 <h2>AUTHOR</h2>
<p>This page was addapted from the <b>gtk2hsC2hs</b>(1) manpage, by Marco Túlio Gontijo e Silva &lt;marcot@debian.org&gt; for the Debian GNU/Linux system (but may be used by others).</p>

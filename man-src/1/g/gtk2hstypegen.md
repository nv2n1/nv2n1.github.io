---
title: "gtk2hsTypeGen(1)"
name: "gtk2hstypegen"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gtk2hstypegen/"
description: "gtk2hsTypeGen – Program to generate Gtk's object hierarchy in Haskell"
---

<p>gtk2hsTypeGen – Program to generate Gtk's object hierarchy in Haskell</p>
 <h2>SYNOPSIS</h2>
<pre><code>gtk2hsTypeGen [--tag=tag ...] [--lib=lib] [--prefix=prefix] [--modname=modName] [--import=[*]importName ...] [--forward=[*]fwdName ...] [--destructor=destrName] [--hierarchy=hierName]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page briefly describes the <b>gtk2hsTypeGen</b> command. It's a helper program necessary to build the Gtk2Hs suite of libraries.</p> <h2>OPTIONS</h2>
<p>The programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options are included below. For a complete description, see the other documentation.</p>
<p><b>gtk2hsTypeGen</b> accepts the following options:</p>
<dl> 
<dt><b>--tag=</b><i>tag</i></dt> 
<dd>generate entries that have the tag <i>tag.</i> Specify `default' for types without tags</dd> 
<dt><b>--lib=</b><i>lib</i></dt> 
<dd>set the lib to use in the c2hs {#context #} declaration (the default is `gtk')</dd> 
<dt><b>--prefix=</b><i>prefix</i></dt> 
<dd>set the prefix to use in the c2hs {#context #} declaration (the default is `gtk')</dd> 
<dt><b>--modname=</b><i>modName</i></dt> 
<dd>specify module name if it does not match the file name, eg a hierarchical module name</dd> 
<dt><b>--import=&quot;[*]&quot;</b><i>importName</i></dt> 
<dd>additionally import this module without re-exporting it. Use an asterix as prefix if the import should be a .chs import statement, as well as exported from the generated module.</dd> 
<dt><b>--forward=&quot;[*]&quot;</b><i>fwdName</i></dt> 
<dd>specify a number of modules that are imported. Use an asterix as prefix if the import should be a .chs import statement, as well as exported from the generated module.</dd> 
<dt><b>--destructor=</b><i>destrName</i></dt> 
<dd>specify a non-standard C function pointer that is called to destroy the objects</dd> 
<dt><b>--hierarchy=</b><i>hierName</i></dt> 
<dd>the name of the file containing the hierarchy list, defaults to the built-in list  </dd>
</dl> <h2>BUGS</h2>
<p>Please report bugs and feature requests in the Gtk2Hs trac</p>
<p><i>http://hackage.haskell.org/trac/gtk2hs/</i></p>
<p>or to the Gtk2Hs mailing list <i>gtk2hs-devel@lists.sourceforge.net</i></p>
 <h2>AUTHOR</h2>
<p>This page was addapted from the <b>gtk2hsHookGenerator</b>(1) manpage, by Marco Túlio Gontijo e Silva &lt;marcot@debian.org&gt; for the Debian GNU/Linux system (but may be used by others).</p>

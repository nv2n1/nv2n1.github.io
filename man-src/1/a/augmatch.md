---
title: "augmatch(1)"
name: "augmatch"
section: "1"
letter: "a"
url: "/docs/linux/man/1-augmatch/"
description: "augmatch – inspect and match contents of configuration files"
---

<p>augmatch – inspect and match contents of configuration files</p> <h2>SYNOPSIS</h2>
<pre><code>augmatch [OPTIONS] FILE</code></pre><h2>DESCRIPTION</h2>
<p><b>augmatch</b> prints the tree that Augeas generates by parsing a configuration file, or only those parts of the tree that match a certain path expression. Parsing is controlled by lenses, many of which ship with Augeas. <b>augmatch</b> to select the correct lens for a given file automatically unless one is specified with the <b>--lens</b> option.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Print all tree nodes, even ones without an associated value. Without this flag, augmatch omits these nodes from the output as they are usually uninteresting.</dd> 
<dt><b>-e</b>, <b>--exact</b></dt> 
<dd>Only print the parts of the tree that exactly match the expression provided with <b>--match</b> and not any of the descendants of matching nodes.</dd> 
<dt><b>-I</b>, <b>--include</b>=<i>DIR</i></dt> 
<dd>Add DIR to the module loadpath. Can be given multiple times. The directories set here are searched before any directories specified in the AUGEAS_LENS_LIB environment variable, and before the default directories <i>/usr/share/augeas/lenses</i> and <i>/usr/share/augeas/lenses/dist</i>.</dd> 
<dt><b>-l</b>, <b>--lens</b>=<i>LENS</i></dt> 
<dd>Use LENS for the given file; without this option, <b>augmatch</b> tries to guess the lens for the file based on the file's name and path which only works for files in standard locations.</dd> 
<dt><b>-L</b>, <b>--print-lens</b></dt> 
<dd>Print the name of the lens that will be used with the given file and exit.</dd> 
<dt><b>-m</b>, <b>--match</b>=<i>EXPR</i></dt> 
<dd>Only print the parts of the tree that match the path expression EXPR. All nodes that match EXPR and their descendants will be printed. Use --exact to print only matching nodes but no descendants.</dd> 
<dt><b>-r</b>, <b>--root</b>=<i>ROOT</i></dt> 
<dd>Use directory ROOT as the root of the filesystem. Takes precedence over a root set with the AUGEAS_ROOT environment variable.</dd> 
<dt><b>-S</b>, <b>--nostdinc</b></dt> 
<dd>Do not search any of the default directories for lenses. When this option is set, only directories specified explicitly with <b>-I</b> or specified in <b>AUGEAS_LENS_LIB</b> will be searched for modules.</dd> 
<dt><b>-o</b>, <b>--only-value</b></dt> 
<dd>Print only the value and not the label or the path of nodes.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Do not print anything. Exit with zero status if a match was found</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>AUGEAS_ROOT</b></dt> 
<dd>The file system root, defaults to '/'. Can be overridden with the <b>-r</b> command line option</dd> 
<dt><b>AUGEAS_LENS_LIB</b></dt> 
<dd>Colon separated list of directories with lenses. Directories specified here are searched after any directories set with the <b>-I</b> command line option, but before the default directories <i>/usr/share/augeas/lenses</i> and <i>/usr/share/augeas/lenses/dist</i></dd>
</dl> <h2>EXAMPLES</h2>
<pre>  # print the tree for /etc/exports
  augmatch /etc/exports
  # show only the entry for a specific mount
  augmatch -m 'dir[&quot;/home&quot;]' /etc/exports
  # show all the clients to which we are exporting /home
  augmatch -eom 'dir[&quot;/home&quot;]/client' /etc/exports
</pre> <h2>EXIT STATUS</h2>
<p>The exit status is 0 when there was at least one match, 1 if there was no match, and 2 if an error occurred.</p> <h2>FILES</h2>
<p>Lenses and schema definitions in <i>/usr/share/augeas/lenses</i> and <i>/usr/share/augeas/lenses/dist</i></p> <h2>AUTHOR</h2>
<p>David Lutterkort &lt;lutter@watzmann.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007-2018 David Lutterkort</p>
<p>Augeas (and augmatch) are distributed under the GNU Lesser General Public License (LGPL)</p> <h2>SEE ALSO</h2>
<p><b>Augeas</b> project homepage &lt;http://www.augeas.net/&gt;</p>
<p><b>Augeas</b> path expressions &lt;https://github.com/hercules-team/augeas/wiki/Path-expressions&gt;</p>
<p>augprint</p>

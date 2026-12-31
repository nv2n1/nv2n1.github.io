---

title: "gsf-office-thumbnailer(1)"
name: "gsf-office-thumbnailer"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gsf-office-thumbnailer/"
description: "gsf-office-thumbnailer – office files thumbnailer for the GNOME desktop"
---

<p>gsf-office-thumbnailer – office files thumbnailer for the GNOME desktop</p>
 <h2>SYNOPSIS</h2>
<pre><code>gsf-office-thumbnailer [OPTIONS] infile outfile</code></pre><h2>DESCRIPTION</h2>
<p>This manual page briefly documents the <b>gsf-office-thumbnailer</b> command.</p>
<p><b>gsf-office-thumbnailer</b> is used internally by GNOME applications such as <b>nautilus</b> to generate thumbnails of several types of office application files. While it is possible to invoke it manually, it is usually invoked automatically by <b>nautilus</b>.</p>
 <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with single letter options starting with a single dash (`-') and longer options starting with two dashes (`--').</p>
 <h3>Main options</h3>
<dl> 
<dt><b>-i, --input=<i>filename</i></b></dt> 
<dd>Name of file for which to create a thumbnail</dd> 
<dt><b>-o, --output=<i>filename</i></b></dt> 
<dd>Name of the file in which to store the thumbnail</dd> 
<dt><b>-s, --size=<i>N</i></b></dt> 
<dd>Size of thumbnail in pixels; the thumbnail will be at most N*N pixels large.  </dd>
</dl> <h3>Help options</h3>
<dl> 
<dt><b>-?, --help</b></dt> 
<dd>Display a brief usage message   </dd>
</dl> <h2>LICENSE</h2>
<p><b>gsf-office-thumbnailer</b> is licensed under the terms of version 2.1 of the GNU Lesser General Public License (LGPL) as published by the Free Software Foundation. For information on this license look at the source code that came with the software or see the GNU project page ⟨URL: http://www.gnu.org/ ⟩.</p>
 <h2>AUTHOR</h2>
<p><b>gsf-office-thumbnailer</b>'s primary author is Federico Mena-Quintero &lt;federico@novell.com&gt;.</p>
<p>The initial version of this manpage was written by J.H.M. Dassen (Ray) &lt;jdassen@debian.org&gt;.</p>

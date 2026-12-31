---

title: "gtscompare(1)"
name: "gtscompare"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gtscompare/"
description: "gtscompare – compare two GTS files."
---

<p>gtscompare – compare two GTS files.</p>
 <h2>SYNOPSIS</h2>
<pre><code>gtscompare [OPTIONS] FILE1 FILE2 DELTA</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>gtscompare</b> command.</p>
<p><i>DELTA</i> is the sampling length expressed as a fraction of the bounding box diagonal of the second surface.</p>
 <h2>OPTIONS</h2>
<p>This program follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-s</b>, <b>--symmetric</b></dt> 
<dd>Symmetric statistics.</dd> 
<dt><b>-i</b>, <b>--image</b></dt> 
<dd>Output visualisation mesh.</dd> 
<dt><b>-c </b><i>FILE, </i><b>--cmap=</b><i>FILE</i></dt> 
<dd>Load <i>FILE</i> as colormap.</dd> 
<dt><b>-m </b><i>VAL, </i><b>--min=</b><i>VAL</i></dt> 
<dd>Use <i>VAL</i> as minimum scaling value.</dd> 
<dt><b>-M </b><i>VAL, </i><b>--max=</b><i>VAL</i></dt> 
<dd>Use <i>VAL</i> as maximum scaling value.</dd> 
<dt><b>-r</b>, <b>--reverse</b></dt> 
<dd>Reverse colormap.</dd> 
<dt><b>-l</b>, <b>--log</b></dt> 
<dd>Use log scale.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help and exit.  </dd>
</dl> <h2>AUTHOR</h2>
<p>gtscompare was written by Stephane Popinet &lt;popinet@users.sourceforge.net&gt;.</p>
<p>This manual page was written by Ruben Molina &lt;rmolina@udea.edu.co&gt;, for the Debian project (but may be used by others).</p>

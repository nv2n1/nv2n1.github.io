---

title: "gtscheck(1)"
name: "gtscheck"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gtscheck/"
description: "gtscheck – checks that a surface defines a closed, orientable non self-intersecting manifold."
---

<p>gtscheck – checks that a surface defines a closed, orientable non self-intersecting manifold.</p>
 <h2>SYNOPSIS</h2>
<pre><code>gtscheck [OPTION] &lt; FILE</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>gtscheck</b> command.</p>
 <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print statistics about the surface.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help and exit.  </dd>
</dl> <h2>EXIT STATUS</h2>
<p>The return status reflects the error encountered: <b>0</b> none <b>1</b> the input file is not a valid GTS file <b>2</b> the surface is not an orientable manifold <b>3</b> the surface is an orientable manifold but is self-intersecting</p>
 <h2>AUTHOR</h2>
<p>gtscheck was written by Stephane Popinet &lt;popinet@users.sourceforge.net&gt;.</p>
<p>This manual page was written by Ruben Molina &lt;rmolina@udea.edu.co&gt;, for the Debian project (but may be used by others).</p>

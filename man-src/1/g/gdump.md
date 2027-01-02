---
title: "gdump(1)"
name: "gdump"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdump/"
description: "gdump – dumps the contents of a source graph as a source code"
---

<p><b>gdump </b>- dumps the contents of a source graph as a source code <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>gdump [options] [igfile] [ocfile]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gdump</b> program allows one to create a source code equivalent to the loading of a centralized source graph. The contents of the source graph are represented as data arrays which are assembled by calling the SCOTCH_graphBuild routine of the libScotch library.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-b</b>?<i>base</i></b></dt> 
<dd>Set the <i>base</i> value of the graph described by the source code.</dd> 
<dt><b><b>-h</b></b></dt> 
<dd>Display some help.</dd> 
<dt><b><b>-p</b>?<i>prefix</i></b></dt> 
<dd>Set the <i>prefix</i> to add to to all array names and to the graph buiding function name.</dd> 
<dt><b><b>-s</b>?<i>suffix</i></b></dt> 
<dd>Set the <i>suffix</i> to add to to all array names and to the graph buiding function name.</dd> 
<dt><b><b>-V</b></b></dt> 
<dd>Display program version and copyright.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Create a soure C file 'brol.c' that corresponds to graph 'brol.grf', with identifier and creation function name <i>suffix</i> '_brol'.</p>

<pre>    $ gdump -s_brol brol.grf brol.c
</pre> <h2>SEE ALSO</h2>
<p><b>gtst</b>(1).</p>
<p>Scotch user's manual.</p> <h2>AUTHOR</h2>
<p>Francois Pellegrini &lt;francois.pellegrini@labri.fr&gt;</p>

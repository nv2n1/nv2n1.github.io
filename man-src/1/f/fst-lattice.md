---
title: "fst-lattice(1)"
name: "fst-lattice"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fst-lattice/"
description: "fst-lattice – analyzes the input printing a transducer rather than a set of strings"
---

<p>fst-lattice – analyzes the input printing a transducer rather than a set of strings</p> <h2>SYNOPSIS</h2>
<pre><code>fst-lattice file1 [ file [ file ] ]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>print usage information.</dd> 
<dt><b>-q</b></dt> 
<dd>quiet mode</dd> 
<dt><b>-a</b></dt> 
<dd>print the analysis characters only (and not the surface characters).debugging mode</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>fst-lattice</i> reads a transducer from the first argument file, composes it with each line of the input file and prints the resulting transducers.</p>
<dl> 
<dt>This program is useful to print the set of possible analyses compactly</dt> 
<dd>in the form of a transducer/automaton.</dd>
</dl> <h2>BUGS</h2>
<p>No bugs are known so far.</p> <h2>SEE ALSO</h2>
<p>fst-infl, fst-compiler</p> <h2>AUTHOR</h2>
<p>Helmut Schmid, Institute for Computational Linguistics, University of Stuttgart, Email: schmid@ims.uni-stuttgart.de, This software is available under the GNU Public License.</p>

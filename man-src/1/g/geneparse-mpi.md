---
title: "geneparse-mpi(1)"
name: "geneparse-mpi"
section: "1"
letter: "g"
url: "/docs/linux/man/1-geneparse-mpi/"
description: "geneparse – sequence file loader frontend"
---

<p>geneparse – sequence file loader frontend</p> <h2>SYNAPSE</h2>
<p>geneparse [options...] [input] [input2 ...] #read input and write to stdout</p> <h2>DESCRIPTION</h2>
<p>Reads a sequence file and writes it somewhere (by default to stdout).</p>
<p>A specific range within an input file can be specified by file[start,stop]. The square brackets can be interchanged for any of {[()]}, (eg. &quot;genome.fa[3000,4000]&quot; or &quot;genome.fa{3000~4000}&quot;). Be aware that all of those might be parsed by your shell. Also any non-word character can be used to separate the numbers.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--repeatmask|-r</dt> 
<dd>use soft-repeatmasked sequences (ie: replace lowercase bases with N's).</dd> 
<dt>--upper|--unmask|-U</dt> 
<dd> <pre> uppercase all bases.
    </pre> </dd> 
<dt>--length|-l</dt> 
<dd>just print the length and exit</dd> 
<dt>--clean|-c</dt> 
<dd>don't append a new line when finished</dd> 
<dt>--version|-V</dt> 
<dd>prints the program version</dd> 
<dt>--help|-h</dt> 
<dd>prints a help message</dd> 
<dt>--output|-o</dt> 
<dd>send output to a file (otherwise use stdout). --output implies --clean.</dd> 
<dt>--quiet|-q</dt> 
<dd>silence all warnings</dd> 
<dt>--verbose|-v</dt> 
<dd>prints lots of extra details</dd>
</dl> <h2>LICENSE</h2>
<p>GNU General Public License, version 3 (GPLv3)</p> <h2>AVAILABILITY</h2>
<p>&lt;http://murasaki.sourceforge.net&gt;</p> <h2>AUTHOR</h2>
<p>Kris Popendorf &lt;krisp@dna.bio.keio.ac.jp&gt;</p> <h2>SEE ALSO</h2>
<p><i>murasaki</i>(1), <i>geneparse</i>(1)</p>

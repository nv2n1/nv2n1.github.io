---
title: "cif2xyz(1)"
name: "cif2xyz"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif2xyz/"
description: "cif2xyz – read CIF files and print atom coordinates in XYZ format. The default output format is as described in https://en.wikipedia.org/wiki/XYZ_file_format."
---

<p>cif2xyz – read CIF files and print atom coordinates in XYZ format. The default output format is as described in https://en.wikipedia.org/wiki/XYZ_file_format.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif2xyz --options input.cif</code></pre><h2>DESCRIPTION</h2>
<p>Read CIF files and print atom coordinates in XYZ format. The default output format is as described in https://en.wikipedia.org/wiki/XYZ_file_format.</p>
 <h2>OPTIONS</h2>
<p>-f, --float-format &quot;%21.14e&quot; <br/> Specify format for floating point output. <br/> For Perl, a usual &quot;printf&quot; format can be given.</p>

<p>-H, --human-readable <br/> Use format &quot;%15.6f&quot; for better human readability.</p>
<p>-M, --machine-readable <br/> Use format &quot;%21.14e&quot; to maintain precision. Default.</p>

<p>--print-radii <br/> Append covalent radii to the atom coordinates.</p>
<p>--no-print-radii, --dont-print-radii, --xyz-only <br/> Print only Cartesian XYZ coordinates for input atoms. <br/> Default.</p>

<p>--add-xyz-header <br/> Add the total number of atoms on the first line of <br/> the output, followed by an empty line. Default.</p>
<p>--no-add-xyz-header,</p>
<p>--do-not-add-xyz-header,</p>
<p>--dont-add-xyz-header <br/> Do not add the total number of atoms on the first line.</p>

<p>--print-lattice <br/> Print LATTICE: keyword with the a, b, c lattice vectors <br/> in the same orthogonal frame as the coordinates. Default.</p>
<p>--no-print-lattice,</p>
<p>--no-lattice,</p>
<p>--do-not-print-lattice,</p>
<p>--dont-print-lattice, <br/> Do not print lattice information in the comment line.</p>

<p>--print-datablock-name</p>
<p>--print-formula-sum</p>
<p>--print-chemical-name <br/> These options, and their corresponding negated <br/> counterparts, control whether the corresponding data <br/> item should be printed in the comment line.</p>
<p>--no-print-datablock-name, --do-not-print-datablock-name,</p>
<p>--dont-print-datablock-name, --do-not-print-chemical-name,</p>
<p>--no-print-chemical-name, --dont-print-chemical-name,</p>
<p>--no-print-formula-sum, --do-not-print-formula-sum,</p>
<p>--dont-print-formula-sum, --no-datablock-name,</p>
<p>--no-chemical-name, --no-formula-sum <br/> Switch off the corresponding print options.</p>

<p>--use-perl-parser <br/> Use Perl parser to parse CIF files.</p>
<p>--use-c-parser <br/> Use C parser to parse CIF files. Default.</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif2xyz bugs using e-mail: cod-bugs@ibt.lt</p>

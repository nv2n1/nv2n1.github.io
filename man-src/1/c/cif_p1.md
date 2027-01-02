---
title: "cif_p1(1)"
name: "cif_p1"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_p1/"
description: "cif_p1 – expand atoms in CIF to the P1 space group, preserving molecules (i.e. outputting atoms that are bonded at bond distances from each other)."
---

<p>cif_p1 – expand atoms in CIF to the P1 space group, preserving molecules (i.e. outputting atoms that are bonded at bond distances from each other).</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_p1 --options input1.cif input*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Expand atoms in CIF to the P1 space group, preserving molecules (i.e. outputting atoms that are bonded at bond distances from each other).</p>
 <h2>OPTIONS</h2>
<p>--always-continue <br/> Continue processing and return successful return status <br/> even if errors are diagnosed.</p>
<p>-c-, --always-die <br/> Stop and return error status if errors are diagnosed.</p>

<p>-1, --one-datablock-output <br/> Output all molecules and all alternative conformations <br/> to a single output data block.</p>

<p>-1-, --multiple-datablocks-output <br/> Separate each molecule and each example of an alternative <br/> conformation into a separate data block.</p>

<p>-c, --covalent-sensitivity <br/> Set a new covalent sensitivity value (default: 0.35).</p>

<p>--simplify-formula <br/> Simplify chemical formula and output not the whole <br/> P1 cell but only a minimal stoichiometric set of <br/> molecules. Should have the same result as <br/> 'cif_molecule --preserve-stoichiometry'.</p>

<p>--dont-simplify-formula, --no-simplify-formula <br/> Do not simplify formula, output the whole P1 cell (default).</p>

<p>--exclude-zero-occupancies <br/> Do not use atoms with 0 occupancies in calculations <br/> (default).</p>

<p>--dump-atoms <br/> Dump atoms (including symmetry-equivalent) in CIF <br/> format, for inspection with some graphics program.</p>

<p>--dont-dump-atoms, --no-dump-atoms <br/> Do not dump atoms (default).</p>

<p>-i, --ignore-bumps <br/> Detect and warn about close atom &quot;bumps&quot; but do not <br/> stop processing.</p>

<p>--dont-ignore-bumps, --no-ignore-bumps <br/> Stop processing immediately if bumps are detected (default).</p>

<p>--bump-distance-factor 0.75 <br/> A fraction of covalent bond radii sum used to determine <br/> when atoms are too close and are considered a bump.</p>

<p>--max-polymer-span 4 <br/> A span, in +/- unit cells, in which polymeric molecules <br/> (repeating units) will be constructed.</p>

<p>--max-polymer-atoms 100 <br/> A maximum allowed count of polymer example atoms: more <br/> than this amount of symmetry (translational) equivalent <br/> atoms, for each AU atom, will not be written to the output <br/> file:</p>
<p> <br/> Using --max-polymer-span=0 --max-polymer-atoms=1 <br/> essentially switches off the polymer detection.</p>

<p>--split-disorder-groups, --dont-merge-disorder-groups <br/> Put examples of disorder group conformations into <br/> separate data blocks (default).</p>

<p>--merge-disorder-groups, --dont-split-disorder-groups <br/> Put all disorder groups into one data block.</p>

<p>--use-perl-parser <br/> Use development CIF parser written in Perl.</p>
<p>--use-c-parser <br/> Use faster C/Yacc CIF parser (default).</p>

<p>--debug <br/> Print some human-readable debug output.</p>
<p>--no-debug <br/> Suppress any debug output (default).</p>

<p>--format &quot;%8.6f&quot; <br/> Use the specified format for output coordinate printout.</p>

<p>--audit <br/> Print audit information to the generated CIF file (default).</p>
<p>--no-audit <br/> Do not print audit information to the generated CIF file.</p>

<p>--continue-on-errors <br/> Do not terminate script if errors such as unrecognised <br/> atoms are encountered; the output may be incorrect and <br/> missing some atoms if this option is used!</p>
<p>--die-on-errors, --dont-continue-on-errors,</p>
<p>--no-continue-on-errors <br/> Terminate script immediately if errors are raised (default).</p>
<p>--continue-on-warnings <br/> Do not terminate script if warnings are raised (default).</p>
<p>--die-on-warnings <br/> Terminate script immediately if warnings are raised.</p>
<p>--continue-on-notes <br/> Do not terminate script if notes are raised (default).</p>
<p>--die-on-notes <br/> Terminate script immediately if notes are raised.</p>

<p>--verbose <br/> Print warning messages in long format.</p>
<p>--no-verbose <br/> Print warning messages in concise format (default).</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_p1 bugs using e-mail: cod-bugs@ibt.lt</p>

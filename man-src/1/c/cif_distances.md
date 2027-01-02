---
title: "cif_distances(1)"
name: "cif_distances"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_distances/"
description: "cif_distances – calculate minimal distance between atoms read from a CIF file."
---

<p>cif_distances – calculate minimal distance between atoms read from a CIF file.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_distances --options input1.cif input*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Calculate minimal distance between atoms read from a CIF file.</p>
 <h2>OPTIONS</h2>
<p>-P, --pairwise-distance <br/> Set pairwise distance output format (default).</p>
<p>-M, --distance-matrix <br/> Set distance matrix output format.</p>

<p>--format &quot;%8.6f&quot; <br/> Use the specified format for distance matrix <br/> and pairwise printout format (default: &quot;%-11.3f&quot; <br/> for matrix, &quot;%-6.3f&quot; for pairwise).</p>

<p>-l, --matrix-line-length &quot;80&quot; <br/> Maximum length of an output line in distance <br/> matrix format (default: 80).</p>

<p>-F, --add-filename <br/> Add a filename field at the end of pairwise <br/> distance format lines.</p>
<p>--no-add-filename, --do-not-add-filename <br/> Do not add a filename field at the end of <br/> pairwise distance format lines (default).</p>

<p>--process-disordered-structures,</p>
<p>--include-disordered-structures <br/> Force processing of disordered structures (default).</p>
<p>--no-process-disordered-structures,</p>
<p>--exclude-disordered-structures,</p>
<p>--skip-disordered-structures <br/> Skip disordered structures.</p>

<p>--process-duplicate-structures,</p>
<p>--include-duplicate-structures, <br/> Force processing of structures, that are flagged <br/> as duplicates with '_cod_duplicate_entry' or <br/> '_[local]_cod_duplicate_entry' tags.</p>
<p>--no-process-duplicate-structures,</p>
<p>--exclude-duplicate-structures,</p>
<p>--skip-duplicate-structures <br/> Skip duplicate structures (default).</p>

<p>--include-null-distances <br/> Include entries of null distance relationship between <br/> atoms from different disorder groups of the same <br/> disorder assembly in pairwise distances output format.</p>
<p>--no-null-distances, --exclude-null-distances <br/> Exclude entries of null distance relationship between <br/> atoms from different disorder groups of the same <br/> disorder assembly in pairwise distances output format <br/> (default).</p>

<p>--include-self-distances <br/> Include entries of distances between symmetry-related <br/> instances of the same atom (default).</p>
<p>--no-self-distances, --exclude-self-distances <br/> Exclude entries of distances between symmetry-related <br/> instances of the same atom.</p>

<p>-U, --include-unknown-types <br/> Include entries containing atoms of undetermined <br/> chemical type. Atom type will be marked as 'UN'.</p>
<p>--no-unknown-types, --exclude-unknown-types <br/> Exclude entries containing atoms of undetermined <br/> chemical type (default).</p>

<p>--uniquify-atoms <br/> Make atom labels unique (default).</p>
<p>--no-uniquify-atoms <br/> Do not make atom labels unique.</p>

<p>--use-perl-parser <br/> Use Perl parser to parse CIF files.</p>
<p>--use-c-parser <br/> Use C parser to parse CIF files (default).</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_distances bugs using e-mail: cod-bugs@ibt.lt</p>

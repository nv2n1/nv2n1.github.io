---
title: "cif_mark_disorder(1)"
name: "cif_mark_disorder"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_mark_disorder/"
description: "cif_mark_disorder – mark disorder in CIF files judging by distance and occupancy."
---

<p>cif_mark_disorder – mark disorder in CIF files judging by distance and occupancy.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_mark_disorder --options input1.cif input*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Mark disorder in CIF files judging by distance and occupancy.</p>
 <h2>OPTIONS</h2>
<p>-d, --distance-sensitivity 0.000001 <br/> Specify maximum distance between two atoms that should <br/> be perceived as belonging to the same atom site. <br/> Default: 0.000001.</p>

<p>--occupancy-sensitivity 0.01 <br/> Set maximum deviation for the sum of occupancies of <br/> the atoms from the same atom site from 1. <br/> Default: 0.01.</p>

<p>-h, --add-cif-header <br/> Comments from the beginning of this file will be <br/> prepended to the output.</p>

<p>--exclude-zero-occupancies <br/> Ignore atoms with an occupancy of 0 in the calculations. <br/> Default.</p>
<p>--no-exclude-zero-occupancies,</p>
<p>--dont-exclude-zero-occupancies <br/> Use atoms with an occupancy of 0 in the calculations.</p>

<p>--ignore-occupancies <br/> Do not require occupancies of atoms in the same <br/> atom site to sum up to 1.</p>
<p>--no-ignore-occupancies,</p>
<p>--dont-ignore-occupancies <br/> Require occupancies of atoms in the same atom site <br/> to sum up to 1 to be recognised as a disordered site. <br/> Default.</p>

<p>--reconstruct-symmetry <br/> Reconstruct crystal symmetry before searching for <br/> possible unmarked disorder.</p>
<p>--no-reconstruct-symmetry,</p>
<p>--dont-reconstruct-symmetry <br/> Do not reconstruct symmetry, act on asymmetric unit <br/> cell only. Default.</p>

<p>--output-dot-assemblies <br/> Use dot ('.') assembly names. With this option on, <br/> already existing dot assemblies in the input CIF <br/> will be preserved. If no assemblies have existed in <br/> the input file, but the script found a single new <br/> assembly, it will be named '.'.</p>
<p>--no-output-dot-assemblies,</p>
<p>--dont-output-dot-assemblies <br/> Rename dot ('.') assemblies in the input and do not <br/> name new assemblies '.'. Default.</p>

<p>--report-marked-disorders <br/> Print each of the marked disorder assemblies to <br/> stderr, listing atom labels. Default.</p>
<p>--no-report-marked-disorders,</p>
<p>--dont-report-marked-disorders <br/> Do not print marked disorder assemblies to stderr.</p>

<p>--add-depositor-comments <br/> Append reports about newly marked disorder assemblies <br/> together with the signature of this script to the <br/> '_cod_depositor_comments' value. Default.</p>
<p>--no-add-depositor-comments,</p>
<p>--dont-add-depositor-comments <br/> Do not append anything to the value of <br/> '_cod_depositor_comments'.</p>

<p>--brick-size 1 <br/> Brick size parameter for the 'AtomBricks' algorithm.</p>

<p>--uniquify-atoms <br/> Makes unique the labels of atoms.</p>
<p>--no-uniquify-atoms, --dont-uniquify-atoms <br/> Do not makes unique labels for atoms, <br/> exclude duplicates. Default.</p>

<p>--continue-on-errors <br/> Do not terminate script if errors are raised.</p>
<p>--die-on-errors <br/> Terminate script immediately if errors are raised. <br/> Default.</p>
<p>--continue-on-warnings <br/> Do not terminate script if warnings are raised. Default.</p>
<p>--die-on-warnings <br/> Terminate script immediately if warnings are raised.</p>
<p>--continue-on-notes <br/> Do not terminate script if notes are raised. Default.</p>
<p>--die-on-notes <br/> Terminate script immediately if notes are raised.</p>

<p>--use-perl-parser <br/> Use Perl parser for CIF parsing.</p>
<p>--use-c-parser <br/> Use Perl &amp; C parser for CIF parsing. Default.</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_mark_disorder bugs using e-mail: cod-bugs@ibt.lt</p>

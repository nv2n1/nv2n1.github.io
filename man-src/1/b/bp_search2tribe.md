---
title: "bp_search2tribe(1)"
name: "bp_search2tribe"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_search2tribe/"
description: "bp_search2tribe – Turn SearchIO parseable reports(s) into TRIBE matrix"
---

<p>bp_search2tribe – Turn SearchIO parseable reports(s) into TRIBE matrix</p> <h2>SYNOPSIS</h2>
<pre><code>Usage:
bp_search2tribe [-o outputfile] [-f reportformat] [-w/--weight] file1 file2 ..</code></pre><h2>DESCRIPTION</h2>
<p>This script is probably too slow for most people's uses. It is better to use something like scripts/searchio/fastam9_to_table, -m 9 output from BLAST, or the blast2table from the BLAST O'Reilly book to get a tabular output from these programs and then feed the table into MCL with the mcxdeblast script and the --m9 option.</p>
<p>This script will turn a protein Search report (BLASTP, FASTP, SSEARCH) into a Markov Matrix for TribeMCL clustering.</p>
<p>The options are:</p>

<pre>   -o filename          - the output filename [default STDOUT]
   -f format            - search result format (blast, fasta)
                          (ssearch is fasta format). default is blast.
   -w or --weight VALUE - Change the default weight for E(0.0) hits
                          to VALUE (default=200 (i.e. 1e-200) )
   -h                   - this help menu
</pre>
<p>Additionally specify the filenames you want to process on the command-line. If no files are specified then STDIN input is assumed. You specify this by doing: bp_search2tribe &lt; file1 file2 file3</p> <h2>AUTHOR</h2>
<p>Jason Stajich, jason-at-bioperl-dot-org</p>

---
title: "homGeneMapping(1)"
name: "homgenemapping"
section: "1"
letter: "h"
url: "/docs/linux/man/1-homgenemapping/"
description: "homGeneMapping – create summary of gene homology"
---

<p>homGeneMapping – create summary of gene homology</p> <h2>SYNOPSIS</h2>
<pre><code>homGeneMapping [options] --gtfs=gffilenames.tbl --halfile=aln.hal</code></pre><h2>DESCRIPTION</h2>
<p><b>homGeneMapping</b> takes a set of gene predictions of different genomes and a hal alignment of the genomes and prints a summary for each gene, e.g.</p>

<p>•how many of its exons/introns are in agreement with genes of other genomes</p>

<p>•how many of its exons/introns are supported by extrinsic evidence from any of the genomes</p>

<p>•a list of geneids of homologous genes</p> <h2>OPTIONS</h2> <h3>Mandatory parameters</h3>
<p><b>--halfile=aln.hal</b></p>
<p>input hal file</p>
<p><b>--gtfs=gtffilenames.tbl</b></p>
<p>a text file containing the locations of the input gene files and optionally the hints files (both in GTF format). The file is formatted as follows:</p> <pre>name_of_genome_1  path/to/genefile/of/genome_1  path/to/hintsfile/of/genome_1
name_of_genome_2  path/to/genefile/of/genome_2  path/to/hintsfile/of/genome_2
...
name_of_genome_N  path/to/genefile/of/genome_N  path/to/hintsfile/of/genome_N</pre> <h3>Additional options</h3>
<p><b>--cpus=N</b></p>
<p>N is the number of CPUs to use (default: 1)</p>
<p><b>--noDupes</b></p>
<p>do not map between duplications in hal graph (default: off)</p>
<p><b>--details</b></p>
<p>print detailed output (default: off)</p>
<p><b>--halLiftover_exec_dir=DIR</b></p>
<p>Directory that contains the executable halLiftover If not specified it must be in $PATH environment variable.</p>
<p><b>--unmapped</b></p>
<p>print a GTF attribute with a list of all genomes, that are not aligned to the corresponding gene feature, e.g. hgm_unmapped \&quot;1,4,5\&quot;; (default; off)</p>
<p><b>--tmpdir=DIR</b></p>
<p>a temporary file directory that stores lifted over files (default 'tmp/' in current directory)</p>
<p><b>--outdir=DIR</b></p>
<p>file directory that stores output gene files (default: current directory)</p>
<p><b>--printHomologs=FILE</b></p>
<p>prints disjunct sets of homologous transcripts to FILE, e.g.</p> <pre># 0     dana
# 1     dere
# 2     dgri
# 3     dmel
# 4     dmoj
# 5     dper
(0, jg4139.t1) (0, jg4140.t1) (1, jg7797.t1) (2, jg3247.t1) (4, jg6720.t1) (5, jg313.t1)
(1, jg14269.t1) (3, jg89.t1) (5, jg290.t1)
...
Two transcripts are in the same set, if all their exons/introns are homologs and their are
no additional exons/introns.
This option requires the Boost C++ Library</pre> <p><b>--dbaccess=db</b></p>
<p>retrieve hints from an SQLite database. In order to set up a database and populate it with hints a separate tool 'load2sqlitedb' is provided. For more information, see the documentation in docs/RUNNING-AUGUSTUS-IN-CGP-MODE.md (DATABASE ACCESS / SQLite) in the Augustus package. If both a database and hint files in 'gtffilenames.tbl' are specified, hints are retrieved from both sources.</p> <h2>EXAMPLE</h2>
<p>homGeneMapping --noDupes --halLiftover_exec_dir=~/tools/progressiveCactus/submodules/hal/bin --gtfs=gtffilenames.tbl --halfile=msca.hal homGeneMapping --gtfs=gtffilenames.tbl --halfile=aln.hal --outdir=outdir --cpus=4</p> <h2>AUTHORS</h2>
<p>AUGUSTUS was written by M. Stanke, O. Keller, S. König, L. Gerischer and L. Romoth.</p> <h2>ADDITIONAL DOCUMENTATION</h2>
<p>An exhaustive documentation can be found in the file /usr/share/doc/augustus/README.md.gz.</p>

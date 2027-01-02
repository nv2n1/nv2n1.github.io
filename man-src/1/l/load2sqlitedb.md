---
title: "load2sqlitedb(1)"
name: "load2sqlitedb"
section: "1"
letter: "l"
url: "/docs/linux/man/1-load2sqlitedb/"
description: "load2sqlitedb – load genome sequences and extrinsic evidence hints into a SQLite database"
---

<p>load2sqlitedb – load genome sequences and extrinsic evidence hints into a SQLite database</p> <h2>SYNOPSIS</h2>
<pre><code>load2sqlitedb [OPTIONS] --species=SPECIES --dbaccess=database.db inputfilename</code></pre><h2>DESCRIPTION</h2>
<p><b>load2sqlitedb</b> is a tool to load genome sequences and extrinsic evidence hints into a SQLite database. <br/> When storing genomes/hints of multiple organisms call this program repeatedly for each one.</p> <h2>OPTIONS</h2>
<p><i>inputfilename</i> refers to a genome file in FASTA format or a hints file in GFF format.</p> <h3>Mandatory options</h3>
<p><b>-s</b>, <b>--species</b>=<i>SPECIES</i></p>
<p>SPECIES is a name for your species and the same identifier as is used in the treefile and alnfile parameters to augustus.</p>
<p><b>-d</b>, <b>--dbaccess</b>=<i>database.db</i></p>
<p>The file name of the SQLite database that will be opened or created if it does not already exist.</p> <h3>Additional options</h3>
<p><b>-c</b>, <b>--chunksize</b>=<i>size</i></p>
<p>This option is only relevant when loading a sequence file.
<br/>
The sequences in the input genome are split into chunks of this size so that subsequent retrievals of small sequence ranges do not require to read the complete - potentially much longer - chromosome. (⇐ 1000000). Default Value: 50000</p>
<p><b>-i</b>, <b>--noIdx</b></p>
<p>Use this flag to suppress the building of indices on the database tables.
<br/>
If you are going to load several genomes and/or hint files in a row, this option is recommended to speed up the loading. But make sure to build indices with --makeIdx after all genomes/hints are loaded. Otherwise, data retrieval operations can be very slow.</p>
<p><b>-m</b>, <b>--makeIdx</b></p>
<p>Use this flag to build the indices on the database tables after loading several genomes and/or hint files with --noIdx.
<br/>
Only call this once for all species, e.g. load2sqlitedb --makeIdx --dbaccess=database.db</p>
<p><b>-r</b>, <b>--clean</b></p>
<p>Makes a clean load deleting existing hints/genome for the species from the database.+ When called with a gff file, only the hints for the species are delete, but not the genome.
<br/>
When called with a fasta file, both hints and genome for the species are deleted.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Produce help message.</p> <h2>EXAMPLE</h2> <pre>  load2sqlitedb --species=mouse --dbaccess=vertebrates.db mouse.fa
  load2sqlitedb --species=mouse --dbaccess=vertebrates.db mouse.hints.gff
  load2sqlitedb --species=human --dbaccess=vertebrates.db human.fa
  load2sqlitedb --species=human --dbaccess=vertebrates.db human.hints.gff</pre> <h2>AUTHORS</h2>
<p>AUGUSTUS was written by M. Stanke, O. Keller, S. König, L. Gerischer and L. Romoth.</p>

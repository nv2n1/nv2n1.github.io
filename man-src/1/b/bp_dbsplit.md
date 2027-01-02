---
title: "bp_dbsplit(1)"
name: "bp_dbsplit"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_dbsplit/"
description: "bp_dbsplit – script to split an input set of database(s) into smaller pieces"
---

<p>bp_dbsplit – script to split an input set of database(s) into smaller pieces</p> <h2>SYNOPSIS</h2>
<pre><code>  bp_dbsplit.PLS --size 50 [-i inputfile] [-if inputformat] [-of outputformat]
              [--prefix outputprefix] [ &lt; file1 file 2  OR file1 file2]</code></pre><h2>DESCRIPTION</h2>
<p>This script will take as input a list of filenames or a single file or from STDIN a sequence database and split the database into separate files of X numbers of sequences. You specify X with the &quot;--size/-s&quot; parameter. The input and output sequence format is any that is supported by bioperl (fasta,embl,genbank,gcg, swissprot, etc).</p>
<p>You can specify the input data either as a single file with -i filename, or as a single file as an argument like</p>

<pre>  % bp_dbsplit file1 file2
</pre>
<p>or as a list of sequence data with</p>

<pre>  % cat file1 file2 file3 | bp_dbsplit
</pre>
<p>You'll want to use the &quot;--prefix&quot; to specify what the output prefix will be.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR</h2>
<p>Jason Stajich, jason-at-bioperl-dot-org</p>

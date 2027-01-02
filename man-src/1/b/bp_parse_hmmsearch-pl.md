---
title: "bp_parse_hmmsearch.pl(1)"
name: "bp_parse_hmmsearch-pl"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_parse_hmmsearch-pl/"
description: "bp_parse_hmmsearch – parse single/multiple HMMSEARCH results file(s) with different output options"
---

<p>bp_parse_hmmsearch – parse single/multiple HMMSEARCH results file(s) with <br/> different output options</p> <h2>SYNOPSIS</h2>
<p>bp_parse_hmmsearch [--po] [--ps] -s hmmsearch_file</p><p>bp_parse_hmmsearch [--po] [--ps] -m index_file</p><h2>DESCRIPTION</h2> <h3>Mandatory Options:</h3>
<pre>  -s  HMMSEARCH file to parse.
  -m  INDEX file that contains a list of HMMSEARCH files for multiple
      parsing.
</pre> <h3>Special Options:</h3>
<pre>  --po    Print only the hits that have positive scores.
  --ps    Print the total of positive scores found.
  --help  Show this documentation.
</pre> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR</h2>
<pre>  Mauricio Herrera Cuadra &lt;mauricio at open-bio.org&gt;
</pre>

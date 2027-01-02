---
title: "ncbi-blast+(1)"
name: "ncbi-blast"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ncbi-blast/"
description: "ncbi-blast+ – NCBI command tools for BLAST+"
---

<p>ncbi-blast+ – NCBI command tools for BLAST+</p> <h2>ONELINE DOCUMENTATION</h2>
<p><b>BLAST+ documentation is available online at http://www.ncbi.nlm.nih.gov/books/NBK1763/</b></p> <h2>DESCRIPTION</h2>
<p>The NCBI BLAST+ is a group of tools for basic alignment search. BLAST+ <br/> is a rewrite of BLAST with new features and performance improvements. BLAST+ commands differ from original BLAST. For BLAST users, one should read <br/> the BLAST USERS paragraph.</p> <h2>CONFIGURATION</h2>
<p>BLAST+ uses the BLASTDB environment variable to get default db directory. It is possible to update the file /etc/ncbi/.ncbirc to add the following: <b>[BLAST]</b> <b>BLASTDB=/var/lib/ncbi-blast+/db</b></p> <h2>BLAST USERS</h2>
<p>The easiest way to get started using these command line applications is <br/> by means of the legacy_blast.pl PERL script which is bundled along with <br/> the BLAST+ applications. To utilize this script, simply prefix it to the invocation of the C toolkit <br/> BLAST command line application and append the --path option pointing to the installation directory of the BLAST+ applications. For example, instead of using</p>
<p><b>blastall -i query -d nr -o blast.out</b> use <b>legacy_blast.pl blastall -i query -d nr -o blast.out --path /usr/bin</b></p>
 <h2>AUTHOR</h2>
<p>Olivier Sallou (olivier.sallou (at) irisa.fr) - Man page and packaging NCBI - BLAST+</p>

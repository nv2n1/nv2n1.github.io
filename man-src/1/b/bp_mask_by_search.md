---
title: "bp_mask_by_search(1)"
name: "bp_mask_by_search"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_mask_by_search/"
description: "bp_mask_by_search – mask sequence(s) based on its alignment results"
---

<p>bp_mask_by_search – mask sequence(s) based on its alignment results</p> <h2>SYNOPSIS</h2>
<pre><code>  bp_mask_by_search.pl -f blast genomefile blastfile.bls &gt; maskedgenome.fa</code></pre><h2>DESCRIPTION</h2>
<p>Mask sequence based on significant alignments of another sequence. You need to provide the report file and the entire sequence data which you want to mask. By default this will assume you have done a TBLASTN (or TFASTY) and try and mask the hit sequence assuming you've provided the sequence file for the hit database. If you would like to do the reverse and mask the query sequence specify the -t/--type query flag.</p>
<p>This is going to read in the whole sequence file into memory so for large genomes this may fall over. I'm using DB_File to prevent keeping everything in memory, one solution is to split the genome into pieces (BEFORE you run the DB search though, you want to use the exact file you BLASTed with as input to this program).</p>
<p>Below the double dash (--) options are of the form --format=fasta or --format fasta or you can just say -f fasta</p>
<p>By -f/--format I mean either are acceptable options. The =s or =n or =c specify these arguments expect a 'string'</p>
<p>Options: <br/> -f/--format=s Search report format (fasta,blast,axt,hmmer,etc) <br/> -sf/--sformat=s Sequence format (fasta,genbank,embl,swissprot) <br/> --hardmask (booelean) Hard mask the sequence <br/> with the maskchar [default is lowercase mask] <br/> --maskchar=c Character to mask with [default is N], change <br/> to 'X' for protein sequences <br/> -e/--evalue=n Evalue cutoff for HSPs and Hits, only <br/> mask sequence if alignment has specified evalue <br/> or better <br/> -o/--out/ <br/> --outfile=file Output file to save the masked sequence to. <br/> -t/--type=s Alignment seq type you want to mask, the <br/> 'hit' or the 'query' sequence. [default is 'hit'] <br/> --minlen=n Minimum length of an HSP for it to be used <br/> in masking [default 0] <br/> -h/--help See this help information</p> <h2>AUTHOR - Jason Stajich</h2>
<p>Jason Stajich, jason-at-bioperl-dot-org.</p>

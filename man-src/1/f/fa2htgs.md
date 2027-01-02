---
title: "fa2htgs(1)"
name: "fa2htgs"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fa2htgs/"
description: "fa2htgs – formatter for high throughput genome sequencing project submissions"
---

<p>fa2htgs – formatter for high throughput genome sequencing project submissions</p> <h2>SYNOPSIS</h2>
<pre><code>fa2htgs [-] [-6 str] [-7 str] [-A filename] [-C str] [-D] [-L filename] [-M str] [-N] [-O filename] [-P str] [-Q filename] [-S str] [-T filename] [-X] [-a str] [-b N] [-c str] [-d str] [-e filename] [-f] -g str [-h str] [-i filename] [-k str] [-l N] [-m] [-n str] [-o filename] [-p N] [-q] [-r str] -s str [-t filename] [-u] [-v] [-w] [-x str]</code></pre><h2>DESCRIPTION</h2>
<p><b>fa2htgs</b> is a program used to generate Seq-submits (an ASN.1 sequence submission file) for high throughput genome sequencing projects.</p>
<p><b>fa2htgs</b> will read a FASTA file (or an Ace Contig file with Phrap sequence quality values), a Sequin submission template file, (to get contact and citation information for the submission), and a series of command line arguments (see below). This program will then combines these information to make a submission suitable for GenBank. Once you have generated your submission file, you need to follow the submission protocol (see the README present on your FTP account or mailed out to your Center).</p>
<p><b>fa2htgs</b> is intended for the automation by scripts for bulk submission of unannotated genome sequence. It can easily be extended from its current simple form to allow more complicated processing. A submission prepared with <b>fa2htgs</b> can also be read into <b>Psequin</b>(1), and then annotated more extensively.</p>
<p>Questions and concerns about this processing protocol, or how to use this tool should be forwarded to &lt;htgs@ncbi.nlm.nih.gov&gt;.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-</b></dt> 
<dd>Print usage message</dd> 
<dt><b>-6</b> <i>str</i></dt> 
<dd>SP6 clone (e.g., Contig1,left)</dd> 
<dt><b>-7</b> <i>str</i></dt> 
<dd>T7 clone (e.g., Contig2,right)</dd> 
<dt><b>-A</b> <i>filename</i></dt> 
<dd>Filename for accession list input (mutually exclusive with <b>-T</b> and <b>-i</b>). The input file contains a tab-delimited table with three to five columns, which are accession number, start position, stop position, and (optionally) length and strand. If start &gt; stop, the minus strand on the referenced accession is used. A gap is indicated by the word &quot;gap&quot; instead of an accession, 0 for the start and stop positions, and a number for the length.</dd> 
<dt><b>-C</b> <i>str</i></dt> 
<dd>Clone library name (will appear as <b>/clone-lib=&quot;</b><i>str</i><b>&quot;</b> on the source feature)</dd> 
<dt><b>-D</b></dt> 
<dd>HTGS_DRAFT sequence</dd> 
<dt><b>-L</b> <i>filename</i></dt> 
<dd>Read phrap contig order from <i>filename</i>. This is a tab-delimited file that can be used to drive the order of contigs (normally specified by <b>-P</b>), as well as indicating the SP6 and T7 ends. It can also be used when contigs are known to be in opposite orientation. For example: <pre>    Contig2     +       1       SP6     left
    Contig3     +       1
    Contig1     -               T7      right
    </pre> The first column is the contig name, the second is the orientation, the third is the fragment_group, the fourth indicates the SP6 or T7 end, and the fifth says which side of SP6 or T7 end had vector removed.</dd> 
<dt><b>-M</b> <i>str</i></dt> 
<dd>Map name (will appear as <b>/map=&quot;</b><i>str</i><b>&quot;</b> on the source feature)</dd> 
<dt><b>-N</b></dt> 
<dd>Annotate assembly_fragments</dd> 
<dt><b>-O</b> <i>filename</i></dt> 
<dd>Read comment from <i>filename</i> (100-character-per-line maximum; <b>~</b> is a linebreak and <b>`~</b> is a literal <b>~</b>. You can check the format with <b>PSequin</b>(1).)</dd> 
<dt><b>-P</b> <i>str</i></dt> 
<dd>Contigs to use, separated by commas. If <b>-P</b> is not indicated with the <b>-T</b> option, then the fragments will go in in the order that they are in the ace file (which is appropriate for a phase 1 record, but not for a phase 2 or 3). If you need to set the order of the segments of the ace file, you need to set it with the <b>-P</b> flag, like this: <b>-P &quot;Contig1,Contig4,Contig3,Contig2,Contig5&quot;</b></dd> 
<dt><b>-Q</b> <i>filename</i></dt> 
<dd>Read quality scores from <i>filename</i></dd> 
<dt><b>-S</b> <i>str</i></dt> 
<dd>Strain name</dd> 
<dt><b>-T</b> <i>filename</i></dt> 
<dd>Filename for phrap input (mutually exclusive with <b>-A</b> and <b>-i</b>)</dd> 
<dt><b>-X</b></dt> 
<dd>The coordinates in the input file are on the resulting segmented sequence. (Bases 1 through <i>n</i> of each accession are used.) Otherwise, the coordinates are on the individual accessions, which need not start at base 1 of the record.</dd> 
<dt><b>-a</b> <i>str</i></dt> 
<dd>GenBank accession; use if and only if updating a sequence.</dd> 
<dt><b>-b</b> <i>N</i></dt> 
<dd>Gap length (default = 100; anything from 0 to 1000000000 is legal)</dd> 
<dt><b>-c</b> <i>str</i></dt> 
<dd>Clone name (will appear as <b>/clone</b> in the source feature; can be the same as <b>-s</b>)</dd> 
<dt><b>-d</b> <i>str</i></dt> 
<dd>Title for sequence (will appear in GenBank <b>DEFINITION</b> line)</dd> 
<dt><b>-e</b> <i>filename</i></dt> 
<dd>Log errors to <i>filename</i></dd> 
<dt><b>-f</b></dt> 
<dd>htgs_fulltop keyword</dd> 
<dt><b>-g</b> <i>str</i></dt> 
<dd>Genome Center tag (probably the same as your login name on the NCBI FTP server)</dd> 
<dt><b>-h</b> <i>str</i></dt> 
<dd>Chromosome (will appear as <b>/chromosome</b> in the source feature)</dd> 
<dt><b>-i</b> <i>filename</i></dt> 
<dd>Filename for fasta input (default is stdin; mutually exclusive with <b>-A</b> and <b>-T</b>)</dd> 
<dt><b>-k</b> <i>str</i></dt> 
<dd>Add the supplied string as a keyword.</dd> 
<dt><b>-l</b> <i>N</i></dt> 
<dd>Length of sequence in bp (default = 0). The length is checked against the actual number of bases we get. For phase 1 and 2 sequence it is also used to estimate gap lengths. For phase 1 and 2 records, it is important to use a number GREATER than the amount of provided nucleotide, otherwise this will generate false `gaps'. Here is assumed that the putative full length of the BAC or cosmid will be used. There should be at least 20 to 30 `n' in between the segments (you can check for these in Sequin), as this will ensure proper behavior when this sequence is used with BLAST. Otherwise `artifactual' unrelated segment neighbors may be brought into proximity of each other.</dd> 
<dt><b>-m</b></dt> 
<dd>Take comment from template</dd> 
<dt><b>-n</b> <i>str</i></dt> 
<dd>Organism name (default = Homo sapiens)</dd> 
<dt><b>-o</b> <i>filename</i></dt> 
<dd>Filename for asn.1 output (default = stdout)</dd> 
<dt><b>-p</b> <i>N</i></dt> 
<dd>HTGS phase:</dd>
</dl> <dl> 
<dt>1</dt> 
<dd>A collection of unordered contigs with gaps of unknown length. A Phase 1 record must at the very least have two segments with one gap. (default)</dd> 
<dt>2</dt> 
<dd>A series of ordered contigs, possibly with known gap lengths. This could be a single sequence without gaps, if the sequence has ambiguities to resolve.</dd> 
<dt>3</dt> 
<dd>A single contiguous sequence. This sequence is finished, but not necessarily annotated.</dd>
</dl> <dl> 
<dt><b>-q</b></dt> 
<dd>htgs_cancelled keyword</dd> 
<dt><b>-r</b> <i>str</i></dt> 
<dd>Remark for update (brief comment describing the nature of the update, such as &quot;new sequence&quot;, &quot;new citation&quot;, or &quot;updated features&quot;)</dd> 
<dt><b>-s</b> <i>str</i></dt> 
<dd>Sequence name. The sequence must have a name that is unique within the genome center. We use the combination of the genome center name (<b>-g</b> argument) and the sequence name (<b>-s</b>) to track this sequence and to talk to you about it. The name can have any form you like but must be unique within your center.</dd> 
<dt><b>-t</b> <i>filename</i></dt> 
<dd>Filename for Seq-submit template (default = template.sub)</dd> 
<dt><b>-u</b></dt> 
<dd>Take biosource from template</dd> 
<dt><b>-v</b></dt> 
<dd>htgs_activefin keyword</dd> 
<dt><b>-w</b></dt> 
<dd>Whole Genome Shotgun flag</dd> 
<dt><b>-x</b> <i>str</i></dt> 
<dd>Secondary accession numbers, separated by commas, s.t. U10000,L11000.</dd>
</dl>

<p>In some cases a large segment will supersede another or group of other accession numbers (records). These records which are no longer wanted in GenBank should be made secondary. Using the <b>-x</b> argument you can list the Accession Numbers you want to make secondary. This will instruct us to remove the accession number(s) from GenBank, and will no longer be part of the GenBank release. They will nonetheless be available from Entrez.</p><p><b>GREAT CARE</b> should be taken when using this argument!!! Improper use of accession numbers here will result in the inappropriate withdrawal of GenBank records from GenBank, EMBL and DDBJ. We provide this parameter as a convenience to submitting centers, but this may need to be removed if it is not used carefully.</p> <h2>AUTHOR</h2>
<p>The National Center for Biotechnology Information.</p> <h2>SEE ALSO</h2>
<p><b>Psequin</b>(1), /usr/share/doc/ncbi-tools-bin/README.fa2htgs.gz</p>

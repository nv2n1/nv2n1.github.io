---
title: "Boulder::Blast(3)"
name: "boulder-blast"
section: "3"
letter: "b"
url: "/docs/linux/man/3-boulder-blast/"
description: "Boulder::Blast – Parse and read BLAST files"
---

<p>Boulder::Blast – Parse and read BLAST files</p> <h2>SYNOPSIS</h2>
<pre><code>  use Boulder::Blast;
  # parse from a single file
  $blast = Boulder::Blast-&gt;parse('run3.blast');
  # parse and read a set of blast output files
  $stream = Boulder::Blast-&gt;new('run3.blast','run4.blast');
  while ($blast = $stream-&gt;get) {
     # do something with $blast object
  }
  # parse and read a whole directory of blast runs
  $stream = Boulder::Blast-&gt;new(&lt;*.blast&gt;);
  while ($blast = $stream-&gt;get) {
     # do something with $blast object
  }
  # parse and read from STDIN
  $stream = Boulder::Blast-&gt;new;
  while ($blast = $stream-&gt;get) {
     # do something with $blast object
  }
  # parse and read as a filehandle
  $stream = Boulder::Blast-&gt;newFh(&lt;*.blast&gt;);
  while ($blast = &lt;$stream&gt;) {
     # do something with $blast object
  }
  # once you have a $blast object, you can get info about it:      
  $query = $blast-&gt;Blast_query;
  @hits  = $blast-&gt;Blast_hits;
  foreach $hit (@hits) {
     $hit_sequence = $hit-&gt;Name;    # get the ID
     $significance = $hit-&gt;Signif;  # get the significance
     @hsps = $hit-&gt;Hsps;            # list of HSPs
     foreach $hsp (@hsps) {
       $query   = $hsp-&gt;Query;      # query sequence
       $subject = $hsp-&gt;Subject;    # subject sequence
       $signif  = $hsp-&gt;Signif;     # significance of HSP
     }
  }</code></pre><h2>DESCRIPTION</h2>
<p>The <i>Boulder::Blast</i> class parses the output of the <b>Washington</b> <b>University (WU)</b> or National Cenber for Biotechnology Information (NCBI) series of BLAST programs and turns them into <i>Stone</i> records. You may then use the standard Stone access methods to retrieve information about the BLAST run, or add the information to a Boulder stream.</p>
<p>The parser works equally well on the contents of a static file, or on information read dynamically from a filehandle or pipe.</p> <h2>METHODS</h2> <h3><b>parse()</b> Method</h3>
<pre>    $stone = Boulder::Blast-&gt;parse($file_path);
    $stone = Boulder::Blast-&gt;parse($filehandle);
</pre>
<p>The <i></i><b><i>parse()</i></b><i></i> method accepts a path to a file or a filehandle, parses its contents, and returns a Boulder Stone object. The file path may be absolute or relative to the current directgly. The filehandle may be specified as an IO::File object, a FileHandle object, or a reference to a glob (&quot;\*FILEHANDLE&quot; notation). If you call <i></i><b><i>parse()</i></b><i></i> without any arguments, it will try to parse the contents of standard input.</p> <h3><b>new()</b> Method</h3>
<pre>    $stream = Boulder::Blast-&gt;new;
    $stream = Boulder::Blast-&gt;new($file [,@more_files]);
    $stream = Boulder::Blast-&gt;new(\*FILEHANDLE);
</pre>
<p>If you wish, you may create the parser first with <i>Boulder::Blast</i> <i></i><b><i>new()</i></b><i></i>, and then invoke the parser object's <i></i><b><i>parse()</i></b><i></i> method as many times as you wish to, producing a Stone object each time.</p> <h2>TAGS</h2>
<p>The following tags are defined in the parsed Blast Stone object:</p> <h3>Information about the program</h3>
<p>These top-level tags provide information about the version of the BLAST program itself.</p>
<dl> 
<dt>Blast_program</dt> 
<dd>The name of the algorithm used to run the analysis. Possible values include:  <pre>        blastn
        blastp
        blastx
        tblastn
        tblastx
        fasta3
        fastx3
        fasty3
        tfasta3
        tfastx3
        tfasty3
    </pre> </dd> 
<dt>Blast_version</dt> 
<dd>This gives the version of the program in whatever form appears on the banner page, e.g. &quot;2.0a19-WashU&quot;.</dd> 
<dt>Blast_program_date</dt> 
<dd>This gives the date at which the program was compiled, if and only if it appears on the banner page.</dd>
</dl> <h3>Information about the run</h3>
<p>These top-level tags give information about the particular run, such as the parameters that were used for the algorithm.</p>
<dl> 
<dt>Blast_run_date</dt> 
<dd>This gives the date and time at which the similarity analysis was run, in the format &quot;Fri Jul 6 09:32:36 1998&quot;</dd> 
<dt>Blast_parms</dt> 
<dd>This points to a subrecord containing information about the algorithm's runtime parameters. The following subtags are used. Others may be added in the future:  <pre>        Hspmax          the value of the -hspmax argument
        Expectation     the value of E
        Matrix          the matrix in use, e.g. BLOSUM62
        Ctxfactor       the value of the -ctxfactor argument
        Gapall          The value of the -gapall argument
    </pre> </dd>
</dl> <h3>Information about the query sequence and subject database</h3>
<p>Thse top-level tags give information about the query sequence and the database that was searched on.</p>
<dl> 
<dt>Blast_query</dt> 
<dd>The identifier for the search sequence, as defined by the FASTA format. This will be the first set of non-whitespace characters following the &quot;&gt;&quot; character. In other words, the search sequence &quot;name&quot;.</dd> 
<dt>Blast_query_length</dt> 
<dd>The length of the query sequence, in base pairs.</dd> 
<dt>Blast_db</dt> 
<dd>The Unix filesystem path to the subject database.</dd> 
<dt>Blast_db_title</dt> 
<dd>The title of the subject database.</dd>
</dl> <h3>The search results: the <i>Blast_hits</i> tag.</h3>
<p>Each BLAST hit is represented by the tag <i>Blast_hits</i>. There may be zero, one, or many such tags. They will be presented in reverse sorted order of significance, i.e. most significant hit first.</p>
<p>Each <i>Blast_hits</i> tag is a Stone subrecord containing the following subtags:</p>
<dl> 
<dt>Name</dt> 
<dd>The name/identifier of the sequence that was hit.</dd> 
<dt>Length</dt> 
<dd>The total length of the sequence that was hit</dd> 
<dt>Signif</dt> 
<dd>The significance of the hit. If there are multiple HSPs in the hit, this will be the most significant (smallest) value.</dd> 
<dt>Identity</dt> 
<dd>The percent identity of the hit. If there are multiple HSPs, this will be the one with the highest percent identity.</dd> 
<dt>Expect</dt> 
<dd>The expectation value for the hit. If there are multiple HSPs, this will be the lowest expectation value in the set.</dd> 
<dt>Hsps</dt> 
<dd>One or more sub-sub-tags, pointing to a nested record containing information about each high-scoring segment pair (HSP). See the next section for details.</dd>
</dl> <h3>The Hsp records: the <i>Hsps</i> tag</h3>
<p>Each <i>Blast_hit</i> tag will have at least one, and possibly several <i>Hsps</i> tags, each one corresponding to a high-scoring segment pair (HSP). These records contain detailed information about the hit, including the alignments. Tags are as follows:</p>
<dl> 
<dt>Signif</dt> 
<dd>The significance (P value) of this HSP.</dd> 
<dt>Bits</dt> 
<dd>The number of bits of significance.</dd> 
<dt>Expect</dt> 
<dd>Expectation value for this HSP.</dd> 
<dt>Identity</dt> 
<dd>Percent identity.</dd> 
<dt>Positives</dt> 
<dd>Percent positive matches.</dd> 
<dt>Score</dt> 
<dd>The Smith-Waterman alignment score.</dd> 
<dt>Orientation</dt> 
<dd>The word &quot;plus&quot; or &quot;minus&quot;. This tag is only present for nucleotide searches, when the reverse complement match may be present.</dd> 
<dt>Strand</dt> 
<dd>Depending on algorithm used, indicates complementarity of match and possibly the reading frame. This is copied out of the blast report. Possibilities include:  <pre> &quot;Plus / Minus&quot; &quot;Plus / Plus&quot; -- blastn algorithm
 &quot;+1 / -2&quot; &quot;+2 / -2&quot;         -- blastx, tblastx
    </pre> </dd> 
<dt>Query_start</dt> 
<dd>Position at which the HSP starts in the query sequence (1-based indexing).</dd> 
<dt>Query_end</dt> 
<dd>Position at which the HSP stops in the query sequence.</dd> 
<dt>Subject_start</dt> 
<dd>Position at which the HSP starts in the subject (target) sequence.</dd> 
<dt>Subject_end</dt> 
<dd>Position at which the HSP stops in the subject (target) sequence.</dd> 
<dt>Query, Subject, Alignment</dt> 
<dd>These three tags contain strings which, together, create the gapped alignment of the query sequence with the subject sequence. <p>For example, to print the alignment of the first HSP of the first match, you might say:</p>  <pre>  $hsp = $blast-&gt;Blast_hits-&gt;Hsps;
  print join(&quot;\n&quot;,$hsp-&gt;Query,$hsp-&gt;Alignment,$hsp-&gt;Subject),&quot;\n&quot;;
    </pre> </dd>
</dl>
<p>See the bottom of this manual page for an example BLAST run.</p> <h2>CAVEATS</h2>
<p>This module has been extensively tested with WUBLAST, but very little with NCBI BLAST. It probably will not work with PSI Blast or other variants.</p>
<p>The author plans to adapt this module to parse other formats, as well as non-BLAST formats such as the output of Fastn.</p> <h2>SEE ALSO</h2>
<p>Boulder, Boulder::GenBank</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 1998-1999 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p> <h2>EXAMPLE BLASTN RUN</h2>
<p>This output was generated by the <i>quickblast.pl</i> program, which is located in the <i>eg/</i> subdirectory of the <i>Boulder</i> distribution directory. It is a typical <i>blastn</i> (nucleotide-&gt;nucleotide) run; however long lines (usually DNA sequences) have been truncated. Also note that per the Boulder protocol, the percent sign (%) is escaped in the usual way. It will be unescaped when reading the stream back in.</p>

<pre> Blast_run_date=Fri Nov  6 14:40:41 1998
 Blast_db_date=2:40 PM EST Nov 6, 1998
 Blast_parms={
   Hspmax=10
   Expectation=10
   Matrix=+5,-4
   Ctxfactor=2.00
 }
 Blast_program_date=05-Feb-1998
 Blast_db= /usr/tmp/quickblast18202aaaa
 Blast_version=2.0a19-WashU
 Blast_query=BCD207R
 Blast_db_title= test.fasta
 Blast_query_length=332
 Blast_program=blastn
 Blast_hits={
   Signif=3.5e-74
   Expect=3.5e-74,
   Name=BCD207R
   Identity=100%25
   Length=332
   Hsps={
     Subject=GTGCTTTCAAACATTGATGGATTCCTCCCCTTGACATATATATATACTTTGGGTTCCCGCAA...
     Signif=3.5e-74
     Length=332
     Bits=249.1
     Query_start=1
     Subject_end=332
     Query=GTGCTTTCAAACATTGATGGATTCCTCCCCTTGACATATATATATACTTTGGGTTCCCGCAA...
     Positives=100%25
     Expect=3.5e-74,
     Identity=100%25
     Query_end=332
     Orientation=plus
     Score=1660
     Strand=Plus / Plus
     Subject_start=1
     Alignment=||||||||||||||||||||||||||||||||||||||||||||||||||||||||||...
   }
 }
 =
</pre> <h2>Example BLASTP run</h2>
<p>Here is the output from a typical <i>blastp</i> (protein-&gt;protein) run. Long lines have again been truncated.</p>

<pre> Blast_run_date=Fri Nov  6 14:37:23 1998
 Blast_db_date=2:36 PM EST Nov 6, 1998
 Blast_parms={
   Hspmax=10
   Expectation=10
   Matrix=BLOSUM62
   Ctxfactor=1.00
 }
 Blast_program_date=05-Feb-1998
 Blast_db= /usr/tmp/quickblast18141aaaa
 Blast_version=2.0a19-WashU
 Blast_query=YAL004W
 Blast_db_title= elegans.fasta
 Blast_query_length=216
 Blast_program=blastp
 Blast_hits={
   Signif=0.95
   Expect=3.0,
   Name=C28H8.2
   Identity=30%25
   Length=51
   Hsps={
     Subject=HMTVEFHVTSQSW---FGFEDHFHMIIR-AVNDENVGWGVRYLSMAF
     Signif=0.95
     Length=46
     Bits=15.8
     Query_start=100
     Subject_end=49
     Query=HLTQD-HGGDLFWGKVLGFTLKFNLNLRLTVNIDQLEWEVLHVSLHF
     Positives=52%25
     Expect=3.0,
     Identity=30%25
     Query_end=145
     Orientation=plus
     Score=45
     Subject_start=7
     Alignment=H+T + H     W    GF   F++ +R  VN + + W V ++S+ F
   }
 }
 Blast_hits={
   Signif=0.99
   Expect=4.7,
   Name=ZK896.2
   Identity=24%25
   Length=340
   Hsps={
     Subject=FSGKFTTFVLNKDQATLRMSSAEKTAEWNTAFDSRRGFF----TSGNYGL...
     Signif=0.99
     Length=101
     Bits=22.9
     Query_start=110
     Subject_end=243
     Query=FWGKVLGFTL-KFNLNLRLTVNIDQLEWEVLHVSLHFWVVEVSTDQTLSVE...
     Positives=41%25
     Expect=4.7,
     Identity=24%25
     Query_end=210
     Orientation=plus
     Score=65
     Subject_start=146
     Alignment=F GK   F L K    LR++      EW     S   +     T     +...
   }
 }
 =
</pre>

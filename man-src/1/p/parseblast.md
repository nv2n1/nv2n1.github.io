---
title: "parseblast(1)"
name: "parseblast"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parseblast/"
description: "parseblast – Filtering High-scoring Segment Pairs (HSPs) from WU/NCBI BLAST."
---

<p>parseblast – Filtering High-scoring Segment Pairs (HSPs) from WU/NCBI BLAST.</p> <h2>SYNOPSIS</h2>
<pre><code>parseblast [options] &lt;results.from.blast&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>parseblast</b> command.</p>
<p>Different output options are available, the most important here are those allowing to write HSPs in GFF format (GFFv1, GFFv2 or APLOT). Sequences can be included in the GFF records as a comment field. Furthermore, this script can output also the alignments for each HSP in ALN, MSF or tabular formats.</p>
<p><b>NOTE</b> - If first line from blast program output (the one containing which flavour has been run, say here BLASTN, BLASTP, BLASTX, TBLASTN or TBLASTX), is missing, the program assumes that it contains BLASTN HSP records. So that, ensure that you feed the parseblast script with a well formatted BLAST file. Sometimes there are no spaces between the HSP coords and its sequence, as it sometimes happens in Web-Blast or Paracel-Blast outputs. Now those records are processed ok and that HSP is retrieved as well as &quot;standard&quot; ones.</p>
<p><b>WARNING</b> - Frame fields from GFF records generated with parseblast contain BLAST frame (&quot;.&quot;,&quot;1&quot;,&quot;2&quot;,&quot;3&quot;) instead of the GFF standard values (&quot;.&quot;,&quot;0&quot;,&quot;1&quot;,&quot;2&quot;). As the frame for reverse strand must be recalculated from the original sequence length, we suggest users to post-process the GFF output from this script with a suitable filter that fix the frames (in case that the program that is going to use the GFF records will not work with the original BLAST frames). We provide the command-line option &quot;--no-frame&quot; to set frames to &quot;.&quot; (meaning that there is no frame).</p> <h2>OPTIONS</h2>
<p>parseblast prints output in &quot;HSP&quot; format by default (see below). It takes input from &lt;STDIN&gt; or single/multiple files, and writes its output to &lt;STDOUT&gt;, so user can redirect to a file but he also could use the program as a filter within a pipe. &quot;-N&quot;, &quot;-M&quot;, &quot;-P&quot;, &quot;-G&quot;, &quot;-F&quot;, &quot;-A&quot; and &quot;-X&quot; options (also the long name versions for each one) are mutually exclusive, and their precedence order is shown above.</p>
<dl> 
<dt><b>GFF OPTIONS:</b></dt> 
 
<dt><b>-G, --gff</b></dt> 
<dd>Prints output in GFFv1 format.</dd> 
<dt><b>-F, --fullgff</b></dt> 
<dd>Prints output in GFFv2 &quot;alignment&quot; format (&quot;target&quot;).</dd> 
<dt><b>-A, --aplot</b></dt> 
<dd>Prints output in pseudo-GFF APLOT &quot;alignment&quot; format.</dd> 
<dt><b>-S, --subject</b></dt> 
<dd>Projecting GFF output by SUBJECT (default by QUERY).</dd> 
<dt><b>-Q, --sequence</b></dt> 
<dd>Append query and subject sequences to GFF record.</dd> 
<dt><b>-b, --bit-score</b></dt> 
<dd>Set &lt;score&gt; field to Bits (default Alignment Score).</dd> 
<dt><b>-i, --identity-score</b></dt> 
<dd>Set &lt;score&gt; field to Identities (default Alignment).</dd> 
<dt><b>-s, --full-scores</b></dt> 
<dd>Include all scores for each HSP in each GFF record.</dd> 
<dt><b>-u, --no-frame</b></dt> 
<dd>Set all frames to &quot;.&quot; (GFF for not available frames).</dd> 
<dt><b>-t, --compact-tags</b></dt> 
<dd>Target coords+strand+frame in short form (NO GFFv2!).</dd> 
<dt><b>ALIGNMENT OPTIONS:</b></dt> 
 
<dt><b>-P, --pairwise</b></dt> 
<dd>Prints pairwise alignment for each HSP in TBL format.</dd> 
<dt><b>-M, --msf</b></dt> 
<dd>Prints pairwise alignment for each HSP in MSF format.</dd> 
<dt><b>-N, --aln</b></dt> 
<dd>Prints pairwise alignment for each HSP in ALN format.</dd> 
<dt><b>-W, --show-coords</b></dt> 
<dd>Adds start/end positions to alignment output.</dd> 
<dt><b>GENERAL OPTIONS:</b></dt> 
 
<dt><b>-X, --expanded</b></dt> 
<dd>Expanded output (producing multiline output records).</dd> 
<dt><b>-c, --comments</b></dt> 
<dd>Include parameters from blast program as comments.</dd> 
<dt><b>-n, --no-comments</b></dt> 
<dd>Do not print &quot;#&quot; lines (raw output without comments).</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Warnings sent to &lt;STDERR&gt;.</dd> 
<dt><b>--version</b></dt> 
<dd>Prints program version and exits.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Shows this help and exits.</dd>
</dl> <h2>OUTPUT FORMATS:</h2><p> &quot;S_&quot; stands for &quot;Subject_Sequence&quot; and &quot;Q_&quot; for &quot;Query_Sequence&quot;. &lt;Program&gt; name is taken from input blast file. &lt;Strands&gt; are calculated from &lt;start&gt; and &lt;end&gt; positions on original blast file. &lt;Frame&gt; is obtained from the blast file if is present else is set to &quot;.&quot;. &lt;SCORE&gt; is set to Alignment Score by default, you can change it with &quot;-b&quot; and &quot;-i&quot;. <br/> If &quot;-S&quot; or &quot;--subject&quot; options are given, then QUERY fields are referred to SUBJECT and SUBJECT fields are relative to QUERY (this only available for GFF output records). <br/> Dots (&quot;...&quot;) mean that record description continues in the following line, but such record is printed as a single line record by parseblast.</p>
<p><b>[HSP] &lt;- (This is the DEFAULT OUTPUT FORMAT)</b> <br/> &lt;Program&gt; &lt;DataBase&gt; : ... <br/> ... &lt;IdentityMatches&gt; &lt;Min_Length&gt; &lt;IdentityScore&gt; ... <br/> ... &lt;AlignmentScore&gt; &lt;BitScore&gt; &lt;E_Value&gt; &lt;P_Sum&gt; : ... <br/> ... &lt;Q_Name&gt; &lt;Q_Start&gt; &lt;Q_End&gt; &lt;Q_Strand&gt; &lt;Q_Frame&gt; : ... <br/> ... &lt;S_Name&gt; &lt;S_Start&gt; &lt;S_End&gt; &lt;S_Strand&gt; &lt;S_Frame&gt; : &lt;S_FullDescription&gt;</p>
<p><b>[GFF]</b> <br/> &lt;Q_Name&gt; &lt;Program&gt; hsp &lt;Q_Start&gt; &lt;Q_End&gt; &lt;SCORE&gt; &lt;Q_Strand&gt; &lt;Q_Frame&gt; &lt;S_Name&gt;</p>
<p><b>[FULL GFF] &lt;- (GFF showing alignment data)</b> <br/> &lt;Q_Name&gt; &lt;Program&gt; hsp &lt;Q_Start&gt; &lt;Q_End&gt; &lt;SCORE&gt; &lt;Q_Strand&gt; &lt;Q_Frame&gt; ... <br/> ... Target &quot;&lt;S_Name&gt;&quot; &lt;S_Start&gt; &lt;S_End&gt; ... <br/> ... E_value &lt;E_Value&gt; Strand &lt;S_Strand&gt; Frame &lt;S_Frame&gt;</p>
<p><b>[APLOT] &lt;- (GFF format enhanced for APLOT program)</b> <br/> &lt;Q_Name&gt;:&lt;S_Name&gt; &lt;Program&gt; hsp &lt;Q_Start&gt;:&lt;S_Start&gt; &lt;Q_End&gt;:&lt;S_End&gt; &lt;SCORE&gt; ... <br/> ... &lt;Q_Strand&gt;:&lt;S_Strand&gt; &lt;Q_Frame&gt;:&lt;S_Frame&gt; &lt;BitScore&gt;:&lt;HSP_Number&gt; ... <br/> ... # E_value &lt;E_Value&gt;</p>
<p><b>[EXPANDED]</b> <br/> MATCH(&lt;HSP_Number&gt;): &lt;Q_Name&gt; x &lt;S_Name&gt; <br/> SCORE(&lt;HSP_Number&gt;): &lt;AlignmentScore&gt; <br/> BITSC(&lt;HSP_Number&gt;): &lt;BitScore&gt; <br/> EXPEC(&lt;HSP_Number&gt;): &lt;E_Value&gt; Psum(&lt;P_Sum&gt;) <br/> IDENT(&lt;HSP_Number&gt;): &lt;IdentityMatches&gt;/&lt;Min_Length&gt; : &lt;IdentityScore&gt; % <br/> T_GAP(&lt;HSP_Number&gt;): &lt;TotalGaps(BothSeqs)&gt; <br/> FRAME(&lt;HSP_Number&gt;): &lt;Q_Frame&gt;/&lt;S_Frame&gt; <br/> STRND(&lt;HSP_Number&gt;): &lt;Q_Strand&gt;/&lt;S_Strand&gt; <br/> MXLEN(&lt;HSP_Number&gt;): &lt;Max_Length&gt; <br/> QUERY(&lt;HSP_Number&gt;): length &lt;Q_Length&gt; : gaps &lt;Q_TotalGaps&gt; : ... <br/> ... &lt;Q_Start&gt; &lt;Q_End&gt; : &lt;Q_Strand&gt; : &lt;Q_Frame&gt; : &lt;Q_FullSequence&gt; <br/> SBJCT(&lt;HSP_Number&gt;): length &lt;S_Length&gt; : gaps &lt;S_TotalGaps&gt; : ... <br/> ... &lt;S_Start&gt; &lt;S_End&gt; : &lt;S_Strand&gt; : &lt;S_Frame&gt; : &lt;S_FullSequence&gt;</p> <h2>SEE ALSO</h2>
<p><b>ali2gff</b>(1), <b>blat2gff</b>(1), <b>gff2aplot</b>(1), <b>sim2gff</b>(1).</p> <h2>AUTHOR</h2>
<p>parseblast was written by Josep F. Abril &lt;abril@imim.es&gt;.</p>
<p>This manual page was written by Nelson A. de Oliveira &lt;naoliv@gmail.com&gt;, for the Debian project (but may be used by others).</p>

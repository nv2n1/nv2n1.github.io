---
title: "rockhopper(1)"
name: "rockhopper"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rockhopper/"
description: "rockhopper – system for analyzing bacterial RNA-seq data (command line tool)"
---

<p>rockhopper – system for analyzing bacterial RNA-seq data (command line tool)</p>
 <h2>SYNOPSIS</h2>
<pre><code>rockhopper [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>rockhopper</b> is a comprehensive and user-friendly system for computational analysis of bacterial RNA-seq data. As input, it takes RNA sequencing reads output by high-throughput sequencing technology (FASTQ, QSEQ, FASTA, SAM, or BAM files).</p>
 <h2>REQUIRED ARGUMENTS</h2>
<dl> 
<dt><b><i>exp1A.fastq,exp1B.fastq,exp1C.fastq</i> <i>exp2A.fastq,exp2B.fastq</i></b></dt> 
<dd>a comma separated list of sequencing files (in FASTQ, QSEQ, FASTA, SAM, or BAM format) for replicate experiments, one list per experimental condition (mate-pair files should be delimited by '%')  </dd>
</dl> <h2>REFERENCE BASED ASSEMBLY VS. DE NONO ASSEMBLY</h2>
<p>If the -g option is used, then rockhopper aligns reads to one or more reference genomes, otherwise, rockhopper performs de novo transcript assembly.</p>
<dl> 
<dt><b>-g &lt;DIR1,DIR2&gt;</b></dt> 
<dd>a comma separated list of directories, each containing a genome file (*.fna), gene file (*.ptt), and rna file (*.rnt)  </dd>
</dl> <h2>OPTIONAL ARGUMENTS FOR EITHER REFERENCE BASED ASSEMBLY OR DE NOVO ASSEMBLY</h2>
<dl> 
<dt><b>-c &lt;boolean&gt;</b></dt> 
<dd>reverse complement single-end reads (default is false)</dd> 
<dt><b>-ff, -fr, -rf, -rr</b></dt> 
<dd>orientation of two mate reads for paired-end read, f=forward and r=reverse_complement (default is fr)</dd> 
<dt><b>-d &lt;integer&gt;</b></dt> 
<dd>maximum number of bases between mate pairs for paired-end reads (default is 500)</dd> 
<dt><b>-a &lt;boolean&gt;</b></dt> 
<dd>identify 1 alignment (true) or identify all optimal alignments (false), (default is true)</dd> 
<dt><b>-p &lt;integer&gt;</b></dt> 
<dd>number of processors (default is self-identification of processors)</dd> 
<dt><b>-e &lt;boolean&gt;</b></dt> 
<dd>compute differential expression for transcripts in pairs of experimental conditions (default is true)</dd> 
<dt><b>-s &lt;boolean&gt;</b></dt> 
<dd>RNA-seq experiments are strand specific (true) or strand ambiguous (false), (default is true)</dd> 
<dt><b>-L &lt;comma separated list&gt;</b></dt> 
<dd>labels for each condition</dd> 
<dt><b>-o &lt;DIR&gt;</b></dt> 
<dd>directory where output files are written (default is Rockhopper_Results/)</dd> 
<dt><b>-v &lt;boolean&gt;</b></dt> 
<dd>verbose output including raw/normalized counts aligning to each gene (default is false)</dd> 
<dt><b>-SAM</b></dt> 
<dd>output a SAM format file</dd> 
<dt><b>-TIME</b></dt> 
<dd>output time taken to execute program  </dd>
</dl> <h2>OPTIONAL ARGUMENTS FOR REFERENCE BASED ASSEMBLY ONLY</h2>
<dl> 
<dt><b>-m &lt;number&gt;</b></dt> 
<dd>allowed mismatches as percent of read length (default is 0.15)</dd> 
<dt><b>-l &lt;number&gt;</b></dt> 
<dd>minimum seed as percent of read length (default is 0.33)</dd> 
<dt><b>-y &lt;boolean&gt;</b></dt> 
<dd>compute operons (default is true)</dd> 
<dt><b>-t &lt;boolean&gt;</b></dt> 
<dd>identify transcript boundaries including UTRs and ncRNAs (default is true)</dd> 
<dt><b>-z &lt;number&gt;</b></dt> 
<dd>minimum expression of UTRs and ncRNAs, a number in range [0.0, 1.0] (default is 0.5)  </dd>
</dl> <h2>OPTIONAL ARGUMENTS FOR DE NOVO ASSEMBLY ONLY</h2>
<dl> 
<dt><b>-k &lt;integer&gt;</b></dt> 
<dd>size of k-mer, range of values is 15 to 31 (default is 25)</dd> 
<dt><b>-j &lt;integer&gt;</b></dt> 
<dd>minimum length required to use a sequencing read after trimming/processing (default is 35)</dd> 
<dt><b>-n &lt;integer&gt;</b></dt> 
<dd>size of k-mer hashtable is ~ 2^n (default is 25). HINT: should normally be 25 or, if more memory is available, 26. WARNING: if increased above 25 then more than 1.2M of memory must be allocated</dd> 
<dt><b>-b &lt;integer&gt;</b></dt> 
<dd>minimum number of full length reads required to map to a de novo assembled trancript (default is 20)</dd> 
<dt><b>-u &lt;integer&gt;</b></dt> 
<dd>minimum length of de novo assembled transcripts (default is 2*k)</dd> 
<dt><b>-w &lt;integer&gt;</b></dt> 
<dd>minimum count of k-mer to use it to seed a new de novo assembled transcript (default is 50)</dd> 
<dt><b>-x &lt;integer&gt;</b></dt> 
<dd>minimum count of k-mer to use it to extend an existing de novo assembled transcript (default is 5)  </dd>
</dl> <h2>EXAMPLES</h2>
<p>reference based assembly with single-end reads <br/> % rockhopper &lt;options&gt; -g genome_DIR1,genome_DIR2 aerobic_replicate1.fastq,aerobic_replicate2.fastq anaerobic_replicate1.fastq,anaerobic_replicate2.fastq</p>
<p>de novo assembly with single-end reads <br/> % rockhopper &lt;options&gt; aerobic_replicate1.fastq,aerobic_replicate2.fastq anaerobic_replicate1.fastq,anaerobic_replicate2.fastq</p>
 <h2>SEE ALSO</h2>
<p>https://cs.wellesley.edu/~btjaden/Rockhopper/</p>
<p><b>rockhoppergui</b>(1)</p>

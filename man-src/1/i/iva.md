---
title: "iva(1)"
name: "iva"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iva/"
description: "iva – iterative virus assembler"
---

<p>iva – iterative virus assembler</p> <h2>DESCRIPTION</h2>
<p>usage: iva [options] {-f reads_fwd <b>-r</b> reads_rev | <b>--fr</b> reads} &lt;output directory&gt;</p> <h3>positional arguments:</h3>
<dl> 
<dt>Output directory</dt> 
<dd>Name of output directory (must not already exist)</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl> <h3>Input and output:</h3>
<dl> 
<dt><b>-f</b>, <b>--reads_fwd</b> filename[.gz]</dt> 
<dd>Name of forward reads fasta/q file. Must be used in conjunction with <b>--reads_rev</b></dd> 
<dt><b>-r</b>, <b>--reads_rev</b> filename[.gz]</dt> 
<dd>Name of reverse reads fasta/q file. Must be used in conjunction with <b>--reads_fwd</b></dd> 
<dt><b>--fr</b> filename[.gz]</dt> 
<dd>Name of interleaved fasta/q file</dd> 
<dt><b>--keep_files</b></dt> 
<dd>Keep intermediate files (could be many!). Default is to delete all unnecessary files</dd> 
<dt><b>--contigs</b> filename[.gz]</dt> 
<dd>Fasta file of contigs to be extended. Incompatible with <b>--reference</b></dd> 
<dt><b>--reference</b> filename[.gz]</dt> 
<dd>EXPERIMENTAL! This option is EXPERIMENTAL, not recommended, and has not been tested! Fasta file of reference genome, or parts thereof. IVA will try to assemble one contig per sequence in this file. Incompatible with <b>--contigs</b></dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Be verbose by printing messages to stdout. Use up to three times for increasing verbosity.</dd>
</dl> <h3>SMALT mapping options:</h3>
<dl> 
<dt><b>-k</b>, <b>--smalt_k</b> INT</dt> 
<dd>kmer hash length in SMALT (the <b>-k</b> option in smalt index) [19]</dd> 
<dt><b>-s</b>, <b>--smalt_s</b> INT</dt> 
<dd>kmer hash step size in SMALT (the <b>-s</b> option in smalt index) [11]</dd> 
<dt><b>-y</b>, <b>--smalt_id</b> FLOAT</dt> 
<dd>Minimum identity threshold for mapping to be reported (the <b>-y</b> option in smalt map) [0.5]</dd>
</dl> <h3>Contig options:</h3>
<dl> 
<dt><b>--ctg_first_trim</b> INT</dt> 
<dd>Number of bases to trim off the end of every contig before extending for the first time [25]</dd> 
<dt><b>--ctg_iter_trim</b> INT</dt> 
<dd>During iterative extension, number of bases to trim off the end of a contig when extension fails (then try extending again) [10]</dd> 
<dt><b>--ext_min_cov</b> INT</dt> 
<dd>Minimum kmer depth needed to use that kmer to extend a contig [10]</dd> 
<dt><b>--ext_min_ratio</b> FLOAT</dt> 
<dd>Sets N, where kmer for extension must be at least N times more abundant than next most common kmer [4]</dd> 
<dt><b>--ext_max_bases</b> INT</dt> 
<dd>Maximum number of bases to try to extend on each iteration [100]</dd> 
<dt><b>--ext_min_clip</b> INT</dt> 
<dd>Set minimum number of bases soft clipped off a read for those bases to be used for extension [3]</dd> 
<dt><b>--max_contigs</b> INT</dt> 
<dd>Maximum number of contigs allowed in the assembly. No more seeds generated if the cutoff is reached [50]</dd>
</dl> <h3>Seed generation options:</h3>
<dl> 
<dt><b>--make_new_seeds</b></dt> 
<dd>When no more contigs can be extended, generate a new seed. This is forced to be true when <b>--contigs</b> is not used</dd> 
<dt><b>--seed_start_length</b> INT</dt> 
<dd>When making a seed sequence, use the most common kmer of this length. Default is to use the minimum of (median read length, 95). Warning: it is not recommended to set this higher than 95</dd> 
<dt><b>--seed_stop_length</b> INT</dt> 
<dd>Stop extending seed using perfect matches from reads when this length is reached. Future extensions are then made by treating the seed as a contig [0.9*max_insert]</dd> 
<dt><b>--seed_min_kmer_cov</b> INT</dt> 
<dd>Minimum kmer coverage of initial seed [25]</dd> 
<dt><b>--seed_max_kmer_cov</b> INT</dt> 
<dd>Maximum kmer coverage of initial seed [1000000]</dd> 
<dt><b>--seed_ext_max_bases</b> INT</dt> 
<dd>Maximum number of bases to try to extend on each iteration [50]</dd> 
<dt><b>--seed_overlap_length</b> INT</dt> 
<dd>Number of overlapping bases needed between read and seed to use that read to extend [seed_start_length]</dd> 
<dt><b>--seed_ext_min_cov</b> INT</dt> 
<dd>Minimum kmer depth needed to use that kmer to extend a contig [10]</dd> 
<dt><b>--seed_ext_min_ratio</b> FLOAT</dt> 
<dd>Sets N, where kmer for extension must be at least N times more abundant than next most common kmer [4]</dd>
</dl> <h3>Read trimming options:</h3>
<dl> 
<dt><b>--trimmomatic</b> FILENAME</dt> 
<dd>Provide location of trimmomatic.jar file to enable read trimming. Required if <b>--adapters</b> used</dd> 
<dt><b>--trimmo_qual</b> STRING</dt> 
<dd>Trimmomatic options used to quality trim reads [LEADING:10 TRAILING:10 SLIDINGWINDOW:4:20]</dd> 
<dt><b>--adapters</b> FILENAME</dt> 
<dd>Fasta file of adapter sequences to be trimmed off reads. If used, must also use <b>--trimmomatic</b>. Default is file of adapters supplied with IVA</dd> 
<dt><b>--min_trimmed_length</b> INT</dt> 
<dd>Minimum length of read after trimming [50]</dd> 
<dt><b>--pcr_primers</b> FILENAME</dt> 
<dd>FASTA file of primers. The first perfect match found to a sequence in the primers file will be trimmed off the start of each read. This is run after trimmomatic (if <b>--trimmomatic</b> used)</dd>
</dl> <h3>Other options:</h3>
<dl> 
<dt><b>-i</b>, <b>--max_insert</b> INT</dt> 
<dd>Maximum insert size (includes read length). Reads with inferred insert size more than the maximum will not be used to extend contigs [800]</dd> 
<dt><b>-t</b>, <b>--threads</b> INT</dt> 
<dd>Number of threads to use [1]</dd> 
<dt><b>--kmc_onethread</b></dt> 
<dd>Force kmc to use one thread. By default the value of <b>-t</b>/--threads is used when running kmc</dd> 
<dt><b>--strand_bias</b> FLOAT in [0,0.5]</dt> 
<dd>Set strand bias cutoff of mapped reads when trimming contig ends, in the interval [0,0.5]. A value of x means that a base needs min(fwd_depth, rev_depth) / total_depth &lt;= x. The only time this should be used is with libraries with overlapping reads (ie fragment length &lt; 2*read length), and even then, it can make results worse. If used, try a low value like 0.1 first [0]</dd> 
<dt><b>--test</b></dt> 
<dd>Run using built in test data. All other options will be ignored, except the mandatory output directory, and <b>--trimmomatic</b> and <b>--threads</b> can be also be used</dd> 
<dt><b>--test_data_dir</b> DIRECTORY</dt> 
<dd>Directory containing test data (reads_1.fq.gz, reads_2.fq.gz, hiv_pcr_primers.fa). Only used with <b>--test</b>. Default is to look for the data bundled with the installed iva package</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd>
</dl>

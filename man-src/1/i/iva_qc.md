---
title: "iva_qc(1)"
name: "iva_qc"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iva_qc/"
description: "iva_qc – compare an assembly to a reference"
---

<p>iva_qc – compare an assembly to a reference</p> <h2>DESCRIPTION</h2>
<p>usage: iva_qc [options] {(<b>-f</b> &lt;reads_1.fq&gt; <b>-r</b> &lt;reads_2.fq&gt;) | <b>--fr</b> reads.fq} {(<b>--embl_dir</b> | <b>--ref_db</b>) &lt;directory&gt;} &lt;assembly.fasta&gt; &lt;prefix of output files&gt;</p> <h3>positional arguments:</h3>
<dl> 
<dt>assembly.fasta</dt> 
<dd>Name of assembly fasta file to be compared to reference</dd> 
<dt>prefix of output files</dt> 
<dd>Prefix to use for name of all output files</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl> <h3>Reference options (REQUIRED: either --embl_dir or --ref_db):</h3>
<dl> 
<dt><b>--embl_dir</b> Directory</dt> 
<dd>Directory of reference EMBL files. If not used, must use <b>--ref_db</b></dd> 
<dt><b>--ref_db</b> Directory</dt> 
<dd>Directory of database made by iva_qc_make_db. If not used, must use <b>--embl_dir</b></dd>
</dl> <h3>Reads options (REQUIRED: either --fr, or (-f and -r)):</h3>
<dl> 
<dt><b>-f</b>, <b>--reads_fwd</b> filename[.gz]</dt> 
<dd>Name of forwards reads fasta or fastq file. Must be used with <b>--reads_rev</b></dd> 
<dt><b>-r</b>, <b>--reads_rev</b> filename[.gz]</dt> 
<dd>Name of reverse reads fasta or fastq file. Must be used with <b>--reads_rev</b></dd> 
<dt><b>--fr</b> filename[.gz]</dt> 
<dd>Name of interleaved fasta/q file</dd>
</dl> <h3>MUMmer options:</h3>
<dl> 
<dt><b>--cds_min_hit_length</b> INT</dt> 
<dd>Minimum hit length when running nucmer of CDS sequences against contigs [30]</dd> 
<dt><b>--cds_min_hit_id</b> FLOAT</dt> 
<dd>Minimum hit percent identity when running nucmer of CDS sequences against contigs [80]</dd> 
<dt><b>--ctg_min_hit_length</b> INT</dt> 
<dd>Minimum hit length when running nucmer of contigs against reference [100]</dd> 
<dt><b>--ctg_min_hit_id</b> FLOAT</dt> 
<dd>Minimum hit percent identity when running nucmer of contigs against reference [80]</dd>
</dl> <h3>SMALT mapping options:</h3>
<dl> 
<dt><b>-k</b>, <b>--smalt_k</b> INT</dt> 
<dd>kmer hash length in SMALT (the <b>-k</b> option in smalt index) [15]</dd> 
<dt><b>-s</b>, <b>--smalt_s</b> INT</dt> 
<dd>kmer hash step size in SMALT (the <b>-s</b> option in smalt index) [3]</dd> 
<dt><b>-y</b>, <b>--smalt_id</b> FLOAT</dt> 
<dd>Minimum identity threshold for mapping to be reported (the <b>-y</b> option in smalt map) [0.5]</dd>
</dl> <h3>External tools:</h3>
<dl> 
<dt><b>--gage_minid</b> INT in [0,100]</dt> 
<dd>Minimum percent identity used when GAGE runs nucmer [80]</dd> 
<dt><b>--kraken_preload</b></dt> 
<dd>Use the <b>--preload</b> option when running kraken</dd> 
<dt><b>--ratt_config</b> filename</dt> 
<dd>Specify your own RATT config file [None]</dd>
</dl> <h3>Other options:</h3>
<dl> 
<dt><b>--ctg_layout_plot_title</b> STRING</dt> 
<dd>Title to use in contig layout plot [IVA QC contig layout and read depth]</dd> 
<dt><b>--min_ref_cov</b> INT</dt> 
<dd>Minimum read coverage of the reference, on each strand, to count as OK coverage [5]</dd> 
<dt><b>--noclean</b></dt> 
<dd>Do not clean temporary files</dd> 
<dt><b>--threads</b> INT</dt> 
<dd>Number of threads to use [1]</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd>
</dl>
<p>You must supply reads in one of two ways: 1) both <b>--reads_fwd</b> and <b>--reads_rev</b>; or 2) <b>--fr</b>. Also, you must either supply a reference with <b>--embl_dir</b>, or choose one automatically from a database with <b>--ref_db</b>.</p>

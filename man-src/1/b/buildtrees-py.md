---
title: "BuildTrees.py(1)"
name: "buildtrees-py"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildtrees-py/"
description: "BuildTrees.py – Repertoire clonal assignment toolkit (Python 3)"
---

<p>BuildTrees.py – Repertoire clonal assignment toolkit (Python 3)</p> <h2>DESCRIPTION</h2>
<p><i>/usr/bin/BuildTrees</i>.py:488: SyntaxWarning: &quot;is&quot; with a literal. Did you mean &quot;==&quot;?</p>
<dl> 
 
<dd>if germline is &quot;&quot;:</dd>
</dl>
<p><i>/usr/bin/BuildTrees</i>.py:543: SyntaxWarning: &quot;is&quot; with a literal. Did you mean &quot;==&quot;?</p>
<dl> 
 
<dd>if ngermline is &quot;&quot;:</dd>
</dl>
<p><i>/usr/bin/BuildTrees</i>.py:801: SyntaxWarning: &quot;is not&quot; with a literal. Did you mean &quot;!=&quot;?</p>
<dl> 
 
<dd>if regions[&quot;cdr3_imgt&quot;] is not &quot;&quot; and regions[&quot;cdr3_imgt&quot;] is not None:</dd>
</dl>
<p><i>/usr/bin/BuildTrees</i>.py:827: SyntaxWarning: &quot;is not&quot; with a literal. Did you mean &quot;!=&quot;?</p>
<dl> 
 
<dd>elif regions[&quot;fwr3_imgt&quot;] is not &quot;&quot; and regions[&quot;fwr3_imgt&quot;] is not None:</dd>
</dl>
<p>usage: BuildTrees.py [--version] [-h] <b>-d</b> DB_FILES [DB_FILES ...]</p>
<dl> 
<dt>[--outdir OUT_DIR] [--outname OUT_NAME] [--log LOG_FILE]</dt> 
<dd>[--failed] [--format {airr,changeo}] [--collapse] [--ncdr3] [--nmask] [--md META_DATA [META_DATA ...]] [--clones TARGET_CLONES [TARGET_CLONES ...]] [--minseq MIN_SEQ] [--sample SAMPLE_DEPTH] [--append APPEND [APPEND ...]] [--igphyml] [--nproc NPROC] [--clean {none,all}] [--optimize {n,r,l,lr,tl,tlr}] [--omega {e,ce,e,e,ce,e,e,ce,ce,ce}] [-t {e,ce}] [--motifs MOTIFS] [--hotness HOTNESS] [--oformat {tab,txt}] [--nohlp] [--asr ASR]</dd>
</dl>
<p>Converts TSV files into IgPhyML input files</p> <h3>help:</h3>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl> <h3>standard arguments:</h3>
<dl> 
<dt><b>-d</b> DB_FILES [DB_FILES ...]</dt> 
<dd>A list of tab delimited database files. (default: None)</dd> 
<dt><b>--outdir</b> OUT_DIR</dt> 
<dd>Specify to changes the output directory to the location specified. The input file directory is used if this is not specified. (default: None)</dd> 
<dt><b>--outname</b> OUT_NAME</dt> 
<dd>Changes the prefix of the successfully processed output file to the string specified. May not be specified with multiple input files. (default: None)</dd> 
<dt><b>--log</b> LOG_FILE</dt> 
<dd>Specify to write verbose logging to a file. May not be specified with multiple input files. (default: None)</dd> 
<dt><b>--failed</b></dt> 
<dd>If specified create files containing records that fail processing. (default: False)</dd> 
<dt><b>--format</b> {airr,changeo}</dt> 
<dd>Specify input and output format. (default: airr)</dd>
</dl> <h3>sequence processing arguments:</h3>
<dl> 
<dt><b>--collapse</b></dt> 
<dd>If specified, collapse identical sequences before exporting to fasta. (default: False)</dd> 
<dt><b>--ncdr3</b></dt> 
<dd>If specified, remove CDR3 from all sequences. (default: False)</dd> 
<dt><b>--nmask</b></dt> 
<dd>If specified, do not attempt to mask split codons. (default: False)</dd> 
<dt><b>--md</b> META_DATA [META_DATA ...]</dt> 
<dd>List of fields to containing metadata to include in output fasta file sequence headers. (default: None)</dd> 
<dt><b>--clones</b> TARGET_CLONES [TARGET_CLONES ...]</dt> 
<dd>List of clone IDs to output, if specified. (default: None)</dd> 
<dt><b>--minseq</b> MIN_SEQ</dt> 
<dd>Minimum number of data sequences. Any clones with fewer than the specified number of sequences will be excluded. (default: 1)</dd> 
<dt><b>--sample</b> SAMPLE_DEPTH</dt> 
<dd>Depth of reads to be subsampled (before deduplication). (default: <b>-1</b>)</dd> 
<dt><b>--append</b> APPEND [APPEND ...]</dt> 
<dd>List of columns to append to sequence ID to ensure uniqueness. (default: None)</dd>
</dl> <h3>IgPhyML arguments (see igphyml -h for details):</h3>
<dl> 
<dt><b>--igphyml</b></dt> 
<dd>Run IgPhyML on output? (default: False)</dd> 
<dt><b>--nproc</b> NPROC</dt> 
<dd>Number of threads to parallelize IgPhyML across. (default: 1)</dd> 
<dt><b>--clean</b> {none,all}</dt> 
<dd>Delete intermediate files? none: leave all intermediate files; all: delete all intermediate files. (default: none)</dd> 
<dt><b>--optimize</b> {n,r,l,lr,tl,tlr}</dt> 
<dd>Optimize combination of topology (t) branch lengths (l) and parameters (r), or nothing (n), for IgPhyML. (default: lr)</dd> 
<dt><b>--omega</b> {e,ce,e,e,ce,e,e,ce,ce,ce}</dt> 
<dd>Omega parameters to estimate for FWR,CDR respectively: e = estimate, ce = estimate + confidence interval (default: e,e)</dd> 
<dt><b>-t</b> {e,ce}</dt> 
<dd>Kappa parameters to estimate: e = estimate, ce = estimate + confidence interval (default: e)</dd> 
<dt><b>--motifs</b> MOTIFS</dt> 
<dd>Which motifs to estimate mutability. (default: WRC_2:0,GYW_0:1,WA_1:2,TW_0:3,SYC_2:4,GRS_0:5)</dd> 
<dt><b>--hotness</b> HOTNESS</dt> 
<dd>Mutability parameters to estimate: e = estimate, ce = estimate + confidence interval (default: e,e,e,e,e,e)</dd> 
<dt><b>--oformat</b> {tab,txt}</dt> 
<dd>IgPhyML output format. (default: tab)</dd> 
<dt><b>--nohlp</b></dt> 
<dd>Don't run HLP model? (default: False)</dd> 
<dt><b>--asr</b> ASR</dt> 
<dd>Ancestral sequence reconstruction interval (0-1). (default: <b>-1</b>)</dd>
</dl> <h3>output files:</h3>
<dl> 
 
<dd>&lt;folder&gt;</dd> 
 
<dd>folder containing fasta and partition files for each clone.</dd> 
 
<dd>lineages</dd> 
 
<dd>successfully processed records.</dd> 
 
<dd>lineages-fail</dd> 
 
<dd>database records failed processing.</dd> 
 
<dd>igphyml-pass</dd> 
 
<dd>parameter estimates and lineage trees from running IgPhyML, if specified</dd>
</dl> <h3>required fields:</h3>
<dl> 
 
<dd>sequence_id, sequence, sequence_alignment, germline_alignment_d_mask or germline_alignment, v_call, j_call, clone_id, v_sequence_start</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Nilesh Patra for the Debian distribution and <br/> can be used for any other usage of the program.</p>

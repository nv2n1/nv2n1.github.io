---
title: "mCaller(1)"
name: "mcaller"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mcaller/"
description: "mCaller.py – find methylation in nanopore reads"
---

<p>mCaller.py – find methylation in nanopore reads</p> <h2>DESCRIPTION</h2>
<p><i>/usr/lib/python3/dist-packages/joblib/_multiprocessing_helpers</i>.py:53: UserWarning: [Errno 13] Permission denied. joblib will operate in serial mode</p>
<dl> 
<dt>warnings.warn('%s.</dt> 
<dd>joblib will operate in serial mode' % (e,))</dd>
</dl>
<p>usage: mCaller [-h] (<b>-p</b> POSITIONS | <b>-m</b> MOTIF) <b>-r</b> REFERENCE <b>-e</b> TSV <b>-f</b> FASTQ</p>
<dl> 
 
<dd>[-t THREADS] [-b BASE] [-n NUM_VARIABLES] [--train] [--training_tsv TRAINING_TSV] [-d MODELFILE] [-s SKIP_THRESH] [-q QUAL_THRESH] [-c CLASSIFIER] [--plot_training] [-v]</dd>
</dl>
<p>Classify bases as methylated or unmethylated</p> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-p</b> POSITIONS, <b>--positions</b> POSITIONS</dt> 
<dd>file with a list of positions at which to classify bases (must be formatted as space- or tab-separated file with chromosome, position, strand, and label if training)</dd> 
<dt><b>-m</b> MOTIF, <b>--motif</b> MOTIF</dt> 
<dd>classify every base of type <b>--base</b> in the motif specified instead (can be single one-mer)</dd> 
<dt><b>-r</b> REFERENCE, <b>--reference</b> REFERENCE</dt> 
<dd>fasta file with reference aligned to</dd> 
<dt><b>-e</b> TSV, <b>--tsv</b> TSV</dt> 
<dd>tsv file with nanopolish event alignment</dd> 
<dt><b>-f</b> FASTQ, <b>--fastq</b> FASTQ</dt> 
<dd>fastq file with nanopore reads</dd> 
<dt><b>-t</b> THREADS, <b>--threads</b> THREADS</dt> 
<dd>specify number of processes (default = 1)</dd> 
<dt><b>-b</b> BASE, <b>--base</b> BASE</dt> 
<dd>bases to classify as methylated or unmethylated (A or C, default A)</dd> 
<dt><b>-n</b> NUM_VARIABLES, <b>--num_variables</b> NUM_VARIABLES</dt> 
<dd>change the length of the context used to classify (default of 6 variables corresponds to 11-mer context (6*2-1))</dd> 
<dt><b>--train</b></dt> 
<dd>train a new model (requires labels in positions file)</dd> 
<dt><b>--training_tsv</b> TRAINING_TSV</dt> 
<dd>mCaller output file for training</dd> 
<dt><b>-d</b> MODELFILE, <b>--modelfile</b> MODELFILE</dt> 
<dd>model file name</dd> 
<dt><b>-s</b> SKIP_THRESH, <b>--skip_thresh</b> SKIP_THRESH</dt> 
<dd>number of skips to allow within an observation (default 0)</dd> 
<dt><b>-q</b> QUAL_THRESH, <b>--qual_thresh</b> QUAL_THRESH</dt> 
<dd>quality threshold for reads (default none)</dd> 
<dt><b>-c</b> CLASSIFIER, <b>--classifier</b> CLASSIFIER</dt> 
<dd>use alternative classifier: options = NN (default), RF, LR, or NBC (non-default may significantly increase runtime)</dd> 
<dt><b>--plot_training</b></dt> 
<dd>plot probabilities distributions for training positions (requires labels in positions file and <b>--train</b>)</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>print version</dd>
</dl>

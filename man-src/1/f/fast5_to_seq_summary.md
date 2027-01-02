---
title: "Fast5_to_seq_summary(1)"
name: "fast5_to_seq_summary"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fast5_to_seq_summary/"
description: "Fast5_to_seq_summary – generate a sequencing summary like file from a directory containing Fast5 files"
---

<p>Fast5_to_seq_summary – generate a sequencing summary like file from a directory containing Fast5 files</p> <h2>DESCRIPTION</h2>
<p>usage: Fast5_to_seq_summary [-h] [--version] <b>--fast5_dir</b> FAST5_DIR</p>
<dl> 
<dt><b>--seq_summary_fn</b> SEQ_SUMMARY_FN</dt> 
<dd>[--max_fast5 MAX_FAST5] [--threads THREADS] [--basecall_id BASECALL_ID] [--fields FIELDS [FIELDS ...]] [--include_path] [--verbose_level VERBOSE_LEVEL]</dd>
</dl>
<p>Fast5_to_seq_summary generate a sequencing summary like file from a directory containing Fast5 files</p> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--version</b>, <b>-v</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>--fast5_dir</b> FAST5_DIR, <b>-f</b> FAST5_DIR</dt> 
<dd>Directory containing fast5 files. Can contain multiple subdirectories</dd> 
<dt><b>--seq_summary_fn</b> SEQ_SUMMARY_FN, <b>-s</b> SEQ_SUMMARY_FN</dt> 
<dd>path of the summary sequencing file where to write the data extracted from the fast5 files</dd> 
<dt><b>--max_fast5</b> MAX_FAST5</dt> 
<dd>Maximum number of file to try to parse. 0 to deactivate (default: 0)</dd> 
<dt><b>--threads</b> THREADS, <b>-t</b> THREADS</dt> 
<dd>Total number of threads to use. 1 thread is used for the reader and 1 for the writer. Minimum 3 (default: 4)</dd> 
<dt><b>--basecall_id</b> BASECALL_ID</dt> 
<dd>id of the basecalling group. By default leave to 0, but if you perform multiple basecalling on the same fast5 files, this can be used to indicate the corresponding group (1, 2 ...) (default: 0)</dd> 
<dt><b>--fields</b> FIELDS [FIELDS ...]</dt> 
<dd>list of field names corresponding to attributes to try to fetch from the fast5 files (default: ['read_id', 'run_id', 'channel', 'start_time', 'sequence_length_template', 'mean_qscore_template', 'calibration_strand_genome_template', 'barcode_arrangement'])</dd> 
<dt><b>--include_path</b></dt> 
<dd>If given, the absolute path to the corresponding file is added in an extra column (default: False)</dd> 
<dt><b>--verbose_level</b> VERBOSE_LEVEL</dt> 
<dd>Level of verbosity, from 2 (Chatty) to 0 (Nothing) (default: 0)</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Nilesh Patra for the Debian distribution and <br/> can be used for any other usage of the program.</p>

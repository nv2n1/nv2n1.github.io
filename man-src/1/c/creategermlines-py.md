---
title: "CreateGermlines.py(1)"
name: "creategermlines-py"
section: "1"
letter: "c"
url: "/docs/linux/man/1-creategermlines-py/"
description: "CreateGermlines.py – Repertoire clonal assignment toolkit (Python 3)"
---

<p>CreateGermlines.py – Repertoire clonal assignment toolkit (Python 3)</p> <h2>DESCRIPTION</h2>
<p>usage: CreateGermlines.py [--version] [-h] <b>-d</b> DB_FILES [DB_FILES ...]</p>
<dl> 
<dt>[-o OUT_FILES [OUT_FILES ...]] [--outdir OUT_DIR]</dt> 
<dd>[--outname OUT_NAME] [--log LOG_FILE] [--failed] [--format {airr,changeo}] <b>-r</b> REFERENCES [REFERENCES ...] [-g {full,dmask,vonly,regions} [{full,dmask,vonly,regions} ...]] [--cloned] [--sf SEQ_FIELD] [--vf V_FIELD] [--df D_FIELD] [--jf J_FIELD] [--cf CLONE_FIELD]</dd>
</dl>
<p>Reconstructs germline sequences from alignment data</p> <h3>help:</h3>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl> <h3>standard arguments:</h3>
<dl> 
<dt><b>-d</b> DB_FILES [DB_FILES ...]</dt> 
<dd>A list of tab delimited database files. (default: None)</dd> 
<dt><b>-o</b> OUT_FILES [OUT_FILES ...]</dt> 
<dd>Explicit output file name. Note, this argument cannot be used with the <b>--failed</b>, <b>--outdir</b>, or <b>--outname</b> arguments. If unspecified, then the output filename will be based on the input filename(s). (default: None)</dd> 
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
</dl> <h3>germline construction arguments:</h3>
<dl> 
<dt><b>-r</b> REFERENCES [REFERENCES ...]</dt> 
<dd>List of folders and/or fasta files (with .fasta, .fna or .fa extension) with germline sequences. When using the default Change-O sequence and coordinate fields, these reference sequences must contain IMGT-numbering spacers (gaps) in the V segment. Alternative numbering schemes, or no numbering, may work for alternative sequence and coordinate definitions that define a valid alignment, but a warning will be issued. (default: None)</dd> 
<dt><b>-g</b> {full,dmask,vonly,regions} [{full,dmask,vonly,regions} ...]</dt> 
<dd>Specify type(s) of germlines to include full germline, germline with D segment masked, or germline for V segment only. (default: ['dmask'])</dd> 
<dt><b>--cloned</b></dt> 
<dd>Specify to create only one germline per clone. Note, if allele calls are ambiguous within a clonal group, this will place the germline call used for the entire clone within the germline_v_call, germline_d_call and germline_j_call fields. (default: False)</dd> 
<dt><b>--sf</b> SEQ_FIELD</dt> 
<dd>Field containing the aligned sequence. Defaults to sequence_alignment (airr) or SEQUENCE_IMGT (changeo). (default: None)</dd> 
<dt><b>--vf</b> V_FIELD</dt> 
<dd>Field containing the germline V segment call. Defaults to v_call (airr) or V_CALL (changeo). (default: None)</dd> 
<dt><b>--df</b> D_FIELD</dt> 
<dd>Field containing the germline D segment call. Defaults to d_call (airr) or D_CALL (changeo). (default: None)</dd> 
<dt><b>--jf</b> J_FIELD</dt> 
<dd>Field containing the germline J segment call. Defaults to j_call (airr) or J_CALL (changeo). (default: None)</dd> 
<dt><b>--cf</b> CLONE_FIELD</dt> 
<dd>Field containing clone identifiers. Ignored if <b>--cloned</b> is not also specified. Defaults to clone_id (airr) or CLONE (changeo). (default: None)</dd>
</dl> <h3>output files:</h3>
<dl> 
 
<dd>germ-pass</dd> 
 
<dd>database with assigned germline sequences.</dd> 
 
<dd>germ-fail</dd> 
 
<dd>database with records failing germline assignment.</dd>
</dl> <h3>required fields:</h3>
<dl> 
 
<dd>sequence_id, sequence_alignment, v_call, d_call, j_call, v_sequence_start, v_sequence_end, v_germline_start, v_germline_end, d_sequence_start, d_sequence_end, d_germline_start, d_germline_end, j_sequence_start, j_sequence_end, j_germline_start, j_germline_end, np1_length, np2_length</dd>
</dl> <h3>optional fields:</h3>
<dl> 
 
<dd>n1_length, n2_length, p3v_length, p5d_length, p3d_length, p5j_length, clone_id</dd>
</dl> <h3>output fields:</h3>
<dl> 
 
<dd>germline_v_call, germline_d_call, germline_j_call, germline_alignment, germline_alignment_d_mask, germline_alignment_v_region, germline_regions,</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Nilesh Patra for the Debian distribution and <br/> can be used for any other usage of the program.</p>

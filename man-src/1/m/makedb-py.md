---
title: "MakeDb.py(1)"
name: "makedb-py"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makedb-py/"
description: "MakeDb.py – Repertoire clonal assignment toolkit (Python 3)"
---

<p>MakeDb.py – Repertoire clonal assignment toolkit (Python 3)</p> <h2>DESCRIPTION</h2>
<p>usage: MakeDb.py [--version] [-h] ...</p>
<p>Create tab-delimited database file to store sequence alignment information</p> <h3>help:</h3>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl> <h3>subcommands:</h3>
<dl> 
 
<dd>Aligner used</dd>
</dl>
<dl> 
<dt>igblast</dt> 
<dd>Process igblastn output.</dd>
<dd>igblast-aa</dd> 
 
<dd>Process igblastp output.</dd></dl>
<dl> 
<dt>imgt</dt> 
<dd>Process IMGT/HighV-Quest output (does not work with V-QUEST).</dd> 
<dt>ihmm</dt> 
<dd>Process iHMMune-Align output.</dd>
</dl> <h3>output files:</h3>
<dl> 
 
<dd>db-pass</dd> 
 
<dd>database of alignment records with functionality information, V and J calls, and a junction region.</dd> 
 
<dd>db-fail</dd> 
 
<dd>database with records that fail due to no productivity information, no gene V assignment, no J assignment, or no junction region.</dd>
</dl> <h3>universal output fields:</h3>
<dl> 
 
<dd>sequence_id, sequence, sequence_alignment, germline_alignment, rev_comp, productive, stop_codon, vj_in_frame, locus, v_call, d_call, j_call, junction, junction_length, junction_aa, v_sequence_start, v_sequence_end, v_germline_start, v_germline_end, d_sequence_start, d_sequence_end, d_germline_start, d_germline_end, j_sequence_start, j_sequence_end, j_germline_start, j_germline_end, np1_length, np2_length, fwr1, fwr2, fwr3, fwr4, cdr1, cdr2, cdr3</dd>
</dl> <h3>imgt specific output fields:</h3>
<dl> 
 
<dd>n1_length, n2_length, p3v_length, p5d_length, p3d_length, p5j_length, d_frame, v_score, v_identity, d_score, d_identity, j_score, j_identity</dd>
</dl> <h3>igblast specific output fields:</h3>
<dl> 
 
<dd>v_score, v_identity, v_support, v_cigar, d_score, d_identity, d_support, d_cigar, j_score, j_identity, j_support, j_cigar</dd>
</dl> <h3>ihmm specific output fields:</h3>
<dl> 
 
<dd>vdj_score</dd>
</dl> <h3>10X specific output fields:</h3>
<dl> 
 
<dd>cell_id, c_call, consensus_count, umi_count, v_call_10x, d_call_10x, j_call_10x, junction_10x, junction_10x_aa</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Nilesh Patra for the Debian distribution and <br/> can be used for any other usage of the program.</p>

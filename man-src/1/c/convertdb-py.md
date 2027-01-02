---
title: "ConvertDb.py(1)"
name: "convertdb-py"
section: "1"
letter: "c"
url: "/docs/linux/man/1-convertdb-py/"
description: "ConvertDb.py – Repertoire clonal assignment toolkit (Python 3)"
---

<p>ConvertDb.py – Repertoire clonal assignment toolkit (Python 3)</p> <h2>DESCRIPTION</h2>
<p>usage: ConvertDb.py [--version] [-h] ...</p>
<p>Parses tab delimited database files</p> <h3>help:</h3>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl> <h3>subcommands:</h3>
<dl> 
 
<dd>Database operation</dd>
</dl>
<dl> 
<dt>airr</dt> 
<dd>Converts input to an AIRR TSV file.</dd> 
<dt>changeo</dt> 
<dd>Converts input into a Change-O TSV file.</dd> 
<dt>fasta</dt> 
<dd>Creates a fasta file from database records.</dd> 
<dt>baseline</dt> 
<dd>Creates a specially formatted fasta file from database records for input into the BASELINe website. The format groups clonally related sequences sequentially, with the germline sequence preceding each clone and denoted by headers starting with &quot;&gt;&gt;&quot;.</dd> 
<dt>genbank</dt> 
<dd>Creates files for GenBank/TLS submissions.</dd>
</dl> <h3>output files:</h3>
<dl> 
 
<dd>airr</dd> 
 
<dd>AIRR formatted database files.</dd> 
 
<dd>changeo</dd> 
 
<dd>Change-O formatted database files.</dd> 
 
<dd>sequences</dd> 
 
<dd>FASTA formatted sequences output from the subcommands fasta and clip.</dd> 
 
<dd>genbank</dd> 
 
<dd>feature tables and fasta files containing MiAIRR compliant input for tbl2asn.</dd>
</dl> <h3>required fields:</h3>
<dl> 
 
<dd>sequence_id, sequence, sequence_alignment, junction, v_call, d_call, j_call, v_germline_start, v_germline_end, v_sequence_start, v_sequence_end, d_sequence_start, d_sequence_end, j_sequence_start, j_sequence_end</dd>
</dl> <h3>optional fields:</h3>
<dl> 
 
<dd>germline_alignment, c_call, clone_id</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Nilesh Patra for the Debian distribution and <br/> can be used for any other usage of the program.</p>

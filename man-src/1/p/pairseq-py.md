---
title: "PairSeq.py(1)"
name: "pairseq-py"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pairseq-py/"
description: "PairSeq.py – Sorts and matches sequence records with matching coordinates across files"
---

<p>PairSeq.py – Sorts and matches sequence records with matching coordinates across files</p> <h2>DESCRIPTION</h2>
<p>usage: PairSeq.py [--version] [-h] <b>-1</b> SEQ_FILES_1 [SEQ_FILES_1 ...] <b>-2</b></p>
<dl> 
 
<dd>SEQ_FILES_2 [SEQ_FILES_2 ...] [--outdir OUT_DIR] [--outname OUT_NAME] [--failed] [--fasta] [--delim DELIMITER DELIMITER DELIMITER] [--1f FIELDS_1 [FIELDS_1 ...]] [--2f FIELDS_2 [FIELDS_2 ...]] [--act {min,max,sum,set,cat}] [--coord {illumina,solexa,sra,454,presto}]</dd>
</dl>
<p>Sorts and matches sequence records with matching coordinates across files</p> <h3>help:</h3>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl> <h3>standard arguments:</h3>
<dl> 
<dt><b>-1</b> SEQ_FILES_1 [SEQ_FILES_1 ...]</dt> 
<dd>An ordered list of FASTA/FASTQ files containing head/primary sequences. (default: None)</dd> 
<dt><b>-2</b> SEQ_FILES_2 [SEQ_FILES_2 ...]</dt> 
<dd>An ordered list of FASTA/FASTQ files containing tail/secondary sequences. (default: None)</dd> 
<dt><b>--outdir</b> OUT_DIR</dt> 
<dd>Specify to changes the output directory to the location specified. The input file directory is used if this is not specified. (default: None)</dd> 
<dt><b>--outname</b> OUT_NAME</dt> 
<dd>Changes the prefix of the successfully processed output file to the string specified. May not be specified with multiple input files. (default: None)</dd> 
<dt><b>--failed</b></dt> 
<dd>If specified create files containing records that fail processing. (default: False)</dd> 
<dt><b>--fasta</b></dt> 
<dd>Specify to force output as FASTA rather than FASTQ. (default: None)</dd> 
<dt><b>--delim</b> DELIMITER DELIMITER DELIMITER</dt> 
<dd>A list of the three delimiters that separate annotation blocks, field names and values, and values within a field, respectively. (default: ('|', '=', ','))</dd>
</dl> <h3>pairing arguments:</h3>
<dl> 
<dt><b>--1f</b> FIELDS_1 [FIELDS_1 ...]</dt> 
<dd>The annotation fields to copy from file 1 records into file 2 records. If a copied annotation already exists in a file 2 record, then the annotations copied from file 1 will be added to the front of the existing annotation. (default: None)</dd> 
<dt><b>--2f</b> FIELDS_2 [FIELDS_2 ...]</dt> 
<dd>The annotation fields to copy from file 2 records into file 1 records. If a copied annotation already exists in a file 1 record, then the annotations copied from file 2 will be added to the end of the existing annotation. (default: None)</dd> 
<dt><b>--act</b> {min,max,sum,set,cat}</dt> 
<dd>The collapse actions to take on all fields copied between files to combine duplicate fields into a single value. The actions &quot;min&quot;, &quot;max&quot;, &quot;sum&quot; perform the corresponding mathematical operation on numeric annotations. The action &quot;set&quot; collapses annotations into a comma delimited list of unique values. The action &quot;cat&quot; concatenates the values together into a single string. Only applies if the field already exists in the header before being copying from the other file. (default: None)</dd> 
<dt><b>--coord</b> {illumina,solexa,sra,454,presto}</dt> 
<dd>The format of the sequence identifier which defines shared coordinate information across mate pairs. (default: presto)</dd>
</dl> <h3>output files:</h3>
<dl> 
 
<dd>pair-pass</dd> 
 
<dd>successfully paired reads with modified annotations.</dd> 
 
<dd>pair-fail</dd> 
 
<dd>raw reads that could not be assigned to a mate-pair.</dd>
</dl> <h3>output annotation fields:</h3>
<dl> 
 
<dd>&lt;user defined&gt;</dd> 
 
<dd>annotation fields specified by the <b>--1f</b> or <b>--2f</b> arguments.</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>

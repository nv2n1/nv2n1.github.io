---
title: "CollapseSeq.py(1)"
name: "collapseseq-py"
section: "1"
letter: "c"
url: "/docs/linux/man/1-collapseseq-py/"
description: "CollapseSeq.py – emoves duplicate sequences from FASTA/FASTQ files"
---

<p>CollapseSeq.py – emoves duplicate sequences from FASTA/FASTQ files</p> <h2>DESCRIPTION</h2>
<p>usage: CollapseSeq.py [--version] [-h] <b>-s</b> SEQ_FILES [SEQ_FILES ...]</p>
<dl> 
<dt>[-o OUT_FILES [OUT_FILES ...]] [--outdir OUT_DIR]</dt> 
<dd>[--outname OUT_NAME] [--log LOG_FILE] [--failed] [--fasta] [--delim DELIMITER DELIMITER DELIMITER] [-n MAX_MISSING] [--uf UNIQ_FIELDS [UNIQ_FIELDS ...]] [--cf COPY_FIELDS [COPY_FIELDS ...]] [--act {min,max,sum,set} [{min,max,sum,set} ...]] [--inner] [--keepmiss] [--maxf MAX_FIELD | <b>--minf</b> MIN_FIELD]</dd>
</dl>
<p>Removes duplicate sequences from FASTA/FASTQ files</p> <h3>help:</h3>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl> <h3>standard arguments:</h3>
<dl> 
<dt><b>-s</b> SEQ_FILES [SEQ_FILES ...]</dt> 
<dd>A list of FASTA/FASTQ files containing sequences to process. (default: None)</dd> 
<dt><b>-o</b> OUT_FILES [OUT_FILES ...]</dt> 
<dd>Explicit output file name(s). Note, this argument cannot be used with the <b>--failed</b>, <b>--outdir</b>, or <b>--outname</b> arguments. If unspecified, then the output filename will be based on the input filename(s). (default: None)</dd> 
<dt><b>--outdir</b> OUT_DIR</dt> 
<dd>Specify to changes the output directory to the location specified. The input file directory is used if this is not specified. (default: None)</dd> 
<dt><b>--outname</b> OUT_NAME</dt> 
<dd>Changes the prefix of the successfully processed output file to the string specified. May not be specified with multiple input files. (default: None)</dd> 
<dt><b>--log</b> LOG_FILE</dt> 
<dd>Specify to write verbose logging to a file. May not be specified with multiple input files. (default: None)</dd> 
<dt><b>--failed</b></dt> 
<dd>If specified create files containing records that fail processing. (default: False)</dd> 
<dt><b>--fasta</b></dt> 
<dd>Specify to force output as FASTA rather than FASTQ. (default: None)</dd> 
<dt><b>--delim</b> DELIMITER DELIMITER DELIMITER</dt> 
<dd>A list of the three delimiters that separate annotation blocks, field names and values, and values within a field, respectively. (default: ('|', '=', ','))</dd>
</dl> <h3>collapse arguments:</h3>
<dl> 
<dt><b>-n</b> MAX_MISSING</dt> 
<dd>Maximum number of missing nucleotides to consider for collapsing sequences. A sequence will be considered undetermined if it contains too many missing nucleotides. (default: 0)</dd> 
<dt><b>--uf</b> UNIQ_FIELDS [UNIQ_FIELDS ...]</dt> 
<dd>Specifies a set of annotation fields that must match for sequences to be considered duplicates. (default: None)</dd> 
<dt><b>--cf</b> COPY_FIELDS [COPY_FIELDS ...]</dt> 
<dd>Specifies a set of annotation fields to copy into the unique sequence output. (default: None)</dd> 
<dt><b>--act</b> {min,max,sum,set} [{min,max,sum,set} ...]</dt> 
<dd>List of actions to take for each copy field which defines how each annotation will be combined into a single value. The actions &quot;min&quot;, &quot;max&quot;, &quot;sum&quot; perform the corresponding mathematical operation on numeric annotations. The action &quot;set&quot; collapses annotations into a comma delimited list of unique values. (default: None)</dd> 
<dt><b>--inner</b></dt> 
<dd>If specified, exclude consecutive missing characters at either end of the sequence. (default: False)</dd> 
<dt><b>--keepmiss</b></dt> 
<dd>If specified, sequences with more missing characters than the threshold set by the <b>-n</b> parameter will be written to the unique sequence output file with a DUPCOUNT=1 annotation. If not specified, such sequences will be written to a separate file. (default: False)</dd> 
<dt><b>--maxf</b> MAX_FIELD</dt> 
<dd>Specify the field whose maximum value determines the retained sequence; mutually exclusive with <b>--minf</b>. (default: None)</dd> 
<dt><b>--minf</b> MIN_FIELD</dt> 
<dd>Specify the field whose minimum value determines the retained sequence; mutually exclusive with <b>--minf</b>. (default: None)</dd>
</dl> <h3>output files:</h3>
<dl> 
 
<dd>collapse-unique</dd> 
 
<dd>unique sequences. Contains one representative from each set of duplicate sequences. The retained representative is determined by user defined criteria.</dd> 
 
<dd>collapse-duplicate</dd> 
 
<dd>raw reads which are duplicates of the sequences retained in the collapse-unique file.</dd> 
 
<dd>collapse-undetermined</dd> 
 
<dd>raw reads which were excluded from consideration due to having too many N characters in the sequence.</dd>
</dl> <h3>output annotation fields:</h3>
<dl> 
 
<dd>DUPCOUNT</dd> 
 
<dd>total number of sequences within the set of duplicates for each retained unique sequence. Meaning, the copy number of each unique sequence within the data file.</dd> 
 
<dd>&lt;user defined&gt;</dd> 
 
<dd>annotation fields specified by the <b>--cf</b> parameter.</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>

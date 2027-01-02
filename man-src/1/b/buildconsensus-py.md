---
title: "BuildConsensus.py(1)"
name: "buildconsensus-py"
section: "1"
letter: "b"
url: "/docs/linux/man/1-buildconsensus-py/"
description: "BuildConsensus.py – Builds a consensus sequence for each set of input sequences"
---

<p>BuildConsensus.py – Builds a consensus sequence for each set of input sequences</p> <h2>DESCRIPTION</h2>
<p>usage: BuildConsensus.py [--version] [-h] <b>-s</b> SEQ_FILES [SEQ_FILES ...]</p>
<dl> 
<dt>[-o OUT_FILES [OUT_FILES ...]] [--outdir OUT_DIR]</dt> 
<dd>[--outname OUT_NAME] [--log LOG_FILE] [--failed] [--fasta] [--delim DELIMITER DELIMITER DELIMITER] [--nproc NPROC] [-n MIN_COUNT] [--bf BARCODE_FIELD] [-q MIN_QUAL] [--freq MIN_FREQ] [--maxgap MAX_GAP] [--pf PRIMER_FIELD] [--prcons PRIMER_FREQ] [--cf COPY_FIELDS [COPY_FIELDS ...]] [--act {min,max,sum,set,majority} [{min,max,sum,set,majority} ...]] [--dep] [--maxdiv MAX_DIVERSITY | <b>--maxerror</b> MAX_ERROR]</dd>
</dl>
<p>Builds a consensus sequence for each set of input sequences</p> <h3>help:</h3>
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
<dt><b>--nproc</b> NPROC</dt> 
<dd>The number of simultaneous computational processes to execute (CPU cores to utilized). (default: 4)</dd>
</dl> <h3>consensus generation arguments:</h3>
<dl> 
<dt><b>-n</b> MIN_COUNT</dt> 
<dd>The minimum number of sequences needed to define a valid consensus. (default: 1)</dd> 
<dt><b>--bf</b> BARCODE_FIELD</dt> 
<dd>Position of description barcode field to group sequences by. (default: BARCODE)</dd> 
<dt><b>-q</b> MIN_QUAL</dt> 
<dd>Consensus quality score cut-off under which an ambiguous character is assigned; does not apply when quality scores are unavailable. (default: 0)</dd> 
<dt><b>--freq</b> MIN_FREQ</dt> 
<dd>Fraction of character occurrences under which an ambiguous character is assigned. (default: 0.6)</dd> 
<dt><b>--maxgap</b> MAX_GAP</dt> 
<dd>If specified, this defines a cut-off for the frequency of allowed gap values for each position. Positions exceeding the threshold are deleted from the consensus. If not defined, positions are always retained. (default: None)</dd> 
<dt><b>--pf</b> PRIMER_FIELD</dt> 
<dd>Specifies the field name of the primer annotations (default: None)</dd> 
<dt><b>--prcons</b> PRIMER_FREQ</dt> 
<dd>Specify to define a minimum primer frequency required to assign a consensus primer, and filter out sequences with minority primers from the consensus building step. (default: None)</dd> 
<dt><b>--cf</b> COPY_FIELDS [COPY_FIELDS ...]</dt> 
<dd>Specifies a set of additional annotation fields to copy into the consensus sequence annotations. (default: None)</dd> 
<dt><b>--act</b> {min,max,sum,set,majority} [{min,max,sum,set,majority} ...]</dt> 
<dd>List of actions to take for each copy field which defines how each annotation will be combined into a single value. The actions &quot;min&quot;, &quot;max&quot;, &quot;sum&quot; perform the corresponding mathematical operation on numeric annotations. The action &quot;set&quot; combines annotations into a comma delimited list of unique values and adds an annotation named &lt;FIELD&gt;_COUNT specifying the count of each item in the set. The action &quot;majority&quot; assigns the most frequent annotation to the consensus annotation and adds an annotation named &lt;FIELD&gt;_FREQ specifying the frequency of the majority value. (default: None)</dd> 
<dt><b>--dep</b></dt> 
<dd>Specify to calculate consensus quality with a nonindependence assumption (default: False)</dd> 
<dt><b>--maxdiv</b> MAX_DIVERSITY</dt> 
<dd>Specify to calculate the nucleotide diversity of each read group (average pairwise error rate) and remove groups exceeding the given diversity threshold. Diversity is calculate for all positions within the read group, ignoring any character filtering imposed by the <b>-q</b>, <b>--freq</b> and <b>--maxgap</b> arguments. Mutually exclusive with <b>--maxerror</b>. (default: None)</dd> 
<dt><b>--maxerror</b> MAX_ERROR</dt> 
<dd>Specify to calculate the error rate of each read group (rate of mismatches from consensus) and remove groups exceeding the given error threshold. The error rate is calculated against the final consensus sequence, which may include masked positions due to the <b>-q</b> and <b>--freq</b> arguments and may have deleted positions due to the <b>--maxgap</b> argument. Mutually exclusive with <b>--maxdiv</b>. (default: None)</dd>
</dl> <h3>output files:</h3>
<dl> 
 
<dd>consensus-pass</dd> 
 
<dd>consensus reads.</dd> 
 
<dd>consensus-fail</dd> 
 
<dd>raw reads failing consensus filtering criteria.</dd>
</dl> <h3>output annotation fields:</h3>
<dl> 
 
<dd>PRIMER</dd> 
 
<dd>a comma delimited list of unique primer annotations found within the barcode read group.</dd> 
 
<dd>PRCOUNT</dd> 
 
<dd>a comma delimited list of the corresponding counts of unique primer annotations.</dd> 
 
<dd>PRCONS</dd> 
 
<dd>the majority primer within the barcode read group.</dd> 
 
<dd>PRFREQ</dd> 
 
<dd>the frequency of the majority primer.</dd> 
 
<dd>CONSCOUNT</dd> 
 
<dd>the count of reads within the barcode read group which contributed to the consensus sequence. This is the total size of the read group, minus sequence excluded due to user defined filtering criteria.</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>

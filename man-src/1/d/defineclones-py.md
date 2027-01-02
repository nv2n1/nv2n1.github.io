---
title: "DefineClones.py(1)"
name: "defineclones-py"
section: "1"
letter: "d"
url: "/docs/linux/man/1-defineclones-py/"
description: "DefineClones.py – Repertoire clonal assignment toolkit (Python 3)"
---

<p>DefineClones.py – Repertoire clonal assignment toolkit (Python 3)</p> <h2>DESCRIPTION</h2>
<p>usage: DefineClones.py [--version] [-h] <b>-d</b> DB_FILES [DB_FILES ...]</p>
<dl> 
<dt>[-o OUT_FILES [OUT_FILES ...]] [--outdir OUT_DIR]</dt> 
<dd>[--outname OUT_NAME] [--log LOG_FILE] [--failed] [--format {airr,changeo}] [--nproc NPROC] [--sf SEQ_FIELD] [--vf V_FIELD] [--jf J_FIELD] [--gf GROUP_FIELDS [GROUP_FIELDS ...]] [--mode {allele,gene}] [--act {first,set}] [--model {ham,aa,hh_s1f,hh_s5f,mk_rs1nf,mk_rs5nf,hs1f_compat,m1n_compat}] [--dist DISTANCE] [--norm {len,mut,none}] [--sym {avg,min}] [--link {single,average,complete}] [--maxmiss MAX_MISSING]</dd>
</dl>
<p>Assign Ig sequences into clones</p> <h3>help:</h3>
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
<dt><b>--nproc</b> NPROC</dt> 
<dd>The number of simultaneous computational processes to execute (CPU cores to utilized). (default: 8)</dd>
</dl> <h3>cloning arguments:</h3>
<dl> 
<dt><b>--sf</b> SEQ_FIELD</dt> 
<dd>Field to be used to calculate distance between records. Defaults to junction (airr) or JUNCTION (changeo). (default: None)</dd> 
<dt><b>--vf</b> V_FIELD</dt> 
<dd>Field containing the germline V segment call. Defaults to v_call (airr) or V_CALL (changeo). (default: None)</dd> 
<dt><b>--jf</b> J_FIELD</dt> 
<dd>Field containing the germline J segment call. Defaults to j_call (airr) or J_CALL (changeo). (default: None)</dd> 
<dt><b>--gf</b> GROUP_FIELDS [GROUP_FIELDS ...]</dt> 
<dd>Additional fields to use for grouping clones aside from V, J and junction length. (default: None)</dd> 
<dt><b>--mode</b> {allele,gene}</dt> 
<dd>Specifies whether to use the V(D)J allele or gene for initial grouping. (default: gene)</dd> 
<dt><b>--act</b> {first,set}</dt> 
<dd>Specifies how to handle multiple V(D)J assignments for initial grouping. The &quot;first&quot; action will use only the first gene listed. The &quot;set&quot; action will use all gene assignments and construct a larger gene grouping composed of any sequences sharing an assignment or linked to another sequence by a common assignment (similar to single-linkage). (default: set)</dd> 
<dt><b>--model</b> {ham,aa,hh_s1f,hh_s5f,mk_rs1nf,mk_rs5nf,hs1f_compat,m1n_compat}</dt> 
<dd>Specifies which substitution model to use for calculating distance between sequences. The &quot;ham&quot; model is nucleotide Hamming distance and &quot;aa&quot; is amino acid Hamming distance. The &quot;hh_s1f&quot; and &quot;hh_s5f&quot; models are human specific single nucleotide and 5-mer content models, respectively, from Yaari et al, 2013. The &quot;mk_rs1nf&quot; and &quot;mk_rs5nf&quot; models are mouse specific single nucleotide and 5-mer content models, respectively, from Cui et al, 2016. The &quot;m1n_compat&quot; and &quot;hs1f_compat&quot; models are deprecated models provided backwards compatibility with the &quot;m1n&quot; and &quot;hs1f&quot; models in Change-O v0.3.3 and SHazaM v0.1.4. Both 5-mer models should be considered experimental. (default: ham)</dd> 
<dt><b>--dist</b> DISTANCE</dt> 
<dd>The distance threshold for clonal grouping (default: 0.0)</dd> 
<dt><b>--norm</b> {len,mut,none}</dt> 
<dd>Specifies how to normalize distances. One of none (do not normalize), len (normalize by length), or mut (normalize by number of mutations between sequences). (default: len)</dd> 
<dt><b>--sym</b> {avg,min}</dt> 
<dd>Specifies how to combine asymmetric distances. One of avg (average of A-&gt;B and B-&gt;A) or min (minimum of A-&gt;B and B-&gt;A). (default: avg)</dd> 
<dt><b>--link</b> {single,average,complete}</dt> 
<dd>Type of linkage to use for hierarchical clustering. (default: single)</dd> 
<dt><b>--maxmiss</b> MAX_MISSING</dt> 
<dd>The maximum number of non-ACGT characters (gaps or Ns) to permit in the junction sequence before excluding the record from clonal assignment. Note, under single linkage non-informative positions can create artifactual links between unrelated sequences. Use with caution. (default: 0)</dd>
</dl> <h3>output files:</h3>
<dl> 
 
<dd>clone-pass</dd> 
 
<dd>database with assigned clonal group numbers.</dd> 
 
<dd>clone-fail</dd> 
 
<dd>database with records failing clonal grouping.</dd>
</dl> <h3>required fields:</h3>
<dl> 
 
<dd>sequence_id, v_call, j_call, junction</dd>
</dl> <h3>output fields:</h3>
<dl> 
 
<dd>clone_id</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Nilesh Patra for the Debian distribution and <br/> can be used for any other usage of the program.</p>

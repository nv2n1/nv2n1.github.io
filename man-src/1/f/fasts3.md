---
title: "fasts3(1)"
name: "fasts3"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fasts3/"
description: "fasts3, fasts3_t – compare several short peptide sequences against a protein database using a modified fasta algorithm."
---

<p>fasts3, fasts3_t – compare several short peptide sequences against a protein database using a modified fasta algorithm.</p>
<p>tfasts3, tfasts3_t - compare short pepides against a translated DNA database.</p>
 <h2>DESCRIPTION</h2>
<p><b>fasts3</b> and <b>tfasts3</b> are designed to compare set of (presumably non-contiguous) peptides to a protein (fasts3) or translated DNA (tfasts3) database. fasts3/tfasts3 are designed particularly for short peptide data from mass-spec analysis of protein digests. Unlike the traditional <b>fasta3</b> search, which uses a protein or DNA sequence, <b>fasts3</b> and <b>tfasts3</b> work with a query sequence of the form: <br/>
</p>
<pre>&gt;tests from mgstm1
MLLE,
MILGYW,
MGADP,
MLCYNP</pre><p>This sequence indicates that four peptides are to be used. When this sequence is compared against mgstm1.aa (included with the distribution), the result is:</p>
<pre>testf    MILGYW----------MLLE------------MGDAP-----------
         ::::::          ::::            :::::           
GT8.7  MPMILGYWNVRGLTHPIRMLLEYTDSSYDEKRYTMGDAPDFDRSQWLNEK
               10        20        30        40        50
testf  --------------------------------------------------
                                                         
GT8.7  FKLGLDFPNLPYLIDGSHKITQSNAILRYLARKHHLDGETEEERIRADIV
               60        70        80        90       100
                      20                                 
testf  ------------MLCYNP
                   ::::::
GT8.7  ENQVMDTRMQLIMLCYNPDFEKQKPEFLKTIPEKMKLYSEFLGKRPWFAG
              110       120       130       140       150
</pre> <h2>Options</h2>
<p><b>fasts3</b> and <b>tfasts3</b> can accept a query sequence from the unix &quot;stdin&quot; data stream. This makes it much easier to use fasta3 and its relatives as part of a WWW page. To indicate that stdin is to be used, use &quot;-&quot; or &quot;@&quot; as the query sequence file name.</p>
<dl> 
<dt>-b #</dt> 
<dd>number of best scores to show (must be &lt; -E cutoff)</dd> 
<dt>-d #</dt> 
<dd>number of best alignments to show ( must be &lt; -E cutoff)</dd> 
<dt>-D</dt> 
<dd>turn on debugging mode. Enables checks on sequence alphabet that cause problems with tfastx3, tfasty3, tfasta3.</dd> 
<dt>-E #</dt> 
<dd>Expectation value limit for displaying scores and alignments. Expectation values for <b>fasts3</b> and <b>tfasts3</b> are not as accurate as those for the other <b>fasta3</b> programs.</dd> 
<dt>-H</dt> 
<dd>turn off histogram display</dd> 
<dt>-i</dt> 
<dd>compare against only the reverse complement of the library sequence.</dd> 
<dt>-L</dt> 
<dd>report long sequence description in alignments</dd> 
<dt>-m 0,1,2,3,4,5,6,9,10</dt> 
<dd>alignment display options</dd> 
<dt>-N #</dt> 
<dd>break long library sequences into blocks of # residues. Useful for bacterial genomes, which have only one sequence entry. -N 2000 works well for well for bacterial genomes.</dd> 
<dt>-O file</dt> 
<dd>send output to file</dd> 
<dt>-q/-Q</dt> 
<dd>quiet option; do not prompt for input</dd> 
<dt>-R file</dt> 
<dd>save all scores to statistics file</dd> 
<dt>-S #</dt> 
<dd>offset substitution matrix values by a constant #</dd> 
<dt>-s name</dt> 
<dd>specify substitution matrix. BLOSUM50 is used by default; PAM250, PAM120, and BLOSUM62 can be specified by setting -s P120, P250, or BL62. With this version, many more scoring matrices are available, including BLOSUM80 (BL80), and MDM_10, MDM_20, MDM_40 (M10, M20, M40). Alternatively, BLASTP1.4 format scoring matrix files can be specified.</dd> 
<dt>-T #</dt> 
<dd>(threaded, parallel only) number of threads or workers to use (set by default to 4 at compile time).</dd> 
<dt>-t #</dt> 
<dd>Translation table - tfasts3 can use the BLAST tranlation tables. See http://www.ncbi.nih.gov/htbin-post/Taxonomy/wprintgc?mode=c/.</dd> 
<dt>-w #</dt> 
<dd>line width for similarity score, sequence alignment, output.</dd> 
<dt>-x &quot;#,#&quot;</dt> 
<dd>offsets query, library sequence for numbering alignments</dd> 
<dt>-z #</dt> 
<dd>Specify statistical calculation. Default is -z 1, which uses regression against the length of the library sequence. -z 0 disables statistics. -z 2 uses the ln() length correction. -z 3 uses Altschul and Gish's statistical estimates for specific protein BLOSUM scoring matrices and gap penalties. -z 4: an alternate regression method.</dd> 
<dt>-Z db_size</dt> 
<dd>Set the apparent database size used for expectation value calculations.</dd> 
<dt>-3</dt> 
<dd>(TFASTS3 only) use only forward frame translations</dd>
</dl> <h2>Environment variables:</h2>
<dl> 
<dt>FASTLIBS</dt> 
<dd>location of library choice file (-l FASTLIBS)</dd> 
<dt>SMATRIX</dt> 
<dd>default scoring matrix (-s SMATRIX)</dd> 
<dt>SRCH_URL</dt> 
<dd>the format string used to define the option to re-search the database.</dd> 
<dt>REF_URL</dt> 
<dd>the format string used to define the option to lookup the library sequence in entrez, or some other database.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Bill Pearson <br/> wrp@virginia.EDU</p>

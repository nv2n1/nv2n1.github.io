---

title: "grind(1)"
name: "grind"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grind/"
description: "grind – process WordNet lexicographer files"
---

<p>grind – process WordNet lexicographer files</p> <h2>SYNOPSIS</h2>
<pre><code>grind [ -v ] [ -s ] [ -Llogfile ] [ -a ] [ -d ] [ -i ] [ -o ] [ -n ] filename [ filename... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>grind()</b> processes WordNet lexicographer files, producing database files suitable for use with the WordNet search and interface code and other applications. The syntactic and structural integrity of the input files is verified. Warnings and errors are reported via <b>stderr</b> and a run-time log is produced on <b>stdout</b>. A database is generated only if there are no errors.</p> <h3>Input Files</h3>
<p>Input files correspond to the syntactic categories implemented in WordNet - <b>noun</b>, <b>verb</b>, <b>adjective</b> and <b>adverb</b>. Each input lexicographer file consists of a list of synonym sets (<i>synsets</i>) for one part of speech. Although the basic synset syntax is the same for all of the parts of speech, some parts of the syntax only apply to a particular part of speech. See <b>wninput</b>(5WN) for a description of the input file format.</p>
<p>Each <i>filename</i> specified is of the form:</p>

<p><i>pathname</i><b>/</b><i>pos</i><b>.</b><i>suffix</i></p>
<p>where <i>pathname</i> is optional and <i>pos</i> is either <b>noun</b>, <b>verb</b>, <b>adj</b> or <b>adv</b>. <i>suffix</i> may be used to separate groups of synsets into different files, for example <b>noun.animal</b> and <b>noun.plant</b>. One or more input files, in any combination of syntactic categories, may be specified. See <b>lexnames</b>(5WN) for a list of the lexicographer files used to build the complete WordNet database.</p> <h3>Output Files</h3>
<p><b>grind()</b> produces the following output files:</p>

<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b>Filename</b></td> <td style="text-align: center;">Description</td> </tr> <tr> <td style="border-right-style: solid;"><b>index.</b><i>pos</i></td> <td>Index file for each syntactic category</td> </tr> <tr> <td style="border-right-style: solid;"><b>data.</b><i>pos</i></td> <td>Data file for each syntactic category</td> </tr> <tr> <td style="border-right-style: solid;"><b>index.sense</b></td> <td>Sense index</td> </tr>
</table>
<p>See <b>wndb</b>(5WN) for a description of the database file formats.</p>
<p>Each time <b>grind()</b> is run, any existing database files are overwritten with the database files generated from the specified input files. If no input files from a syntactic category are specified, the corresponding database files are not overwritten.</p> <h3>Sense Numbers</h3>
<p>Senses are generally ordered from most to least frequently used, with the most common sense numbered <b>1</b>. Frequency of use is determined by the number of times a sense is tagged in the various semantic concordance texts. Senses that are not semantically tagged follow the ordered senses in an arbitrary order. Note that this ordering is only an estimate based on usage in a small corpus.</p>
<p>The <i>tagsense_cnt</i> field for each entry in the <b>index.</b><i>pos</i> files indicates how many of the senses in the list have been tagged.</p>
<p>The <b>cntlist</b> file provided with the database lists the number of times each sense is tagged in the semantic concordances. <b>grind()</b> uses the data from <b>cntlist</b> to order the senses of each word. When the <b>index</b>.<i>pos</i> files are generated, the <i>synset_offset</i>s are output in sense number order, with sense 1 first in the list. Senses with the same number of semantic tags are assigned unique but consecutive sense numbers. The WordNet <small><b>OVERVIEW</b></small> search displays all senses of the specified word, in all syntactic categories, and indicates which of the senses are represented in the semantically tagged texts.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Verify integrity of input without generating database.</dd> 
<dt><b>-s</b></dt> 
<dd>Suppress generation of warning messages. Usually <b>grind</b> is run with this option until all syntactic and structural errors are corrected since the warning messages may make it difficult to spot error messages.</dd> 
<dt><b>-L</b><i>logfile</i></dt> 
<dd>Write all messages to <i>logfile</i> instead of <b>stderr</b>.</dd> 
<dt><b>-a</b></dt> 
<dd>Generate statistical report on input files processed.</dd> 
<dt><b>-d</b></dt> 
<dd>Generate distribution of senses by string length report on input files processed.</dd> 
<dt><b>-i</b></dt> 
<dd>Generate sense index file.</dd> 
<dt><b>-o</b></dt> 
<dd>Order senses using <b>cntlist</b>.</dd> 
<dt><b>-n</b></dt> 
<dd>Generate nominalization (derivational morphology) links in database.</dd> 
<dt><i>filename</i></dt> 
<dd>Input file of the form described in <small><b>Input Files.</b></small></dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b><i>pos</i>.*</b></dt> 
<dd>lexicographer files to use to build database</dd> 
<dt><b>cntlist</b></dt> 
<dd>file of combined semantic concordance <b>cntlist</b> files. Used to assign sense numbers in WordNet database</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>cntlist</b>(5WN), <b>lexnames</b>(5WN), <b>senseidx</b>(5WN), <b>wndb</b>(5WN), <b>wninput</b>(5WN), <b>uniqbeg</b>(7WN), <b>wngloss</b>(7WN).</p> <h2>DIAGNOSTICS</h2>
<p>Exit status is normally 0. Exit status is -1 if non-specific error occurs. If syntactic or structural errors exist, exit status is number of errors detected.</p>
<dl> 
<dt><b>usage: grind [-v] [-s] [-Llogfile] [-a ] [-d] [-i] [-o] [-n] filename [filename...]</b></dt> 
<dd>Invalid options were specified on the command line.</dd> 
<dt><b>No input files processed.</b></dt> 
<dd>None of the filenames specified were of the appropriate form.</dd> 
<dt><b><i>n</i> syntactic errors found.</b></dt> 
<dd>Syntax errors were found while parsing the input files.</dd> 
<dt><b><i>n</i> structural errors found.</b></dt> 
<dd>Pointer errors were found that could not be automatically corrected.</dd>
</dl> <h2>BUGS</h2>
<p>Please report bugs to <b>wordnet@princeton.edu</b>.</p>

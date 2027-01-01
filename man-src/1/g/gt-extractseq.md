---
title: "gt-extractseq(1)"
name: "gt-extractseq"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-extractseq/"
description: "gt-extractseq – Extract sequences from given sequence file(s) or fastaindex."
---

<p>gt-extractseq – Extract sequences from given sequence file(s) or fastaindex.</p> <h2>SYNOPSIS</h2>
<pre><code>gt extractseq [option ...] [sequence_file(s)] | fastaindex</code></pre><h2>DESCRIPTION</h2>
<p><b>-frompos</b> [<i>value</i>]</p>
<p>extract sequence from this position counting from 1 on (default: 0)</p>
<p><b>-topos</b> [<i>value</i>]</p>
<p>extract sequence up to this position counting from 1 on (default: 0)</p>
<p><b>-match</b> [<i>string</i>]</p>
<p>extract all sequences whose description matches the given pattern. The given pattern must be a valid extended regular expression. (default: undefined)</p>
<p><b>-keys</b> [<i>filename</i>]</p>
<p>extract substrings for keys in specified file (default: undefined)</p>
<p><b>-width</b> [<i>value</i>]</p>
<p>set output width for FASTA sequence printing (0 disables formatting) (default: 0)</p>
<p><b>-o</b> [<i>filename</i>]</p>
<p>redirect output to specified file (default: undefined)</p>
<p><b>-gzip</b> [<i>yes|no</i>]</p>
<p>write gzip compressed output file (default: no)</p>
<p><b>-bzip2</b> [<i>yes|no</i>]</p>
<p>write bzip2 compressed output file (default: no)</p>
<p><b>-force</b> [<i>yes|no</i>]</p>
<p>force writing to output file (default: no)</p>
<p><b>-help</b></p>
<p>display help and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p>
<p>The option -keys allows one to extract substrings or sequences from the given sequence file or from a fasta index. The substrings to be extracted are specified in a key file given as argument to this option. The key file must contain lines of the form</p>
 <pre>k</pre> <p>or</p>
 <pre>k i j</pre> <p>where k is a string (the key) and the optional i and j are positive integers such that i⇐j. k is the key and the optional numbers i and j specify the first position of the substring and the last position of the substring to be extracted. The positions are counted from 1. If k is identical to the string between the first first and second occurrence of the symbol | in a fasta header, then the fasta header and the corresponding sequence is output. For example in the fasta header</p>
 <pre>&gt;tr|A0AQI4|A0AQI4_9ARCH Putative ammonia monooxygenase (Fragment)</pre> <p>the fasta key is A0AQI4. If i and j are both specified, then the corresponding substring is shown in fasta format. In the latter case the header of the fasta formatted sequence in the output begins with</p>
 <pre>&gt;k i j</pre> <p>followed by the original original fasta header.</p>
<p>If the sequence input are fasta files, then the following holds:</p>

<p>•duplicated lines in the input file lead to only one sequence in the output</p>

<p>•the sequences are output according to the order in the original sequence files</p>

<p>•the formatting of the output can be controlled by the options <i>-width</i>, <i>-o</i>, <i>-gzip</i>, and <i>-bzip2</i></p>
<p>If the sequence input comes from a fasta index (see below), the following holds:</p>

<p>•option <i>-width</i> is required</p>

<p>•option <i>-o</i>, <i>-gzip</i> and <i>-bzip2</i> do not work</p>

<p>•the sequences are output in the order the corresponding keys appear in the key file</p>
<p>If the end of the argument list only contains one filename, say fastaindex, then it is checked if there is a file fastaindex.kys. This makes up part of the fasta index, which is constructed by calling the suffixerator tool as follows:</p>
 <pre>gt suffixerator -protein -ssp -tis -des -sds -kys -indexname fastaindex \
  -db inputfile1 [inputfile2 ..]</pre> <p>This reads the protein sequence files given to the option <i>-db</i> and creates several files:</p>

<p>•a file fastaindex.esq representing the sequence.</p>

<p>•a file fastaindex.ssp specifying the sequence separator positions.</p>

<p>•a file fastaindex.des showing the fasta headers line by line.</p>

<p>•a file fastaindex.sds giving the sequence header delimiter positions.</p>

<p>•a file fastaindex.kys containing the keys in the fasta files.</p>
<p>For the suffixerator command to work, the keys of the form |key| in the fasta header must satisfy the following constraints:</p>

<p>•they all have to be of the same length, not longer than 128, and not shorter than 1</p>

<p>•they have to appear in lexicographic order</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/genometools/genometools/issues.</p>

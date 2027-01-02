---
title: "jellyfish(1)"
name: "jellyfish"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jellyfish/"
description: "jellyfish – software to count k-mers in DNA sequences"
---

<p>jellyfish – software to count k-mers in DNA sequences</p>
 <h2>SYNOPSIS</h2>
<p>jellyfish count [-oprefix] [-mmerlength] [-tthreads] [-shashsize] [--both-strands] fasta [fasta ... ] jellyfish merge hash1 hash2 ... jellyfish dump hash jellyfish stats hash jellyfish histo [-hhigh] [-llow] [-iincrement] hash jellyfish query hash jellyfish cite</p><p>Plus equivalent version for Quake mode: qhisto, qdump and qmerge.</p><h2>DESCRIPTION</h2>
<p>Jellyfish is a k-mer counter based on a multi-threaded hash table implementation.</p> <h3>COUNTING AND MERGING</h3>
<p>To count k-mers, use a command like:</p>

<pre>jellyfish count -m 22 -o output -c 3 -s 10000000 -t 32 input.fasta
</pre>
<p>This will count the the 22-mers in input.fasta with 32 threads. The counter field in the hash uses only 3 bits and the hash has at least 10 million entries.</p>
<p>The output files will be named output_0, output_1, etc. (the prefix is specified with the <b>-o</b> switch). If the hash is large enough (has specified by the <b>-s</b> switch) to fit all the k-mers, there will be only one output file named output_0. If the hash filled up before all the mers were read, the hash is dumped to disk, zeroed out and reading in mers resumes. Multiple intermediary files will be present on the disks, named output_0, output_1, etc.</p>
<p>To obtain correct results from the other sub-commands (such as histo, stats, etc.), the multiple output files, if any, need to be merged into one with the merge command. For example with the following command:</p>

<pre>jellyfish merge -o output.jf output\_*
</pre>
<p>Should you get many intermediary output files (say hundreds), the size of the hash table is too small. Rerunning Jellyfish with a larger size (option <b>-s</b>) is probably faster than merging all the intermediary files.</p> <h3>ORIENTATION</h3>
<p>When the orientation of the sequences in the input fasta file is not known, e.g. in sequencing reads, using <b>--both-strands</b> (<b>-C</b>) makes the most sense.</p>
<p>For any k-mer m, its canonical representation is m itself or its reverse-complement, whichever comes first lexicographically. With the option <b>-C</b>, only the canonical representation of the mers are stored in the hash and the count value is the number of occurrences of both the mer and its reverse-complement.</p> <h3>CHOOSING THE HASH SIZE</h3>
<p>To achieve the best performance, a minimum number of intermediary files should be written to disk. So the parameter <b>-s</b> should be chosen to fit as many k-mers as possible (ideally all of them) while still fitting in memory.</p>
<p>We consider to examples: counting mers in sequencing reads and in a finished genome.</p>
<p>First, suppose we count k-mers in short sequencing reads: there are n reads and there is an average of 1 error per reads where each error generates k unique mers. If the genome size is G, the size of the hash (option <b>-s</b>) to fit all k-mers at once is estimated to: $(G + k*n)/0.8$. The division by 0.8 compensates for the maximum usage of approximately $80%$ of the hash table.</p>
<p>On the other hand, when counting k-mers in an assembled sequence of length G, setting <b>-s</b> to G is appropriate.</p>
<p>As a matter of convenience, Jellyfish understands ISO suffixes for the size of the hash. Hence '-s 10M' stands 10 million entries while '-s 50G' stands for 50 billion entries.</p>
<p>The actual memory usage of the hash table can be computed as follow. The actual size of the hash will be rounded up to the next power of 2: s=2^l. The parameter r is such that the maximum reprobe value (<b>-p</b>) plus one is less than 2^r. Then the memory usage per entry in the hash is (in bits, not bytes) 2k-l+r+1. The total memory usage of the hash table in bytes is: 2^l*(2k-l+r+1)/8.</p> <h3>CHOOSING THE COUNTING FIELD SIZE</h3>
<p>To save space, the hash table supports variable length counter, i.e. a k-mer occurring only a few times will use a small counter, a k-mer occurring many times will used multiple entries in the hash.</p>
<p>Important: the size of the couting field does NOT change the result, it only impacts the amount of memory used. In particular, there is no maximum value in the hash. Even if the counting field uses 5 bits, a k-mer occurring 2 million times will have a value reported of 2 million (i.e., it is not capped at 2^5).</p>
<p>The <b>-c</b> specify the length (in bits) of the counting field. The trade off is as follows: a low value will save space per entry in the hash but can potentially increase the number of entries used, hence maybe requiring a larger hash.</p>
<p>In practice, use a value for <b>-c</b> so that most of you k-mers require only 1 entry. For example, to count k-mers in a genome, where most of the sequence is unique, use <b>-c</b><i>1</i> or <b>-c</b><i>2</i>. For sequencing reads, use a value for <b>-c</b> large enough to counts up to twice the coverage. For example, if the coverage is 10X, choose a counter length of 5 (<b>-c</b><i>5</i>) as $2^5 &gt; 20$.</p> <h2>SUBCOMMANDS AND OPTIONS</h2> <h3>COUNT</h3>
<p>Usage: jellyfish count [options] file:path+</p>
<p>Count k-mers or qmers in fasta or fastq files</p>
<p>Options (default value in (), *required):</p>
<dl> 
<dt><b>-m</b>,</dt> 
<dd><b>--mer-len</b><i>=uint32</i> <br/> *Length of mer</dd> 
<dt><b>-s</b>,</dt> 
<dd><b>--size</b><i>=uint64</i> <br/> *Hash size</dd> 
<dt><b>-t</b>,</dt> 
<dd><b>--threads</b><i>=uint32</i> <br/> Number of threads (1)</dd> 
<dt><b>-o</b>,</dt> 
<dd><b>--output</b><i>=string</i> <br/> Output prefix (mer_counts)</dd> 
<dt><b>-c</b>,</dt> 
<dd><b>--counter-len</b><i>=Length</i> <br/> in bits Length of counting field (7)</dd> 
<dt><b>--out-counter-len</b><i>=Length</i></dt> 
<dd>in bytes Length of counter field in output (4)</dd> 
<dt><b>-C</b>,<b>--both-strands</b></dt> 
<dd>Count both strand, canonical representation (false)</dd> 
<dt><b>-p</b>,</dt> 
<dd><b>--reprobes</b><i>=uint32</i> <br/> Maximum number of reprobes (62)</dd> 
<dt><b>-r</b>,<b>--raw</b></dt> 
<dd>Write raw database (false)</dd> 
<dt><b>-q</b>,<b>--quake</b></dt> 
<dd>Quake compatibility mode (false)</dd> 
<dt><b>--quality-start</b><i>=uint32</i></dt> 
<dd>Starting ASCII for quality values (64)</dd> 
<dt><b>--min-quality</b><i>=uint32</i></dt> 
<dd>Minimum quality. A base with lesser quality becomes an N (0)</dd> 
<dt><b>-L</b>,</dt> 
<dd><b>--lower-count</b><i>=uint64</i> <br/> Don't output k-mer with count &lt; lower-count</dd> 
<dt><b>-U</b>,</dt> 
<dd><b>--upper-count</b><i>=uint64</i> <br/> Don't output k-mer with count &gt; upper-count</dd> 
<dt><b>--matrix</b><i>=Matrix</i></dt> 
<dd>file Hash function binary matrix</dd> 
<dt><b>--timing</b><i>=Timing</i></dt> 
<dd>file Print timing information</dd> 
<dt><b>--stats</b><i>=Stats</i></dt> 
<dd>file Print stats</dd> 
<dt><b>--usage</b></dt> 
<dd>Usage</dd> 
<dt><b>-h</b>,<b>--help</b></dt> 
<dd>This message</dd> 
<dt><b>--full-help</b></dt> 
<dd>Detailed help</dd> 
<dt><b>-V</b>,<b>--version</b></dt> 
<dd>Version</dd>
</dl> <h3>STATS</h3>
<p>Usage: jellyfish stats [options] db:path</p>
<p>Statistics</p>
<p>Display some statistics about the k-mers in the hash:</p>
<p>Unique: Number of k-mers which occur only once. Distinct: Number of k-mers, not counting multiplicity. Total: Number of k-mers, including multiplicity. Max_count: Maximum number of occurrence of a k-mer.</p>
<p>Options (default value in (), *required):</p>
<dl> 
<dt><b>-L</b>,</dt> 
<dd><b>--lower-count</b><i>=uint64</i> <br/> Don't consider k-mer with count &lt; lower-count</dd> 
<dt><b>-U</b>,</dt> 
<dd><b>--upper-count</b><i>=uint64</i> <br/> Don't consider k-mer with count &gt; upper-count</dd> 
<dt><b>-v</b>,<b>--verbose</b></dt> 
<dd>Verbose (false)</dd> 
<dt><b>-o</b>,</dt> 
<dd><b>--output</b><i>=string</i> <br/> Output file</dd> 
<dt><b>--usage</b></dt> 
<dd>Usage</dd> 
<dt><b>-h</b>,<b>--help</b></dt> 
<dd>This message</dd> 
<dt><b>--full-help</b></dt> 
<dd>Detailed help</dd> 
<dt><b>-V</b>,<b>--version</b></dt> 
<dd>Version</dd>
</dl> <h3>HISTO</h3>
<p>Usage: jellyfish histo [options] db:path</p>
<p>Create an histogram of k-mer occurrences</p>
<p>Create an histogram with the number of k-mers having a given count. In bucket 'i' are tallied the k-mers which have a count 'c' satisfying 'low+i*inc &lt;= c &lt; low+(i+1)*inc'. Buckets in the output are labeled by the low end point (low+i*inc).</p>
<p>The last bucket in the output behaves as a catchall: it tallies all k-mers with a count greater or equal to the low end point of this bucket.</p>
<p>Options (default value in (), *required):</p>
<dl> 
<dt><b>-l</b>,</dt> 
<dd><b>--low</b><i>=uint64</i> <br/> Low count value of histogram (1)</dd> 
<dt><b>-h</b>,</dt> 
<dd><b>--high</b><i>=uint64</i> <br/> High count value of histogram (10000)</dd> 
<dt><b>-i</b>,</dt> 
<dd><b>--increment</b><i>=uint64</i> <br/> Increment value for buckets (1)</dd> 
<dt><b>-t</b>,</dt> 
<dd><b>--threads</b><i>=uint32</i> <br/> Number of threads (1)</dd> 
<dt><b>-f</b>,<b>--full</b></dt> 
<dd>Full histo. Don't skip count 0. (false)</dd> 
<dt><b>-o</b>,</dt> 
<dd><b>--output</b><i>=string</i> <br/> Output file</dd> 
<dt><b>-v</b>,<b>--verbose</b></dt> 
<dd>Output information (false)</dd> 
<dt><b>--usage</b></dt> 
<dd>Usage</dd> 
<dt><b>--help</b></dt> 
<dd>This message</dd> 
<dt><b>--full-help</b></dt> 
<dd>Detailed help</dd> 
<dt><b>-V</b>,<b>--version</b></dt> 
<dd>Version</dd>
</dl> <h3>DUMP</h3>
<p>Usage: jellyfish dump [options] db:path</p>
<p>Dump k-mer counts</p>
<p>By default, dump in a fasta format where the header is the count and the sequence is the sequence of the k-mer. The column format is a 2 column output: k-mer count.</p>
<p>Options (default value in (), *required):</p>
<dl> 
<dt><b>-c</b>,<b>--column</b></dt> 
<dd>Column format (false)</dd> 
<dt><b>-t</b>,<b>--tab</b></dt> 
<dd>Tab separator (false)</dd> 
<dt><b>-L</b>,</dt> 
<dd><b>--lower-count</b><i>=uint64</i> <br/> Don't output k-mer with count &lt; lower-count</dd> 
<dt><b>-U</b>,</dt> 
<dd><b>--upper-count</b><i>=uint64</i> <br/> Don't output k-mer with count &gt; upper-count</dd> 
<dt><b>-o</b>,</dt> 
<dd><b>--output</b><i>=string</i> <br/> Output file</dd> 
<dt><b>--usage</b></dt> 
<dd>Usage</dd> 
<dt><b>-h</b>,<b>--help</b></dt> 
<dd>This message</dd> 
<dt><b>-V</b>,<b>--version</b></dt> 
<dd>Version</dd>
</dl> <h3>MERGE</h3>
<p>Usage: jellyfish merge [options] input:string+</p>
<p>Merge jellyfish databases</p>
<p>Options (default value in (), *required):</p>
<dl> 
<dt><b>-s</b>,</dt> 
<dd><b>--buffer-size</b><i>=Buffer</i> <br/> length Length in bytes of input buffer (10000000)</dd> 
<dt><b>-o</b>,</dt> 
<dd><b>--output</b><i>=string</i> <br/> Output file (mer_counts_merged.jf)</dd> 
<dt><b>--out-counter-len</b><i>=uint32</i></dt> 
<dd>Length (in bytes) of counting field in output (4)</dd> 
<dt><b>--out-buffer-size</b><i>=uint64</i></dt> 
<dd>Size of output buffer per thread (10000000)</dd> 
<dt><b>-v</b>,<b>--verbose</b></dt> 
<dd>Be verbose (false)</dd> 
<dt><b>--usage</b></dt> 
<dd>Usage</dd> 
<dt><b>-h</b>,<b>--help</b></dt> 
<dd>This message</dd> 
<dt><b>-V</b>,<b>--version</b></dt> 
<dd>Version</dd>
</dl> <h3>QUERY</h3>
<p>Usage: jellyfish query [options] db:path</p>
<p>Query from a compacted database</p>
<p>Query a hash. It reads k-mers from the standard input and write the counts on the standard output.</p>
<p>Options (default value in (), *required):</p>
<dl> 
<dt><b>-C</b>,<b>--both-strands</b></dt> 
<dd>Both strands (false)</dd> 
<dt><b>-c</b>,<b>--cary-bit</b></dt> 
<dd>Value field as the cary bit information (false)</dd> 
<dt><b>-i</b>,</dt> 
<dd><b>--input</b><i>=file</i> <br/> Input file</dd> 
<dt><b>-o</b>,</dt> 
<dd><b>--output</b><i>=file</i> <br/> Output file</dd> 
<dt><b>--usage</b></dt> 
<dd>Usage</dd> 
<dt><b>-h</b>,<b>--help</b></dt> 
<dd>This message</dd> 
<dt><b>-V</b>,<b>--version</b></dt> 
<dd>Version</dd>
</dl> <h3>QHISTO</h3>
<p>Usage: jellyfish qhisto [options] db:string</p>
<p>Create an histogram of k-mer occurrences</p>
<p>Options (default value in (), *required):</p>
<dl> 
<dt><b>-l</b>,</dt> 
<dd><b>--low</b><i>=double</i> <br/> Low count value of histogram (0.0)</dd> 
<dt><b>-h</b>,</dt> 
<dd><b>--high</b><i>=double</i> <br/> High count value of histogram (10000.0)</dd> 
<dt><b>-i</b>,</dt> 
<dd><b>--increment</b><i>=double</i> <br/> Increment value for buckets (1.0)</dd> 
<dt><b>-f</b>,<b>--full</b></dt> 
<dd>Full histo. Don't skip count 0. (false)</dd> 
<dt><b>--usage</b></dt> 
<dd>Usage</dd> 
<dt><b>--help</b></dt> 
<dd>This message</dd> 
<dt><b>-V</b>,<b>--version</b></dt> 
<dd>Version</dd>
</dl> <h3>QDUMP</h3>
<p>Usage: jellyfish qdump [options] db:path</p>
<p>Dump k-mer from a qmer database</p>
<p>By default, dump in a fasta format where the header is the count and the sequence is the sequence of the k-mer. The column format is a 2 column output: k-mer count.</p>
<p>Options (default value in (), *required):</p>
<dl> 
<dt><b>-c</b>,<b>--column</b></dt> 
<dd>Column format (false)</dd> 
<dt><b>-t</b>,<b>--tab</b></dt> 
<dd>Tab separator (false)</dd> 
<dt><b>-L</b>,</dt> 
<dd><b>--lower-count</b><i>=double</i> <br/> Don't output k-mer with count &lt; lower-count</dd> 
<dt><b>-U</b>,</dt> 
<dd><b>--upper-count</b><i>=double</i> <br/> Don't output k-mer with count &gt; upper-count</dd> 
<dt><b>-v</b>,<b>--verbose</b></dt> 
<dd>Be verbose (false)</dd> 
<dt><b>-o</b>,</dt> 
<dd><b>--output</b><i>=string</i> <br/> Output file</dd> 
<dt><b>--usage</b></dt> 
<dd>Usage</dd> 
<dt><b>-h</b>,<b>--help</b></dt> 
<dd>This message</dd> 
<dt><b>-V</b>,<b>--version</b></dt> 
<dd>Version</dd>
</dl> <h3>QMERGE</h3>
<p>Usage: jellyfish merge [options] db:string+</p>
<p>Merge quake databases</p>
<p>Options (default value in (), *required):</p>
<dl> 
<dt><b>-s</b>,</dt> 
<dd><b>--size</b><i>=uint64</i> <br/> *Merged hash table size</dd> 
<dt><b>-m</b>,</dt> 
<dd><b>--mer-len</b><i>=uint32</i> <br/> *Mer length</dd> 
<dt><b>-o</b>,</dt> 
<dd><b>--output</b><i>=string</i> <br/> Output file (merged.jf)</dd> 
<dt><b>-p</b>,</dt> 
<dd><b>--reprobes</b><i>=uint32</i> <br/> Maximum number of reprobes (62)</dd> 
<dt><b>--usage</b></dt> 
<dd>Usage</dd> 
<dt><b>-h</b>,<b>--help</b></dt> 
<dd>This message</dd> 
<dt><b>--full-help</b></dt> 
<dd>Detailed help</dd> 
<dt><b>-V</b>,<b>--version</b></dt> 
<dd>Version</dd>
</dl> <h3>CITE</h3>
<p>Usage: jellyfish cite [options]</p>
<p>How to cite Jellyfish's paper</p>
<p>Citation of paper</p>
<p>Options (default value in (), *required):</p>
<dl> 
<dt><b>-b</b>,<b>--bibtex</b></dt> 
<dd>Bibtex format (false)</dd> 
<dt><b>-o</b>,</dt> 
<dd><b>--output</b><i>=string</i> <br/> Output file</dd> 
<dt><b>--usage</b></dt> 
<dd>Usage</dd> 
<dt><b>-h</b>,<b>--help</b></dt> 
<dd>This message</dd> 
<dt><b>-V</b>,<b>--version</b></dt> 
<dd>Version</dd>
</dl> <h2>VERSION</h2>
<p>Version: 1.1.4 of 2010/10/1</p> <h2>BUGS</h2>
<dl> 
<dt><b>*</b></dt> 
<dd>jellyfish merge has not been parallelized and is relatively slow.</dd> 
<dt><b>*</b></dt> 
<dd>The hash table does not grow in memory automatically and jellyfish merge is not called automatically on the intermediary files (if any).</dd>
</dl> <h2>COPYRIGHT &amp; LICENSE</h2>
<dl> 
<dt>Copyright</dt> 
<dd>(C)2010, Guillaume Marcais <b>guillaume@marcais.net</b> and Carl Kingsford <b>carlk@umiacs.umd.edu</b>.</dd> 
<dt>License</dt> 
<dd>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version. <br/> This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details. <br/> You should have received a copy of the GNU General Public License along with this program. If not, see <b>http://www.gnu.org/licenses/</b>.</dd>
</dl> <h2>AUTHORS</h2>
<p>Guillaume Marcais <br/> University of Maryland <br/> <b>gmarcais@umd.edu</b></p>
<p>Carl Kingsford <br/> University of Maryland <br/> <b>carlk@umiacs.umd.edu</b></p>

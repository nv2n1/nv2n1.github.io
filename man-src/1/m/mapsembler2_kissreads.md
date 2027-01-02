---
title: "mapsembler2_kissreads(1)"
name: "mapsembler2_kissreads"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mapsembler2_kissreads/"
description: "mapsembler2_kissreads – Checks for each sequence contained into the toCheck.fasta if it is read coherent with reads from readsA.fasta or readsB.fasta"
---

<p>mapsembler2_kissreads – Checks for each sequence contained into the toCheck.fasta if it is read coherent with reads from readsA.fasta or readsB.fasta</p> <h2>SYNOPSIS</h2>
<pre><code>mapsembler2_kissreads &lt;toCheck.fasta&gt; &lt;readsC1.fasta&gt; [&lt;readsC2.fasta&gt; [&lt;readsC3.fasta] ...] [-k value] [-c value] [-d value] [-O value] [-o name] [-u name] [-n] [-I] [-i index_stride] [-m align_file] [-s] [-f] [-h]</code></pre><h2>DESCRIPTION</h2>
<p>Checks for each sequence contained into the toCheck.fasta if it is read coherent (each position is covered by at least &quot;min_coverage&quot; read(s)) with reads from readsA.fasta or readsB.fasta A sequence s from toCheck is treated as follow:</p>
<dl> 
 
<dd>if (s coherent with at least one read set): output the sequence as follows</dd> 
 
<dd>&gt;original fasta comment|C1:min&lt;avg-corr_avg&lt;max|C2:min&lt;avg-cor_avg&lt;max|C3...: &gt;s</dd> 
 
<dd>With A:min&lt;avg-cor_avg&lt;max standing for : value of the position having minimal coverage in readsA.fasta &lt; average coverage in readsA.fasta - R-squarred corrected average in readsA.fa &lt; value of the position having maximal coverage in readsA.fasta The coverage is the number of reads that perfectly mapped a position Any other situation (s not coherent with any): couple non read coherent, not outputed</dd>
</dl> <h2>OPTIONS</h2>
<p><b>-k</b> size_seed: will use seeds of length size_seed. Default: 25.</p>
<p><b>-O</b> minimal_read_overlap: a read can be mapped if its overlap is a least &quot;minimal_read_overlap&quot;. Default: k</p>
<p><b>-c</b> min_coverage: a sequence is covered by at least min_coverage coherent reads. Default: 2</p>
<p><b>-d</b> max_substitutions: Maximal number of substitutions authorized between a read and a fragment. Note that no substitution is allowed on the central position while anaylizing the kissnp output. Default: 1.</p>
<p><b>-o</b> file_name: write read-coherent outputs. Default: standard output</p>
<p><b>-u</b> file_name: write unread-coherent outputs. Default: standard output</p>
<p><b>-n</b> the input file (toCheck.fasta) is a kissnp output (incompatible with <b>-I</b> option)</p>
<dl> 
 
<dd>in this case: 1/ only the upper characters are considered (no mapping done on the extensions) and 2/ the central position (where the SNP occurs) is strictly mapped, no substitution is authorized on this position.</dd>
</dl>
<p><b>-I</b> the input file (toCheck.fasta) is an Intl output (incompatible with <b>-n</b> option)</p>
<p><b>-i</b> index_stride (int value). This is a heuristic for limiting the memory footprint. Instead of indexing each kmer of the sequences contained into the toCheck.fasta, kissreads indexes kmers occurring each &quot;index_stride&quot; position. Default = 1 (no heuristic)</p>
<p><b>-t</b> max number of threads (also limited by number of input files)</p>
<p><b>-m</b> align_file, write a file of reads mapped to sequences in file align_file</p>
<p><b>-s</b> silent mode</p>
<p><b>-f</b> outputs coherent events in a standard fasta file format</p>
<p><b>-h</b> prints this message and exit</p> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>

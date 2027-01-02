---
title: "murasaki-mpi(1)"
name: "murasaki-mpi"
section: "1"
letter: "m"
url: "/docs/linux/man/1-murasaki-mpi/"
description: "murasaki – compute anchors between multiple sequences"
---

<p>murasaki – compute anchors between multiple sequences</p> <h2>SYNOPSIS</h2>
<pre><code> murasaki [OPTIONS] -p[pattern] seq1.fa seq2.gbk [seq3.raw ...] #compute anchors between seq1.fa and seq2.gbk using [pattern]
 mpirun murasaki [OPTIONS] -p[pattern] seq1.fa seq2.gbk [seq3.raw ...] #compute anchors between seq1.fa and seq2.gbk using [pattern] in parallel via MPI</code></pre><h2>DESCRIPTION</h2>
<p>Murasaki generates anchors based on all supplied sequences based on the user supplied <b>pattern</b> and hash tables. Essentially each base of each sequence is masked by the pattern, forming a <b>seed</b> that is used to generate a hash. The location of the seed is stored in the <b>hash table</b>. Once all seeds have been hashed and stored, Murasaki scans the hash table, generating anchors for all matching seeds. An anchor refers to a set intervals across a subset of the input sequences. These are stored in <b>name</b>.anchors files, and described in &quot;FILE FORMATS&quot;. By default anchors are maximally extended until their minimum pairwise ungapped alignment score drops below a threshold in the same fashion the X-drop parameter in BLAST and BLAST-like searches.</p> <h3>PATTERNS</h3>
<p>Murasaki uses <b>spaced seed patterns</b> to in considering seeds. A <b>spaced seed pattern</b> is typically expressed as a string of 1s and 0s necessarily starting and ending with a 1. 1s indicate that this base is considered part of the seed, while bases at 0 positions are not. For example with a pattern &quot;1011&quot; the sequence &quot;ACGT&quot; would match sequences &quot;AGGT&quot; and &quot;ATGT&quot; but not &quot;ACTT&quot;. The number of 1s in the pattern is known as the &quot;weight&quot; of the pattern, and the number of 1s and 0s combined is the &quot;length&quot; of the pattern. Murasaki allows the use of any arbitrary pattern expressed as a string of 1s and 0s, and also interprets patterns of the form &quot;x:y&quot; to mean a &quot;random pattern of weight <i>x</i> and length <i>y</i>.&quot;</p>
<p>The choice of pattern obviously has an impact on sensitivity and specificity, but whether one pattern is &quot;better&quot; than another depends on the application and the input sequences under consideration. Calcuating &quot;maximally sensitive spaced seed patterns&quot; is a computationally difficult problem and there are a number of research papers describing various methods for approximation (&quot;RELATED READING&quot;). In general, however, &quot;heavier&quot; spaced seed patterns are less sensitive, but more specific, than lighter seeds. Anecdotally we find that seeds with weights approximately 60% to 75% (with lengths around 24 for bacteria, and 36 to 48 for mammals) are good for most applications. Extremely similar species (for example human and chimp) benefit from longer, heavier, seeds.</p> <h3>HASH FUNCTIONS</h3>
<p>Hash functions (as well as hash parameters) are generated automatically based the system environment and input sequences. There are essentially two types of hash functions available in Murasaki: adaptive and cryptoraphic hashes. The adaptive hashes are XOR combinations of various bitwise shifts of the seed designed by analyzing the <b>spaced seed pattern</b> to maximize the entropy of the resulting hash. Cryptographic hashes are available via the CryptoPP library and use the <i>entire</i> spaced seed pattern to generate a hash using one of the common cryptographic hashes like MD5 or SHA-1. The adaptive hash functions are almost always faster and more efficient than MD5 and SHA-1, but the cryptographic functions are available for reference and may be useful as an alternative in the unlikely event you're dealing with an environment where the adaptive hasher is unsuitable (for example a sequence consisting of only A and T (leaving 1 out of every 2 bits uninitialized)).</p> <h3>MEMORY SCALING</h3>
<p>Murasaki can take a lot of memory. Storing the location of each seed in the hash table is the most costly part of the operation, requiring approximately &quot;ceil(log_2(N))&quot; bits per seed where &quot;N&quot; is the total sequence length. Locations are, by default, stored in a bitpacked format to approach theoretical minimum. The second most costly element is the hash table structure, where each bucket carries a small overhead and unused are simply wasted space. More hash table buckets (i.e. a longer hash table) decreases the expected number of collisions, leading to faster execution time. Therefore Murasaki tries to use as many buckets as possible by inspecting the available system memory and using as much as it can while still storing all the seed locations. If this automatic scaling is ineffective, setting the hash table size directly via the --hashbits|-b options can force a specific hash table size. If the memory of one computer is insufficient to store the desired hash table, PARALLELIZATION can be used to distribute the hash table across multiple computers.</p> <h3>PARALLELIZATION</h3>
<p>Murasaki is designed to run in parallel using MPI. Consult the documentation for the specific variations of your MPI implementation, however in general the execution method looks like:</p>

<pre> mpirun [MPI options] murasaki [murasaki options] -p[pattern] [seq1 ...]
</pre>
<p>Murasaki in parallel divides the number of processors available (NP) into two groups: hasher nodes and storage nodes. The storage nodes divide the hash table between each themselves, each being responsible for a different part of the table. Hasher nodes divide the input sequence in between themselves, each hashing a separate portion of the input sequence, and passing the seed location to the appropriate storage node for storage. When all the hasher nodes are finished hashing, the storage nodes scan their portion of hash table and pass matching sets of seeds to a hasher node where they are assembled into anchors and extended. Finally all the hasher nodes combine their independent anchor sets into one final set in &quot;ceil(log_2(H))&quot; iterations (where &quot;H&quot; is the number of hasher nodes), with each hasher node number 2h passing its anchors to hasher number 2h-1 at each iteration.</p>
<p>Because almost none of the parallelization steps require communication between <i>all</i> nodes, and each seed and each anchor can be processed in parallel, Murasaki scales very well in parallel, running approximately twice as fast when twice as many nodes are available. Furthermore, the hash table is automatically grown to take advantage of the combined memory from multiple machines.</p> <h2>OPTIONS</h2>
<p>Most options can be specified in their long form (e.g. &quot;--directory out&quot; or &quot;--directory=out&quot;) or short form (e.g. &quot;-dout&quot;). Options marked by &lt;S&gt; expect a string, &lt;D&gt; an integer, &lt;F&gt; a float, and &lt;B&gt; a boolean value (&quot;yes/on/true/1&quot; for true, &quot;no/off/false/0&quot; for false). Most booleans can omit the value, toggling the value from whatever it was to the opposite.</p>
<p>Murasaki has a lot of options. Here we've separated them into categories to help distinguish the scope of the various options, however in certain situations certain option choices may have onforseen consequences, and of course ultimately if the specified output is <i>huge</i>, the required runtime will necessarily be <i>long</i>. It is a mistake to think that everything outside of the &quot;tuning options&quot; in Performance section has no bearing on performance.</p> <h3>Anchor parameter related options</h3>
<p>These options shape what is considered an &quot;anchor&quot;.</p>
<dl> 
<dt>--pattern|-p &lt;S&gt;</dt> 
<dd> <pre> specifies the seed pattern (eg. 11101001010011011). using the format
 C&lt;[&lt;w&gt;:&lt;l&gt;]&gt; automatically generates a random pattern of weight &lt;w&gt;
 and length &lt;l&gt;
    </pre> </dd> 
<dt>--repeatmask|-r &lt;B&gt;</dt> 
<dd>Skip repeat masked data (ie: lowercase atgc). Be aware that some sequence files are distributed purely in lower case.</dd> 
<dt>--seedfilter|-f &lt;D&gt;</dt> 
<dd>Skip seeds that occur more than N times. Exceptionally slow. See --hashfilter for a faster approximation.</dd> 
<dt>--hashfilter|-m &lt;D&gt;</dt> 
<dd>Like --seedfilter but works on hash keys instead of seeds. May cause some collateral damage to otherwise unique seeds, but it's faster.</dd> 
<dt>--skipfwd|-F &lt;B&gt;</dt> 
<dd>Don't hash/match the forward strands.</dd> 
<dt>--skiprev|-R &lt;B&gt;</dt> 
<dd>Don't hash/match the reverse complement strands.</dd> 
<dt>--skip1to1|-1 &lt;B&gt;</dt> 
<dd>Skip matches along the 1:1 line (good for comparing to self).</dd> 
<dt>--hashonly|-Q &lt;B&gt;</dt> 
<dd>Hash Only. No anchor output, just statistics.</dd> 
<dt>--hashskip|-S &lt;D&gt;</dt> 
<dd>Hashes every n bases. Default is 1 (i.e. hashing all positions). Not supplying any argument increments the skip amount by 1.</dd> 
<dt>--join|-j &lt;D&gt;</dt> 
<dd>Join anchors within n bases of eachother (default: 0). Specifying a negative D implies -D*patternLength.</dd> 
<dt>--bitscore|-B &lt;B&gt;</dt> 
<dd>toggles compututation of a bitscore for all anchors (default is on).</dd> 
<dt>--seedterms|-T &lt;B&gt;</dt> 
<dd>toggles retention of seed terms (defaults to off). These are necessary for computing TF-IDF scores).</dd> 
<dt>--sectime|-e &lt;B&gt;</dt> 
<dd>Always display times in seconds as opposed to human readable &quot;1d 3h 45m 5s&quot; style times.</dd> 
<dt>--mergefilter|-Y &lt;D&gt;</dt> 
<dd>Filter out matches which would would cause more than <i>D</i> many anchors to be generated from 1 seed (default -Y100). Use -Y0 to disable.</dd> 
<dt>--scorefilter &lt;D&gt;</dt> 
<dd>Set a minimum ungapped score for seeds.</dd> 
<dt>--rifts|-/ &lt;D&gt;</dt> 
<dd>Allow anchors to skip D sequences (default 0).</dd> 
<dt>--islands|-% &lt;D&gt;</dt> 
<dd>Same as --rifts=S-D (where S is number of input seqs).</dd> 
<dt>--fuzzyextend|-z &lt;B&gt;</dt> 
<dd>Enable (default) or disable fuzzy extension (i.e. ungapped alignment) of anchors.</dd> 
<dt>--fuzzyextendlosslimit|-Z &lt;D&gt;</dt> 
<dd>Set the cutoff at which to stop extending fuzzy hits (ie. the BLAST X parameter).</dd> 
<dt>--gappedanchors &lt;B&gt;</dt> 
<dd>Use gapped (true) or ungapped (false (default)) anchors.</dd> 
<dt>--scorebyminimumpair &lt;B&gt;</dt> 
<dd>Do anchor scoring by minimum pair when appropriate (default). Alternative is arithmetic mean (seldom useful, but theoretically faster). =item --rifts|-/ &lt;D&gt; <p>Allow anchors to skip D sequences (default 0).</p> </dd> 
<dt>--islands|-% &lt;D&gt;</dt> 
<dd>Same as --rifts=S-D (where S is number of input seqs).</dd> 
<dt>--fuzzyextend|-z &lt;B&gt;</dt> 
<dd>Enable (default) or disable fuzzy extension (i.e. ungapped alignment) of anchors.</dd> 
<dt>--fuzzyextendlosslimit|-Z &lt;D&gt;</dt> 
<dd>Set the cutoff at which to stop extending fuzzy hits (ie. the BLAST X parameter).</dd> 
<dt>--gappedanchors &lt;B&gt;</dt> 
<dd>Use gapped (true) or ungapped (false (default)) anchors.</dd> 
<dt>--scorebyminimumpair &lt;B&gt;</dt> 
<dd>Do anchor scoring by minimum pair when appropriate (default). Alternative is arithmetic mean (seldom useful, but theoretically faster).</dd>
</dl> <h3>Output options</h3>
<p>These options primarily affect what data is output where.</p>
<dl> 
<dt>--directory|-d &lt;S&gt;</dt> 
<dd> <pre> output directory (default: output)
    </pre> </dd> 
<dt>--name|-n &lt;S&gt;</dt> 
<dd> <pre> alignment name (default: test)
    </pre> </dd> 
<dt>--repeatmap|-i &lt;B&gt;</dt> 
<dd>Toggles keeping of a repeat map when --mergefilter is used (defaults to yes).</dd> 
<dt>--histogram|-H &lt;D&gt;</dt> 
<dd>Histogram computation level: (-H alone implies -H1)</dd>
</dl> <dl> 
<dt>0 - no histogram (default)</dt> 
 
<dt>1 - basic bucketsize/bucketcount histogram data</dt> 
 
<dt>2 - bucket-based scores to anchors.detils</dt> 
 
<dt>3 - perbucket count data</dt> 
 
<dt>4 - perbucket + perpattern count data</dt> 

</dl> <p>Any values above 2 are purely explorartory and can result in massive output files.</p> <dl> 
<dt>--tfidf|-k &lt;B&gt;</dt> 
<dd>Perform accurate tfidf scoring from within murasaki (requires extra memory at anchor generation time). Default is no.</dd>
</dl> <h3>Performance/tuning options</h3>
<p>These options primarily affect performance, and don't (in general) impact output.</p>
<dl> 
<dt>--quickhash|-q &lt;D&gt;</dt> 
<dd> <pre> specify a hashing function:
    </pre> </dd>
</dl> <dl> 
<dt>0 - adaptive with S-boxes (default when there's plenty of hash table to spare)</dt> 
 
<dt>1 - don't pack bits to make hash (use first word only)</dt> 
 
<dt>2 - naively use the first hashbits worth of pattern</dt> 
 
<dt>3 - adaptivevely find a good hash (default)</dt> 
 
<dt>**experimental CryptoPP hashes**</dt> 
 
<dt>4 - MD5</dt> 
 
<dt>5 - SHA1</dt> 
 
<dt>6 - Whirlpool</dt> 
 
<dt>7 - CRC-32</dt> 
 
<dt>8 - Adler-32</dt> 

</dl> <p>Note: 3 and 0 are the only &quot;recommended&quot; hash functions, and the only ones automatically selected. The others are provided merely for reference. 1, 7, and 8 aren't even expected to utilize the entire hash space.</p> <dl> 
<dt>--hashbits|-b &lt;D&gt;</dt> 
<dd>use D bit hashes (for n's of 1 to WORDSIZE. default 26)</dd> 
<dt>--hashtype|-t &lt;S&gt;</dt> 
<dd>select hash table data structure to use:</dd>
</dl> <dl> 
<dt>OpenHash - open sub-word packing of hashbits (default when there's plenty of hash table to spare)</dt> 
 
<dt>EcoHash - chained sub-word packing of hashbits (default)</dt> 
 
<dt>ArrayHash - malloc/realloc (fast but fragmentation-prone)</dt> 
 
<dt>MSetHash - memory exorbanant, almost pointless.</dt> 

</dl> 
<dl> 
<dt>--probing &lt;D&gt;</dt> 
<dd>0 - linear, 1 - quadratic (default). Only applicable for --hashtype=OpenHash.</dd> 
<dt>--hitfilter|-h &lt;D&gt;</dt> 
<dd>Minimum number of hits to be outputted as an anchor (default 1). In PatternHunter this is 2.</dd> 
<dt>--rseed|-s &lt;D&gt;</dt> 
<dd>Random number seed for non-deterministic algorithms (ie: adative hash function generation). If you're doing any performance comparisons, it's probably imperative that you use the same seed for each run of the same settings. Default is obtained from <i>time()</i> (ie: seconds since 1970).</dd> 
<dt>--memory|-M [&lt;F&gt;|&lt;S&gt;]</dt> 
<dd>Set the target amount of total memory (either in gb or as % total memory).</dd> 
<dt>--reverseotf|-o &lt;B&gt;</dt> 
<dd>Generate reverse complement on the fly (defaults to on). Turning this off precomputes the all reverse complement strands and stores them in memory, which rarely provides a measurable performance improvement.</dd> 
<dt>--binaryseq &lt;B&gt;</dt> 
<dd>Enable (default) or disable binary sequence read/write</dd>
</dl>
<p><i>Adaptive hash function related:</i></p>
<p>Performance options related to adaptive hash function generation.</p>
<dl> 
<dt>--hasherFairEntropy &lt;B&gt;</dt> 
<dd>Use more balanced entropy estimation (default: yes).</dd> 
<dt>--hasherCorrelationAdjust &lt;B&gt;</dt> 
<dd>Adjust entropy estimates for nearby sources assuming some correlation (default: yes).</dd> 
<dt>--hasherTargetGACycles &lt;D&gt;</dt> 
<dd>Adaptive hash function generation genetic algorithm cycle cutoff.</dd> 
<dt>--hasherEntropyAgro &lt;F&gt;</dt> 
<dd>How aggressive to be about pursuing maximum entropy hash functions (takes a real. default is 1).</dd>
</dl> <h3>MPI Specific:</h3>
<dl> 
<dt>--hashers|-A [&lt;F&gt;|&lt;D&gt;]</dt> 
<dd>Specify the number of processes to be used as hashers (only applies to MPI. If a number between 0 and 1 it refers to a ratio of np).</dd> 
<dt>--localhash|-K &lt;B&gt;</dt> 
<dd>Perform hashing locally on each storage node rather than sending it over the network (helpful for slow networks).</dd> 
<dt>--mpidistro|-L &lt;B&gt;</dt> 
<dd>Toggles use of MPI to distribute sequence data over (if the sequence is available on local disk on each node then turning this off may potentially accerlate the initial sequence loading).</dd> 
<dt>--waittoanchor|-w &lt;B&gt;</dt> 
<dd>Postpone actual anchor computation until all location sets have been received (as opposed to trying to work between receiving seed packets).</dd> 
<dt>--buffers|-u &lt;D&gt;</dt> 
<dd>Maximum number of unfinished buffers to allow while message passing (0 means unlimited). Default is set based on the number of nodes participating. MPI can crash or perform <i>very</i> poorly if this value is too high.</dd> 
<dt>--nobuffers|-U &lt;B&gt;</dt> 
<dd>Same as --buffers=1.</dd> 
<dt>--bigfirst|-I &lt;B&gt;</dt> 
<dd>Assign hashers to large memory nodes first.</dd> 
<dt>--hostbalance|-l &lt;B&gt;</dt> 

</dl> <dl> 
<dt>If yes (default): spread out hashers evenly among all nodes.</dt> 
 
<dt>If no: ignore host name when assigning jobs.</dt> 

</dl> 
<dl> 
<dt>--memorybalance|-a &lt;B&gt;</dt> 

</dl> <dl> 
<dt>If yes (default): balance hash storage between nodes based on the amount of available ram.</dt> 
 
<dt>If no: distribute storage evently. This more likely to achieve optimal run times, but might not utilize memory as efficiently.</dt> 

</dl> 
<dl> 
<dt>--distmerge|-&lt; &lt;B&gt;</dt> 

</dl> <dl> 
<dt>if yes (default): during the merge step, storage nodes send seeds to any available hasher.</dt> 
 
<dt>if no: send all seeds to one node only.</dt> 

</dl> 
<dl> 
<dt>--distcollect|-&gt; &lt;B&gt;</dt> 

</dl> <dl> 
<dt>if yes (default): collect anchor data from all hashers.</dt> 
 
<dt>if no: send all seeds to the final assembly node only.</dt> 

</dl> 
<dl> 
<dt>--mpiredirectoutput &lt;B&gt;</dt> 

</dl> <dl> 
<dt>if yes (default): each rank redirects its stdout/stderr to a separate file (murasaki-mpiout-<i>N</i>).</dt> 
 
<dt>if no: do what comes naturally (ie: managed by mpirun (for OpenMPI see --output-filename and --tag-output in <i><a href="/docs/linux/man/1-mpirun/">mpirun</a></i>(1))).</dt> 

</dl> 
<dl> 
<dt>--keepstdoe &lt;B&gt;</dt> 
<dd>Don't erase the murasaki-mpiout files on success.</dd> 
<dt>--sysvipc|-V &lt;B&gt;</dt> 
<dd>Use System V IPC to negotiate shared memory regions (saves memory when one host runs multiple nodes). Default is true.</dd>
</dl> <h3>Universal options:</h3>
<dl> 
<dt>--verbose|-v</dt> 
<dd>Increases verbosity.</dd> 
<dt>--version|-V</dt> 
<dd>Prints version information and quits.</dd> 
<dt>--help|-?</dt> 
<dd>Prints a help message and quits.</dd>
</dl> <h2>FILE FORMATS</h2>
<p>Murasaki has a wide array of output files, the formats of most of which are intended to be intuitive. All output files are prefixed by the value of the --name parameter. The primary output file formats are described here. Files are line based and tab delimited unless otherwise specified.</p> <h3>.seqs</h3>
<p>The .seqs shows what sequences were used as input, 1 per line. This file gets used by various programs in conjunction with the .anchors file, so it's generally important that the contents reflect the correct sequence files. Moving anchor results between computers might result in a change of paths, requiring the user to update the .seqs file. As an alternative, always using relative paths can alleviate this problem.</p> <h3>.anchors files</h3>
<p>These files are 1 anchor per line, with a 3-tuple per sequence. Each tuple represents the start and stop coordinates and strand of the anchored interval on each sequence. The sequence order matches that of the order in the .seqs file. The coordinates are structured such that 1 refers to the first base in the sequence, 2 to the second, etc. Negative values refer to the reverse complement sequence where -1 is the <i>last</i> base of the reverse complement sequence (ie: the complement first base in the forward sequence). The &quot;strand&quot; element is a '+' or '-' that merely matches the sign of the coordinates (this is redundant information, but kept to make parsing or filtering simpler).</p>
<p>For examle:</p>

<pre> 1       18     +       -1      -18       -
</pre>
<p>This line describes an anchor where the first 18 bases of the first sequence match the first 18 bases of the reverse complement of the second sequence.</p> <h3>.anchors.details</h3>
<p>This is an antiquated file format, but used by GMV to calculate statistics like TF-IDF scores, and has been kept around for that reason. The .anchors.details file has the same format and information as the .anchors file, however after the anchor tuples are two more terms: a score, and a comma (,) delimited list of term and count pairs (written &quot;term:count&quot;). The score and count data might be varied depending on the &quot;--histogram&quot; option choices.</p> <h3>.anchors.bitscore</h3>
<p>The term &quot;bitscore&quot; here is a misnomer, but maintained for historical reasons. In reality, this file contains the mean number of matching bases and length of each anchor (corresponding line by line to the .anchors file).</p> <h3>.stats.tfidf</h3>
<p>Contains anchor TF-IDF scores (corresponding line by line to the .anchors file).</p> <h3>.histogram</h3>
<p>Contains a simple histogram of the hash table usage. The first field is the bucket size, and the second is the frequency. For example a .histogram file like this:</p>

<pre> 1  24
 2  1
</pre>
<p>Would indicate that there were 24 hash buckets that stored only 1 location (i.e. 24 unique seeds), and 1 hash bucket stored 2 locations (i.e. 1 seed that matched 2 locations (or 2 non-matching seeds that resulted in a hash collision)).</p> <h3>.options</h3>
<p>Maintains a record of the options used when running Murasaki.</p> <h3>.repeats</h3>
<p>The .repeats file stores a record of &quot;repeats&quot; as defined by the --mergefilter option (i.e. seeds that would have have induced more anchors than permitted). In this file, each repeat record is separated by a blank line. A repeat record looks like this:</p>

<pre> R: G.GCCTTT.T.ACT.CACAA..AT
 0: 2145540494 -425039256 -113794380 1998323403
 1: 2480929222 -1874514626 2543723555 -2550045172
</pre>
<p>The first line (always prefixed &quot;R:&quot;) shows the repeating seed itself (where the . are the bases masked by the pattern). The subsequent lines show where these seeds occurred in the input sequences (in the first (0) and second (1) sequences). Note that if there are no hits in a particular sequence, it doesn't include a blank line for that sequence. For example:</p>

<pre> R: G.GCCTTT.T.ACT.CACAA..AT
 0: 2145540494 -425039256 -113794380 1998323403
 2: 2480929222 -1874514626 2543723555 -2550045172
</pre>
<p>is also a valid .repeats file.</p> <h2>LICENSE</h2>
<p>GNU General Public License, version 3 (GPLv3)</p> <h2>AVAILABILITY</h2>
<p>&lt;http://murasaki.sourceforge.net&gt;</p> <h2>AUTHOR</h2>
<p>Kris Popendorf &lt;krisp@dna.bio.keio.ac.jp&gt;</p> <h2>SEE ALSO</h2>
<p><i>mbfa</i>(1), <i>geneparse</i>(1)</p> <h3>RELATED READING</h3>
<dl> 
<dt>M. Csuros and B. Ma, &quot;Rapid Homology Search with Two-Stage Extension and Daughter Seeds&quot; (2005).</dt> 
 
<dt>F. P. Preparata and L. Zhang and K. W. Choi, &quot;Quick, practical selection of effective seeds for homology search&quot; (2005).</dt> 
 
<dt>KP Choi, et. al., &quot;Good spaced seeds for homology search&quot; (2004).</dt> 

</dl>

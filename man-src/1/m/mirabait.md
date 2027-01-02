---
title: "mirabait(1)"
name: "mirabait"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mirabait/"
description: "mirabait – a 'grep' like tool to select reads with kmers up to 256 bp"
---

<p>mirabait – a 'grep' like tool to select reads with kmers up to 256 bp</p> <h2>SYNOPSIS</h2>
<pre><code>mirabait [options] {-b baitfile [-b ...] | -B file | -j joblibrary} {-p file_1 file_2 | -P file3}* [file4 ...]</code></pre><h2>DESCRIPTION</h2>
<p>mirabait selects reads from a read collection which are partly similar or equal to sequences defined as target baits. Similarity is defined by finding a user-adjustable number of common k-mers (sequences of k consecutive bases) which are the same in the bait sequences and the screened sequences to be selected, either in forward or forward/reverse complement direction. Adding a DUST-like repeat filter for repeats up 4 bases is optional.</p>
<p>When used on paired files, selects sequences where at least one mate matches.</p> <h2>OPTIONS</h2> <h3>Main options:</h3>
<dl> 
<dt><b>-b</b> file</dt> 
<dd>Load bait sequences from file (multiple <b>-b</b> allowed)</dd> 
<dt><b>-B</b> file</dt> 
<dd>Load baits from kmer statistics file, not from sequence files. Only one <b>-B</b> allowed, cannot be combined with <b>-b</b>. (see <b>-K</b> for creating such a file)</dd> 
<dt><b>-j</b> job</dt> 
<dd>Set options for predefined job from supplied MIRA library Currently available jobs:</dd>
<dd>rrna Bait rRNA sequences</dd></dl>
<dl> 
<dt><b>-p</b> file1 file2</dt> 
<dd>Load paired sequences to search from file1 and file2 Files must contain same number of sequences, sequence names must be in same order. Multiple <b>-p</b> allowed, but must come before non-paired files.</dd> 
<dt><b>-P</b> file</dt> 
<dd>Load paired sequences from file File must be interleaved: pairs must follow each other, non-pairs are not allowed. Multiple <b>-p</b> allowed, but must come before non-paired files.</dd> 
<dt><b>-k</b> int</dt> 
<dd>kmer length of bait in bases (&lt;=256, default=31)</dd> 
<dt><b>-n</b> int</dt> 
<dd>If &gt;0: minimum number of k-mer baits needed (default=1) If &lt;=0: allowed number of missed kmers over sequence</dd>
<dd>length</dd></dl>
<dl> 
<dt><b>-d</b></dt> 
<dd>Do not use kmers with microrepeats (DUST-like, see also <b>-D</b>)</dd> 
<dt><b>-D</b> int</dt> 
<dd>Set length of microrepeats in kmers to discard from bait. <br/> - int &gt; 0 microrepeat len in percentage of kmer length. E.g.: <b>-k</b> 17 <b>-D</b> 67 <b>--</b>&gt; 11.39 bases <b>--</b>&gt; 12 bases. <br/> - int &lt; 0 microrepeat len in bases. <br/> - int != 0 implies <b>-d</b>, int=0 turns DUST filter off.</dd> 
<dt><b>-i</b></dt> 
<dd>Selects sequences that do not hit bait</dd> 
<dt><b>-I</b></dt> 
<dd>Selects sequences that hit and do not hit bait (to different files)</dd> 
<dt><b>-r</b></dt> 
<dd>No checking of reverse complement direction</dd> 
<dt><b>-t</b></dt> 
<dd>Number of threads to use (default=0 -&gt; up to 4 CPU cores)</dd>
</dl> <h3>Options for output definition:</h3>
<p>Normally mirabait writes separate result files (named 'bait_match_*' and 'bait_miss_*') for each input to the current directory. For changing this behaviour and other relating to output, use these options:</p>
<dl> 
<dt><b>-c</b></dt> 
<dd>No case change of sequence to denote bait hits</dd> 
<dt><b>-l</b> int</dt> 
<dd>length of a line (FASTA only, default 0=unlimited)</dd> 
<dt><b>-K</b> file</dt> 
<dd>Save kmer statistics to 'file' (see also <b>-B</b>)</dd> 
<dt><b>-N</b> name</dt> 
<dd>Change the prefix 'bait' to &lt;name&gt; Has no effect if <b>-o</b>/-O is used and targets are not directories</dd> 
<dt><b>-o</b> &lt;path&gt;</dt> 
<dd>Save sequences matching bait to path If path is a directory, write separate files into this directory. If not, combine all matching sequences from the input file(s) into a single file specified by the path.</dd> 
<dt><b>-O</b> &lt;path&gt;</dt> 
<dd>Like <b>-o</b>, but for sequences not matching</dd>
</dl> <h3>Other options:</h3>
<dl> 
<dt><b>-T</b> dir</dt> 
<dd>Use 'dir' as directory for temporary files instead of current working directory.</dd> 
<dt><b>-m</b> integer</dt> 
<dd>Memory to use for computing kmer statistics <br/> 0..100 = use percentage of free system memory <br/> &gt;100 = amount of MiB to use (e.g. 16384 for 16 GiB) <br/> Default 75 (75% of free system memory).</dd>
</dl> <h2>Defining files types to load/save:</h2>
<p>Normally mirabait recognises the file types according to the file extension (even when packed). In cases you need to force a certain file type because the file extension is non-standard, use the EMBOSS notation to force a type: &lt;filetype&gt;::&lt;name_of_file&gt;. E.g., to tell that &quot;somefile.dat&quot; is FASTQ, use: fastq::somefile.dat Recognised types are: caf, fasta, fastq, gbf, gbk, gbff, maf and phd.</p>
<p>MIRABAIT will write files in the same file type as the corresponding input files. Examples:</p>
<dl> 
<dt>mirabait <b>-b</b> b.fasta file.fastq</dt> 
 
<dt>mirabait <b>-I</b> <b>-j</b> rrna <b>-p</b> file_1.fastq file_2.fastq</dt> 
 
<dt>mirabait <b>-b</b> b1.fasta <b>-b</b> b2.gbk file.fastq</dt> 
 
<dt>mirabait <b>-b</b> fasta::baits.dat <b>-p</b> fastq::file_1.dat fastq::file_2.dat</dt> 
 
<dt>mirabait <b>-b</b> b.fasta <b>-p</b> file_1.fastq file_2.fastq <b>-P</b> file3.fasta file4.caf</dt> 
 
<dt>mirabait <b>-I</b> <b>-b</b> b.fasta <b>-p</b> file_1.fastq file_2.fastq <b>-P</b> file3.fasta file4.caf</dt> 
 
<dt>mirabait <b>-k</b> 27 <b>-n</b> 10 <b>-b</b> b.fasta file.fastq</dt> 
 
<dt>mirabait <b>-b</b> fasta::b.dat fastq::file.dat</dt> 
 
<dt>mirabait <b>-o</b> /dev/shm/ <b>-b</b> b.fasta <b>-p</b> file_1.fastq file_2.fastq</dt> 
 
<dt>mirabait <b>-o</b> <i>/dev/shm/match</i> <b>-b</b> b.fasta <b>-p</b> file_1.fastq file_2.fastq</dt> 
 
<dt>mirabait <b>-b</b> human_genome.fasta <b>-K</b> HG_kmerstats.mhs.gz <b>-p</b> file1.fastq file2.fastq</dt> 
 
<dt>mirabait <b>-B</b> HG_kmerstats.mhs.gz <b>-p</b> file1.fastq file2.fastq</dt> 
 
<dt>mirabait <b>-d</b> <b>-B</b> HG_kmerstats.mhs.gz <b>-p</b> file1.fastq file2.fastq</dt> 

</dl> <h2>SEE ALSO</h2>
<p>mira(1), miraconvert(1)</p>
<p>A more extensive documentation is provided in the MIRA manual available online at</p>
<dl> 
 
<dd>http://mira-assembler.sourceforge.net/docs/DefinitiveGuideToMIRA.html</dd>
</dl>
<p>On Debian, this can be installed with the mira-doc package and can then be found at /usr/share/doc/mira-assembler/DefinitiveGuideToMIRA.html. On other systems, you may want to check in /usr/local/share/mira/doc or run &quot;locate DefinitiveGuideToMIRA&quot; to find it locally.</p>
<p>You can also subscribe one of the MIRA mailing lists at</p>
<dl> 
 
<dd>http://www.chevreux.org/mira_mailinglists.html</dd>
</dl>
<p>After subscribing, mail general questions to the MIRA talk mailing list:</p>
<dl> 
 
<dd>mira_talk@freelists.org</dd>
</dl> <h2>BUGS</h2>
<p>To report bugs or ask for features, please use the ticketing system at:</p>
<dl> 
 
<dd>http://sourceforge.net/projects/mira-assembler/</dd>
</dl> <h2>AUTHOR</h2>
<p>Bastien Chevreux &lt;bach@chevreux.org&gt;</p>
<p>This manual page was written by Bastien Chevreux &lt;bach@chevreux.org&gt; but can be freely used for any documentation purpose.</p>

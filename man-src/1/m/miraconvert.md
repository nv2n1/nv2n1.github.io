---
title: "miraconvert(1)"
name: "miraconvert"
section: "1"
letter: "m"
url: "/docs/linux/man/1-miraconvert/"
description: "miraconvert – convert assembly and sequencing file types"
---

<p>miraconvert – convert assembly and sequencing file types</p> <h2>SYNOPSIS</h2>
<pre><code>miraconvert [-f &lt;fromtype&gt;] [-t &lt;totype&gt; [-t &lt;totype&gt; ...]] [-aAbCdhimMsuZ] [-cflnNoPqrtvxXyYz {...}] {infile} {outfile} [&lt;totype&gt; &lt;totype&gt; ...]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b> <i>&lt;fromtype&gt;</i></dt> 
<dd>load this type of project files, where fromtype is:</dd>
<dd><i>caf</i> a complete assembly or single sequences from CAF</dd> 
 
<dd><i>maf</i> a complete assembly or single sequences from CAF</dd> 
 
<dd><i>fasta</i> sequences from a FASTA file</dd> 
 
<dd><i>fastq</i> sequences from a FASTQ file</dd> 
 
<dd><i>gb[f|k|ff]</i> sequences from a GenBank file</dd> 
 
<dd><i>phd</i> sequences from a PHD file</dd> 
 
<dd><i>fofnexp</i> sequences in EXP files from file of filenames</dd></dl>
<dl> 
<dt><b>-t</b> <i>&lt;totype&gt;</i></dt> 
<dd>write the sequences/assembly to this type (multiple mentions of <b>-t</b> are allowed):</dd>
<dd><i>ace</i> sequences or complete assembly to ACE</dd> 
 
<dd><i>caf</i> sequences or complete assembly to CAF</dd> 
 
<dd><i>maf</i> sequences or complete assembly to MAF</dd> 
 
<dd><i>sam</i> complete assembly to SAM</dd> 
 
<dd><i>samnbb</i> like above, but leaving out reference (backbones) in mapping assemblies</dd> 
 
<dd><i>gb[f|k|ff]</i> sequences or consensus to GenBank</dd> 
 
<dd><i>gff3</i> consensus to GFF3</dd> 
 
<dd><i>wig</i> assembly coverage info to wiggle file</dd> 
 
<dd><i>gcwig</i> assembly gc content info to wiggle file</dd> 
 
<dd><i>fasta</i> sequences or consensus to FASTA file (qualities to .qual)</dd> 
 
<dd><i>fastq</i> sequences or consensus to FASTQ file</dd> 
 
<dd><i>exp</i> sequences or complete assembly to EXP files in directories. Complete assemblies are suited for gap4 import as directed assembly. Note: using caf2gap to import into gap4 is recommended though</dd> 
 
<dd><i>text</i> complete assembly to text alignment (only when <b>-f</b> is <i>caf</i>, <i>maf</i> or <i>gbf</i>)</dd> 
 
<dd><i>html</i> complete assembly to HTML (only when <b>-f</b> is <i>caf</i>, <i>maf</i> or <i>gbf</i>)</dd> 
 
<dd><i>tcs</i> complete assembly to tcs</dd> 
 
<dd><i>hsnp</i> surrounding of SNP tags (SROc, SAOc, SIOc) to HTML (only when <b>-f</b> is <i>caf</i>, <i>maf</i> or <i>gbf</i>)</dd> 
 
<dd><i>asnp</i> analysis of SNP tags (only when <b>-f</b> is <i>caf</i>, <i>maf</i> or <i>gbf</i>)</dd> 
 
<dd><i>cstats</i> contig statistics file like from MIRA (only when source contains contigs)</dd> 
 
<dd><i>crlist</i> contig read list file like from MIRA (only when source contains contigs)</dd> 
 
<dd><i>maskedfasta</i> reads where sequencing vector is masked out (with X) to FASTA file (qualities to .qual)</dd> 
 
<dd><i>scaf</i> sequences or complete assembly to single sequences CAF</dd></dl>
<dl> 
<dt><b>-a</b></dt> 
<dd>Append to target files instead of rewriting</dd> 
<dt><b>-A</b></dt> 
<dd>Do not Adjust sequence case</dd>
<dd>When reading formats which define clipping points, and saving to formats which do not have clipping information, miraconvert normally adjusts the case of read sequences: lower case for clipped parts, upper case for unclipped parts of reads. Use <b>-A</b> if you do not want this. See also <b>-C</b>.</dd> 
 
<dd>Applies only to files/formats which do not contain contigs.</dd></dl>
<dl> 
<dt><b>-b</b></dt> 
<dd>Blind data</dd>
<dd>Replaces all bases in reads/contigs with a 'c'</dd></dl>
<dl> 
<dt><b>-C</b></dt> 
<dd>Perform hard clip to reads</dd>
<dd>When reading formats which define clipping points, will save only the unclipped part into the result file.</dd> 
 
<dd>Applies only to files/formats which do not contain contigs.</dd></dl>
<dl> 
<dt><b>-d</b></dt> 
<dd>Delete gap only columns</dd>
<dd>When output is contigs: delete columns that are entirely gaps (like after having deleted reads during editing in gap4 or similar)</dd> 
 
<dd>When output is reads: delete gaps in reads</dd></dl>
<dl> 
<dt><b>-F</b></dt> 
<dd>Filter read groups to different files</dd>
<dd>Works only for input files with readgroups (CAF/MAF) 3 (or 4) files generated: one or two for paired, one for unpaired and one for debris reads.</dd> 
 
<dd>Reads in paired file are interlaced by default, use <b>-F</b> twice to create separate files.</dd></dl>
<dl> 
<dt><b>-m</b></dt> 
<dd>Make contigs (only for <b>-t</b> = <i>caf</i> or <i>maf</i>)</dd>
<dd>Encase single reads as contig singlets into the CAF/MAF file.</dd></dl>
<dl> 
<dt><b>-n</b> &lt;filename&gt;</dt> 
<dd>when given, selects only reads or contigs given by name in that file.</dd> 
<dt><b>-N</b> &lt;filename&gt;</dt> 
<dd>like <b>-n</b>, but sorts output according to order given in file.</dd> 
<dt><b>-i</b></dt> 
<dd>when <b>-n</b> is used, inverts the selection</dd> 
<dt><b>-o</b> &lt;quality&gt;t</dt> 
<dd>FASTQ quality Offset (only for <b>-f</b> = 'fastq')</dd>
<dd>Offset of quality values in FASTQ file. Default of 33 loads Sanger/Phred style files, using 0 tries to automatically recognise.</dd></dl>
<dl> 
<dt><b>-P</b> &lt;string&gt;</dt> 
<dd>String with MIRA parameters to be parsed</dd>
<dd>Useful when setting parameters affecting consensus calling like <b>-CO</b>:mrpg etc.</dd> 
 
<dd>E.g.: <b>-P</b> &quot;454_SETTINGS <b>-CO</b>:mrpg=3&quot;</dd></dl>
<dl> 
<dt><b>-q</b> &lt;quality&gt;</dt> 
<dd>Set default quality for bases in file types without quality values. Furthermore, do not stop if expected quality files are missing (e.g. '.fasta')</dd> 
<dt><b>-R</b> &lt;name&gt;</dt> 
<dd>Rename contigs/singlets/reads with given name string to which a counter is appended.</dd>
<dd>Known bug: will create duplicate names if input contains contigs/singlets as well as free reads, i.e. reads not in contigs nor singlets.</dd></dl>
<dl> 
<dt><b>-S</b> &lt;name&gt;</dt> 
<dd>(name)Scheme for renaming reads, important for paired-ends. Only 'solexa' is currently supported.</dd> 
<dt><b>-T</b></dt> 
<dd>When converting single reads, trim/clip away stretches of N and X and ends of reads. Note: remember to use <b>-C</b> to also perform a hard clip (e.g. with FASTA as output).</dd> 
<dt><b>-v</b></dt> 
<dd>Print version number and exit</dd> 
<dt><b>-Y</b> &lt;integer&gt;</dt> 
<dd>Yield. Max (clipped/padded) bases to convert.</dd>
<dd>When used on reads: output will contain first reads of file where length of clipped bases totals at least <b>-Y</b>. When used on contigs: output will contain first contigs of file where length of padded contigs totals at least <b>-Y</b>.</dd></dl>
<p>The following switches work only when input (CAF or MAF) contains contigs. Beware: CAF and MAf can also contain just reads.</p>
<dl> 
<dt><b>-M</b></dt> 
<dd>Do not extract contigs (or their consensus), but the sequence of the reads they are composed of.</dd> 
<dt><b>-r</b> [<i>cCqf</i>]</dt> 
<dd>Recalculate consensus and / or consensus quality values and / or SNP feature tags.</dd>
<dd>'<i>c</i>' recalc cons &amp; cons qualities (with IUPAC)</dd> 
 
<dd>'<i>C</i>' recalc cons &amp; cons qualities (forcing non-IUPAC)</dd> 
 
<dd>'<i>q</i>' recalc consensus qualities only</dd> 
 
<dd>'<i>f</i>' recalc SNP features</dd> 
 
<dd>Note: only the last of <i>cCq</i> is relevant, <i>f</i> works as a switch and can be combined with <i>cQq</i> (e.g. &quot;<b>-r</b> <i>C</i> <b>-r</b> <i>f</i>&quot;)</dd> 
 
<dd>Note: if the CAF/MAF contains multiple strains, recalculation of cons &amp; cons qualities is forced, you can just influence whether IUPACs are used or not.</dd></dl>
<dl> 
<dt><b>-s</b></dt> 
<dd>split output into multiple files instead of creating a single file</dd> 
<dt><b>-u</b></dt> 
<dd>'fillUp strain genomes'</dd>
<dd>Fill holes in the genome of one strain (N or @) with sequence from a consensus of other strains</dd> 
 
<dd>Takes effect only with <b>-r</b> and <b>-t</b> gbf or fasta/q in FASTA/Q: bases filled up are in lower case in GBF: bases filled up are in upper case</dd></dl>
<dl> 
<dt><b>-Q</b> &lt;integer&gt;</dt> 
<dd>Defines minimum quality a consensus base of a strain must have, consensus bases below this will be 'N' Default: 0</dd>
<dd>Only used with <b>-r</b>, and <b>-f</b> is caf/maf and <b>-t</b> is (fasta or gbf)</dd></dl>
<dl> 
<dt><b>-V</b> &lt;integer&gt;</dt> 
<dd>Defines minimum coverage a consensus base of a strain must have, bases with coverage below this will be 'N' Default: 0</dd>
<dd>Only used with <b>-r</b>, and <b>-t</b> is (fasta or gbf)</dd></dl>
<dl> 
<dt><b>-x</b> &lt;integer&gt;</dt> 
<dd>Minimum contig or unclipped read length</dd>
<dd>When loading, discard all contigs / reads with a length less than this value. Default: 0 (=switched off)</dd> 
 
<dd>Note: not applied to reads in contigs!</dd></dl>
<dl> 
<dt><b>-X</b> &lt;integer&gt;</dt> 
<dd>Similar to <b>-x</b> but applies only to reads and then to the clipped length.</dd> 
<dt><b>-y</b> &lt;integer&gt;</dt> 
<dd>Minimum average contig coverage When loading, discard all contigs with an average coverage less than this value. Default: 1</dd> 
<dt><b>-z</b> &lt;integer&gt;</dt> 
<dd>Minimum number of reads in contig When loading, discard all contigs with a number of reads less than this value. Default: 0 (=switched off)</dd> 
<dt><b>-l</b> &lt;integer&gt;</dt> 
<dd>when output as text or HTML: number of bases shown in one alignment line. Default: 60.</dd> 
<dt><b>-c</b> &lt;character&gt;</dt> 
<dd>when output as text or HTML: character used to pad endgaps. Default: ' ' (blank)</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd>miraconvert source.maf dest.sam</dd> 
 
<dd>miraconvert source.caf dest.fasta wig ace</dd> 
 
<dd>miraconvert -x 2000 -y 10 source.caf dest.caf</dd> 
 
<dd>miraconvert -x 40 -C -F -F source.maf .fastq</dd>
</dl> <h2>SEE ALSO</h2>
<p>mira(1), mirabait(1)</p>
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
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>

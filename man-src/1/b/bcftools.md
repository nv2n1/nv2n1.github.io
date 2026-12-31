---

title: "bcftools(1)"
name: "bcftools"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bcftools/"
description: "bcftools – utilities for variant calling and manipulating VCFs and BCFs."
---

<p>bcftools – utilities for variant calling and manipulating VCFs and BCFs.</p> <h2>SYNOPSIS</h2>
<pre><code>bcftools [--version|--version-only] [--help] [COMMAND] [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>BCFtools is a set of utilities that manipulate variant calls in the Variant Call Format (VCF) and its binary counterpart BCF. All commands work transparently with both VCFs and BCFs, both uncompressed and BGZF-compressed.</p>
<p>Most commands accept VCF, bgzipped VCF and BCF with filetype detected automatically even when streaming from a pipe. Indexed VCF and BCF will work in all situations. Un-indexed VCF and BCF and streams will work in most, but not all situations. In general, whenever multiple VCFs are read simultaneously, they must be indexed and therefore also compressed. (Note that files with non-standard index names can be accessed as e.g. &quot;bcftools view -r X:2928329 file.vcf.gz##idx##non-standard-index-name&quot;.)</p>
<p>BCFtools is designed to work on a stream. It regards an input file &quot;-&quot; as the standard input (stdin) and outputs to the standard output (stdout). Several commands can thus be combined with Unix pipes.</p> <h3>VERSION</h3>
<p>This manual page was last updated <b>2025-05-30</b> and refers to bcftools git version <b>1.22</b>.</p> <h3>BCF1</h3>
<p>The obsolete BCF1 format output by versions of samtools &lt;= 0.1.19 is <b>not</b> compatible with this version of bcftools. To read BCF1 files one can use the view command from old versions of bcftools packaged with samtools versions &lt;= 0.1.19 to convert to VCF, which can then be read by this version of bcftools.</p>
 <pre>    samtools-0.1.19/bcftools/bcftools view file.bcf1 | bcftools view</pre> <h3>VARIANT CALLING</h3>
<p>See <i>bcftools call</i> for variant calling from the output of the <i>samtools mpileup</i> command. In versions of samtools &lt;= 0.1.19 calling was done with <i>bcftools view</i>. Users are now required to choose between the old samtools calling model (<i>-c/--consensus-caller</i>) and the new multiallelic calling model (<i>-m/--multiallelic-caller</i>). The multiallelic calling model is recommended for most tasks.</p> <h3>FILTERING EXPRESSIONS</h3>
<p>See <b>EXPRESSIONS</b></p> <h2>LIST OF COMMANDS</h2>
<p>For a full list of available commands, run <b>bcftools</b> without arguments. For a full list of available options, run <b>bcftools</b> <i>COMMAND</i> without arguments.</p>

<p>•<b>annotate</b> .. edit VCF files, add or remove annotations</p>

<p>•<b>call</b> .. SNP/indel calling (former &quot;view&quot;)</p>

<p>•<b>cnv</b> .. Copy Number Variation caller</p>

<p>•<b>concat</b> .. concatenate VCF/BCF files from the same set of samples</p>

<p>•<b>consensus</b> .. create consensus sequence by applying VCF variants</p>

<p>•<b>convert</b> .. convert VCF/BCF to other formats and back</p>

<p>•<b>csq</b> .. haplotype aware consequence caller</p>

<p>•<b>filter</b> .. filter VCF/BCF files using fixed thresholds</p>

<p>•<b>gtcheck</b> .. check sample concordance, detect sample swaps and contamination</p>

<p>•<b>head</b> .. view VCF/BCF file headers</p>

<p>•<b>index</b> .. index VCF/BCF</p>

<p>•<b>isec</b> .. intersections of VCF/BCF files</p>

<p>•<b>merge</b> .. merge VCF/BCF files files from non-overlapping sample sets</p>

<p>•<b>mpileup</b> .. multi-way pileup producing genotype likelihoods</p>

<p>•<b>norm</b> .. normalize indels</p>

<p>•<b>plugin</b> .. run user-defined plugin</p>

<p>•<b>polysomy</b> .. detect contaminations and whole-chromosome aberrations</p>

<p>•<b>query</b> .. transform VCF/BCF into user-defined formats</p>

<p>•<b>reheader</b> .. modify VCF/BCF header, change sample names</p>

<p>•<b>roh</b> .. identify runs of homo/auto-zygosity</p>

<p>•<b>sort</b> .. sort VCF/BCF files</p>

<p>•<b>stats</b> .. produce VCF/BCF stats (former vcfcheck)</p>

<p>•<b>view</b> .. subset, filter and convert VCF and BCF files</p> <h2>LIST OF SCRIPTS</h2>
<p>Some helper scripts are bundled with the bcftools code.</p>

<p>•<b>gff2gff</b> .. converts a GFF file to the format required by <b>bcftools csq</b></p>

<p>•<b>plot-vcfstats</b> .. plots the output of <b>bcftools stats</b></p>

<p>•<b>roh-viz</b> .. creates HTML/JavaScript visualization of <b>bcftools roh</b></p> <h2>COMMANDS AND OPTIONS</h2> <h3>Common Options</h3>
<p>The following options are common to many bcftools commands. See usage for specific commands to see if they apply.</p>
<p><i>FILE</i></p>
<p>Files can be both VCF or BCF, uncompressed or BGZF-compressed. The file &quot;-&quot; is interpreted as standard input. Some tools may require tabix- or CSI-indexed files.</p>
<p><b>-c, --collapse</b> <i>snps</i>|<i>indels</i>|<i>both</i>|<i>all</i>|<i>some</i>|<i>none</i>|<i>id</i></p>
<p>Controls how to treat records with duplicate positions and defines compatible records across multiple input files. Here by &quot;compatible&quot; we mean records which should be considered as identical by the tools. For example, when performing line intersections, the desire may be to consider as identical all sites with matching positions (<b>bcftools isec -c</b> <i>all</i>), or only sites with matching variant type (<b>bcftools isec -c</b> <i>snps</i>  <b>-c</b> <i>indels</i>), or only sites with all alleles identical (<b>bcftools isec -c</b> <i>none</i>).</p><p><i>none</i></p>
<p>only records with identical REF and ALT alleles are compatible</p>
<p><i>some</i></p>
<p>only records where some subset of ALT alleles match are compatible</p>
<p><i>all</i></p>
<p>all records are compatible, regardless of whether the ALT alleles match or not. In the case of records with the same position, only the first will be considered and appear on output.</p>
<p><i>snps</i></p>
<p>any SNP records are compatible, regardless of whether the ALT alleles match or not. For duplicate positions, only the first SNP record will be considered and appear on output.</p>
<p><i>indels</i></p>
<p>all indel records are compatible, regardless of whether the REF and ALT alleles match or not. For duplicate positions, only the first indel record will be considered and appear on output.</p>
<p><i>both</i></p>
<p>abbreviation of &quot;<b>-c</b> <i>indels</i>  <b>-c</b> <i>snps</i>&quot;</p>
<p><i>id</i></p>
<p>only records with identical ID column are compatible.</p> <p><b>-f, --apply-filters</b> <i>LIST</i></p>
<p>Skip sites where FILTER column does not contain any of the strings listed in <i>LIST</i>. For example, to include only sites which have no filters set, use <b>-f</b> <i>.,PASS</i>.</p>
<p><b>--no-version</b></p>
<p>Do not append version and command line information to the output VCF header.</p>
<p><b>-o, --output</b> <i>FILE</i></p>
<p>When output consists of a single stream, write it to <i>FILE</i> rather than to standard output, where it is written by default. The file type is determined automatically from the file name suffix and in case a conflicting <b>-O</b> option is given, the file name suffix takes precedence.</p>
<p><b>-O, --output-type</b> <i>b</i>|<i>u</i>|<i>z</i>|<i>v</i>[0-9]</p>
<p>Output compressed BCF (<i>b</i>), uncompressed BCF (<i>u</i>), compressed VCF (<i>z</i>), uncompressed VCF (<i>v</i>). Use the -Ou option when piping between bcftools subcommands to speed up performance by removing unnecessary compression/decompression and VCF←→BCF conversion.   The compression level of the compressed formats (<i>b</i> and <i>z</i>) can be set by by appending a number between 0-9.</p>
<p><b>-r, --regions</b> <i>chr</i>|<i>chr:pos</i>|<i>chr:beg-end</i>|<i>chr:beg-</i>[,...]</p>
<p>Comma-separated list of regions, see also <b>-R, --regions-file</b>. Overlapping records are matched even when the starting coordinate is outside of the region, unlike the <b>-t/-T</b> options where only the POS coordinate is checked. Note that <b>-r</b> cannot be used in combination with <b>-R</b>.</p>
<p><b>-R, --regions-file</b> <i>FILE</i></p>
<p>Regions can be specified either on command line or in a VCF, BED, or tab-delimited file (the default). The columns of the tab-delimited file can contain either positions (two-column format: CHROM, POS) or intervals (three-column format: CHROM, BEG, END), but not both. Positions are 1-based and inclusive. The columns of the tab-delimited BED file are also CHROM, POS and END (trailing columns are ignored), but coordinates are 0-based, half-open. To indicate that a file be treated as BED rather than the 1-based tab-delimited file, the file must have the &quot;.bed&quot; or &quot;.bed.gz&quot; suffix (case-insensitive). Uncompressed files are stored in memory, while bgzip-compressed and tabix-indexed region files are streamed. Note that sequence names must match exactly, &quot;chr20&quot; is not the same as &quot;20&quot;. Also note that chromosome ordering in <i>FILE</i> will be respected, the VCF will be processed in the order in which chromosomes first appear in <i>FILE</i>. However, within chromosomes, the VCF will always be processed in ascending genomic coordinate order no matter what order they appear in <i>FILE</i>. Note that overlapping regions in <i>FILE</i> can result in duplicated out of order positions in the output. This option requires indexed VCF/BCF files. Note that <b>-R</b> cannot be used in combination with <b>-r</b>.</p>
<p><b>--regions-overlap</b> <i>pos</i>|<i>record</i>|<i>variant</i>|<i>0</i>|<i>1</i>|<i>2</i></p>
<p>This option controls how overlapping records are determined: set to <b>pos</b> or <b>0</b> if the VCF record has to have POS inside a region (this corresponds to the default behavior of <b>-t/-T</b>); set to <b>record</b> or <b>1</b> if also overlapping records with POS outside a region should be included (this is the default behavior of <b>-r/-R</b>, and includes indels with POS at the end of a region, which are technically outside the region); or set to <b>variant</b> or <b>2</b> to include only true overlapping variation (compare the full VCF representation &quot;TA&gt;T-&quot; vs the true sequence variation &quot;A&gt;-&quot;).</p>
<p><b>-s, --samples</b> [^]<i>LIST</i></p>
<p>Comma-separated list of samples to include or exclude if prefixed with &quot;^.&quot; (Note that when multiple samples are to be excluded, the &quot;^&quot; prefix is still present only once, e.g. &quot;^SAMPLE1,SAMPLE2&quot;.) The sample order is updated to reflect that given on the command line. Note that in general tags such as INFO/AC, INFO/AN, etc are not updated to correspond to the subset samples. <b>bcftools view</b> is the exception where some tags will be updated (unless the <b>-I, --no-update</b> option is used; see <b>bcftools view</b> documentation). To use updated tags for the subset in another command one can pipe from <b>view</b> into that command. For example:</p>
 <pre>    bcftools view -Ou -s sample1,sample2 file.vcf | bcftools query -f %INFO/AC\t%INFO/AN\n</pre> <p><b>-S, --samples-file</b> [^]<i>FILE</i></p>
<p>File of sample names to include or exclude if prefixed with &quot;^&quot;. One sample per line. See also the note above for the <b>-s, --samples</b> option. The sample order is updated to reflect that given in the input file. The command <b>bcftools call</b> accepts an optional second column indicating ploidy (0, 1 or 2) or sex (as defined by <b>--ploidy</b>, for example &quot;F&quot; or &quot;M&quot;), for example:</p>
 <pre>    sample1    1
    sample2    2
    sample3    2</pre> <p>or</p>
 <pre>    sample1    M
    sample2    F
    sample3    F</pre> <p>If the second column is not present, the sex &quot;F&quot; is assumed. With <b>bcftools call -C</b> <i>trio</i>, PED file is expected. The program ignores the first column and the last indicates sex (1=male, 2=female), for example:</p>
 <pre>    ignored_column  daughterA fatherA  motherA  2
    ignored_column  sonB      fatherB  motherB  1</pre> <p><b>-t, --targets</b> [^]<i>chr</i>|<i>chr:pos</i>|<i>chr:from-to</i>|<i>chr:from-</i>[,...]</p>
<p>Similar as <b>-r, --regions</b>, but the next position is accessed by streaming the whole VCF/BCF rather than using the tbi/csi index. Both <b>-r</b> and <b>-t</b> options can be applied simultaneously: <b>-r</b> uses the index to jump to a region and <b>-t</b> discards positions which are not in the targets. Unlike <b>-r</b>, targets can be prefixed with &quot;^&quot; to request logical complement. For example, &quot;^X,Y,MT&quot; indicates that sequences X, Y and MT should be skipped. Yet another difference between the <b>-t/-T</b> and <b>-r/-R</b> is that <b>-r/-R</b> checks for proper overlaps and considers both POS and the end position of an indel, while <b>-t/-T</b> considers the POS coordinate only (by default; see also <b>--regions-overlap</b> and <b>--targets-overlap</b>). Note that <b>-t</b> cannot be used in combination with <b>-T</b>.</p>
<p><b>-T, --targets-file</b> [^]<i>FILE</i></p>
<p>Same <b>-t, --targets</b>, but reads regions from a file. Note that <b>-T</b> cannot be used in combination with <b>-t</b>.</p><p>With the <b>call -C</b> <i>alleles</i> command, third column of the targets file must be comma-separated list of alleles, starting with the reference allele. Note that the file must be compressed and indexed. Such a file can be easily created from a VCF using:</p>  <pre>    bcftools query -f'%CHROM\t%POS\t%REF,%ALT\n' file.vcf | bgzip -c &gt; als.tsv.gz &amp;&amp; tabix -s1 -b2 -e2 als.tsv.gz</pre> <p><b>--targets-overlap</b> <i>pos</i>|<i>record</i>|<i>variant</i>|<i>0</i>|<i>1</i>|<i>2</i></p>
<p>Same as <b>--regions-overlap</b> but for <b>-t/-T</b>.</p>
<p><b>--threads</b> <i>INT</i></p>
<p>Use multithreading with <i>INT</i> worker threads. The option is currently used only for the compression of the output stream, only when <i>--output-type</i> is <i>b</i> or <i>z</i>. Default: 0.</p>
<p><b>-v, --verbosity</b> <i>INT</i></p>
<p>Verbosity level. Values bigger than 3 are passed to the underlying HTSlib library so that network issues and other problems occurring at the library level can be investigated.</p>
<p><b>-W</b>[<i>FMT</i>]<b>, -W</b>[=<i>FMT</i>]<b>, --write-index</b>[=<i>FMT</i>]</p>
<p>Automatically index the output files. <i>FMT</i> is optional and can be one of &quot;tbi&quot; or &quot;csi&quot; depending on output file format. Defaults to CSI unless specified otherwise. Can be used only for compressed BCF and VCF output.</p> <h3>bcftools annotate <i>[OPTIONS]</i> <i>FILE</i></h3>
<p>Add or remove annotations.</p>
<p><b>-a, --annotations</b> <i>file</i></p>
<p>Bgzip-compressed and tabix-indexed file with annotations. The file can be VCF, BED, or a tab-delimited file with mandatory columns CHROM, POS (or, alternatively, FROM and TO), optional columns REF and ALT, and arbitrary number of annotation columns. BED files are expected to have the &quot;.bed&quot; or &quot;.bed.gz&quot; suffix (case-insensitive), otherwise a tab-delimited file is assumed. Note that in case of tab-delimited file, the coordinates POS, FROM and TO are one-based and inclusive. When REF and ALT are present, only matching VCF records will be annotated. If the END coordinate is present in the annotation file and given on command line as &quot;-c ~INFO/END&quot;, then VCF records will be matched also by the INFO/END coordinate. If ID is present in the annotation file and given as &quot;-c ~ID&quot;, then VCF records will be matched also by the ID column.  
<br/>
 
<br/>
When multiple ALT alleles are present in the annotation file (given as comma-separated list of alleles), at least one must match one of the alleles in the corresponding VCF record. Similarly, at least one alternate allele from a multi-allelic VCF record must be present in the annotation file.  
<br/>
 
<br/>
Missing values can be added by providing &quot;.&quot; in place of actual value and using the missing value modifier with <b>-c</b>, such as &quot;.TAG&quot;.  
<br/>
 
<br/>
Note that flag types, such as &quot;INFO/FLAG&quot;, can be annotated by including a field with the value &quot;1&quot; to set the flag, &quot;0&quot; to remove it, or &quot;.&quot; to keep existing flags. See also <b>-c, --columns</b> and <b>-h, --header-lines</b>.</p>
 <pre>    # Sample annotation file with columns CHROM, POS, STRING_TAG, NUMERIC_TAG
    1  752566  SomeString      5
    1  798959  SomeOtherString 6</pre> <p><b>-c, --columns</b> <i>list</i></p>
<p>Comma-separated list of columns or tags to carry over from the annotation file (see also <b>-a, --annotations</b>). If the annotation file is not a VCF/BCF, <i>list</i> describes the columns of the annotation file and must include CHROM, POS (or, alternatively, FROM,TO or BEG,END), and optionally REF and ALT. Unused columns which should be ignored can be indicated by &quot;-&quot;.  
<br/>
 
<br/>
If the annotation file is a VCF/BCF, only the edited columns/tags must be present and their order does not matter. The columns ID, QUAL, FILTER, INFO and FORMAT can be edited, where INFO tags can be written both as &quot;INFO/TAG&quot; or simply &quot;TAG&quot;, and FORMAT tags can be written as &quot;FORMAT/TAG&quot; or &quot;FMT/TAG&quot;. The imported VCF annotations can be renamed as &quot;DST_TAG:=SRC_TAG&quot; or &quot;FMT/DST_TAG:=FMT/SRC_TAG&quot;.  
<br/>
 
<br/>
To carry over all INFO annotations, use &quot;INFO&quot;. To add all INFO annotations except &quot;TAG&quot;, use &quot;^INFO/TAG&quot;. By default, existing values are replaced.  
<br/>
 
<br/>
By default, existing tags are overwritten unless the source value is a missing value (i.e. &quot;.&quot;). If also missing values should be carried over (and overwrite existing tags), use &quot;.TAG&quot; instead of &quot;TAG&quot;. To add annotations without overwriting existing values (that is, to add tags that are absent or to add values to existing tags with missing values), use &quot;+TAG&quot; instead of &quot;TAG&quot;. These can be combined, for example &quot;.+TAG&quot; can be used to add TAG even if the source value is missing but only if TAG does not exist in the target file; existing tags will not be overwritten. To append to existing values (rather than replacing or leaving untouched), use &quot;=TAG&quot; (instead of &quot;TAG&quot; or &quot;+TAG&quot;). To replace only existing values without modifying missing annotations, use &quot;-TAG&quot;. As a special case of this, if position needs to be replaced, mark the column with the new coordinate as &quot;-POS&quot;. (Note that in previous releases this used to be &quot;~POS&quot;, now deprecated.)  
<br/>
 
<br/>
To match the record also by ID or INFO/END, in addition to REF and ALT, use &quot;~ID&quot; or &quot;~INFO/END&quot;. Note that this works only for ID and POS, for other fields see the description of <b>-i</b> below.  
<br/>
 
<br/>
If the annotation file is not a VCF/BCF, all new annotations must be defined via <b>-h, --header-lines</b>.  
<br/>
 
<br/>
See also the <b>-l, --merge-logic</b> option.  
<br/>
 
<br/>
<b>Summary of </b>-c, --columns<b>:</b></p>
 <pre>    CHROM,POS,TAG       .. match by chromosome and position, transfer annotation from TAG
    CHROM,POS,-,TAG     .. same as above, but ignore the third column of the annotation file
    CHROM,BEG,END,TAG   .. match by region (BEG,END are synonymous to FROM,TO)
    CHROM,POS,REF,ALT   .. match by CHROM, POS, REF and ALT
    DST_TAG:=SRC_TAG    .. transfer the SRC_TAG using the new name DST_TAG
    INFO                .. transfer all INFO annotations
    ^INFO/TAG           .. transfer all INFO annotations except &quot;TAG&quot;
    TAG       .. add or overwrite existing target value if source is not &quot;.&quot; and skip otherwise
    +TAG      .. add or overwrite existing target value only if it is &quot;.&quot;
    .TAG      .. add or overwrite existing target value even if source is &quot;.&quot;
    .+TAG     .. add new but never overwrite existing tag, regardless of its value; can transfer &quot;.&quot; if target does not exist
    -TAG      .. overwrite existing value, never add new if target does not exist
    =TAG      .. do not overwrite but append value to existing tags
    ~FIELD    .. use this column to match lines with -i/-e expression (see the description of -i below)
    ~ID       .. in addition to CHROM,POS,REF,ALT match by also ID
    ~INFO/END .. in addition to CHROM,POS,REF,ALT match by also INFO/END</pre> <p><b>-C, --columns-file</b> <i>file</i></p>
<p>Read the list of columns from a file (normally given via the <b>-c, --columns</b> option). &quot;-&quot; to skip a column of the annotation file. One column name per row, an additional space- or tab-separated field can be present to indicate the merge logic (normally given via the <b>-l, --merge-logic</b> option). This is useful when many annotations are added at once.</p>
<p><b>-e, --exclude</b> <i>EXPRESSION</i></p>
<p>exclude sites for which <i>EXPRESSION</i> is true. For valid expressions see <b>EXPRESSIONS</b> and the extension described in <b>-i, --include</b> below.</p>
<p><b>--force</b></p>
<p>continue even when parsing errors, such as undefined tags, are encountered. Note this can be an unsafe operation and can result in corrupted BCF files. If this option is used, make sure to sanity check the result thoroughly.</p>
<p><b>-h, --header-lines</b> <i>file</i></p>
<p>Lines to append to the VCF header, see also <b>-c, --columns</b> and <b>-a, --annotations</b>. For example:</p>
 <pre>    ##INFO=&lt;ID=NUMERIC_TAG,Number=1,Type=Integer,Description=&quot;Example header line&quot;&gt;
    ##INFO=&lt;ID=STRING_TAG,Number=1,Type=String,Description=&quot;Yet another header line&quot;&gt;</pre> <p><b>-I, --set-id</b> [+]<i>FORMAT</i></p>
<p>assign ID on the fly. The format is the same as in the <b>query</b> command (see below). By default all existing IDs are replaced. If the format string is preceded by &quot;+&quot;, only missing IDs will be set. For example, one can use</p>
 <pre>    bcftools annotate --set-id +'%CHROM\_%POS\_%REF\_%FIRST_ALT' file.vcf</pre> <p><b>-i, --include</b> <i>EXPRESSION</i></p>
<p>include only sites for which <i>EXPRESSION</i> is true. For valid expressions see <b>EXPRESSIONS</b>.  
<br/>
 
<br/>
Additionally, the command <b>bcftools annotate</b> supports expressions updated from the annotation file dynamically for each record:</p>
 <pre>    # The field 'STR' from the -a file is required to match INFO/TAG in VCF. In the first example
    # the alleles REF,ALT must match, in the second example they are ignored. The option -k is required
    # to output also records that are not annotated. The third example shows the same concept with
    # a numerical expression.
    bcftools annotate -a annots.tsv.gz -c CHROM,POS,REF,ALT,SCORE,~STR -i'TAG={STR}' -k input.vcf
    bcftools annotate -a annots.tsv.gz -c CHROM,POS,-,-,SCORE,~STR     -i'TAG={STR}' -k input.vcf
    bcftools annotate -a annots.tsv.gz -c CHROM,POS,-,-,SCORE,~INT     -i'TAG&gt;{INT}' -k input.vcf</pre> <p><b>-k, --keep-sites</b></p>
<p>keep sites which do not pass <b>-i</b> and <b>-e</b> expressions instead of discarding them</p>
<p><b>-l, --merge-logic</b> <i>tag:first</i>|<i>append</i>|<i>append-missing</i>|<i>unique</i>|<i>sum</i>|<i>avg</i>|<i>min</i>|<i>max</i>[,...]</p>
<p>When multiple regions overlap a single record, this option defines how to treat multiple annotation values when setting <i>tag</i> in the destination file: use the first encountered value ignoring the rest (<i>first</i>); append allowing duplicates (<i>append</i>); append even if the appended value is missing, i.e. is a dot (<i>append-missing</i>); append discarding duplicate values (<i>unique</i>); sum the values (<i>sum</i>, numeric fields only); average the values (<i>avg</i>); use the minimum value (<i>min</i>) or the maximum (<i>max</i>). + Note that this option is intended for use with BED or TAB-delimited annotation files only. Moreover, it is effective only when either <i>REF</i> and <i>ALT</i> or <i>BEG</i> and <i>END</i> <b>--columns</b> are present . + Multiple rules can be given either as a comma-separated list or giving the option multiple times. This is an experimental feature.</p>
<p><b>-m, --mark-sites</b> <i>TAG</i></p>
<p>annotate sites which are present (&quot;+&quot;) or absent (&quot;-&quot;) in the <b>-a</b> file with a new INFO/TAG flag</p>
<p><b>--min-overlap</b> <i>ANN</i>:'VCF'</p>
<p>minimum overlap required as a fraction of the variant in the annotation <b>-a</b> file (<i>ANN</i>), in the target VCF file (<i>:VCF</i>), or both for reciprocal overlap (<i>ANN:VCF</i>). By default overlaps of arbitrary length are sufficient. The option can be used only with the tab-delimited annotation <b>-a</b> file and with <i>BEG</i> and <i>END</i> columns present.</p>
<p><b>--no-version</b></p>
<p>see <b>Common Options</b></p>
<p><b>-o, --output</b> <i>FILE</i></p>
<p>see <b>Common Options</b></p>
<p><b>-O, --output-type</b> <i>b</i>|<i>u</i>|<i>z</i>|<i>v</i>[0-9]</p>
<p>see <b>Common Options</b></p>
<p><b>--pair-logic</b> <i>snps</i>|<i>indels</i>|<i>both</i>|<i>all</i>|<i>some</i>|<i>exact</i>|<i>id</i></p>
<p>Controls how to match records from the annotation file to the target VCF. Effective only when <b>-a</b> is a VCF or BCF. The option replaces the former uninuitive <b>--collapse</b>. See <b>Common Options</b> for more.</p>
<p><b>-r, --regions</b> <i>chr</i>|<i>chr:pos</i>|<i>chr:from-to</i>|<i>chr:from-</i>[,...]</p>
<p>see <b>Common Options</b></p>
<p><b>-R, --regions-file</b> <i>file</i></p>
<p>see <b>Common Options</b></p>
<p><b>--regions-overlap</b> <i>0</i>|<i>1</i>|<i>2</i></p>
<p>see <b>Common Options</b></p>
<p><b>--rename-annots</b> <i>file</i></p>
<p>rename annotations according to the map in <i>file</i>, with &quot;old_name new_name\n&quot; pairs separated by whitespaces, each on a separate line. The old name must be prefixed with the annotation type: INFO, FORMAT, or FILTER.</p>
<p><b>--rename-chrs</b> <i>file</i></p>
<p>rename chromosomes according to the map in <i>file</i>, with &quot;old_name new_name\n&quot; pairs separated by whitespaces, each on a separate line.</p>
<p><b>-s, --samples</b> [^]<i>LIST</i></p>
<p>subset of samples to annotate, see also <b>Common Options</b></p>
<p><b>-S, --samples-file</b> <i>FILE</i></p>
<p>subset of samples to annotate. If the samples are named differently in the target VCF and the <b>-a, --annotations</b> VCF, the name mapping can be given as &quot;src_name dst_name\n&quot;, separated by whitespaces, each pair on a separate line.</p>
<p><b>--single-overlaps</b></p>
<p>use this option to keep memory requirements low with very large annotation files. Note, however, that this comes at a cost, only single overlapping intervals are considered in this mode. This was the default mode until the commit af6f0c9 (Feb 24 2019).</p>
<p><b>--threads</b> <i>INT</i></p>
<p>see <b>Common Options</b></p>
<p><b>-x, --remove</b> <i>list</i></p>
<p>List of annotations to remove. Use &quot;FILTER&quot; to remove all filters or &quot;FILTER/SomeFilter&quot; to remove a specific filter. Similarly, &quot;INFO&quot; can be used to remove all INFO tags and &quot;FORMAT&quot; to remove all FORMAT tags except GT. To remove all INFO tags except &quot;FOO&quot; and &quot;BAR&quot;, use &quot;^INFO/FOO,INFO/BAR&quot; (and similarly for FORMAT and FILTER). &quot;INFO&quot; can be abbreviated to &quot;INF&quot; and &quot;FORMAT&quot; to &quot;FMT&quot;.</p>
<p><b>-v, --verbosity</b> <i>INT</i></p>
<p>see <b>Common Options</b></p>
<p><b>-W</b>[<i>FMT</i>]<b>, -W</b>[=<i>FMT</i>]<b>, --write-index</b>[=<i>FMT</i>]</p>
<p>Automatically index the output file. <i>FMT</i> is optional and can be one of &quot;tbi&quot; or &quot;csi&quot; depending on output file format.</p>
<p><b>Examples:</b></p>
 <pre>    # Remove three fields
    bcftools annotate -x ID,INFO/DP,FORMAT/DP file.vcf.gz
    # Remove all INFO fields and all FORMAT fields except for GT and PL
    bcftools annotate -x INFO,^FORMAT/GT,FORMAT/PL file.vcf
    # Add ID, QUAL and INFO/TAG, not replacing TAG if already present
    bcftools annotate -a src.bcf -c ID,QUAL,+TAG dst.bcf
    # Carry over all INFO and FORMAT annotations except FORMAT/GT
    bcftools annotate -a src.bcf -c INFO,^FORMAT/GT dst.bcf
    # Annotate from a tab-delimited file with six columns (the fifth is ignored),
    # first indexing with tabix. The coordinates are 1-based.
    tabix -s1 -b2 -e2 annots.tab.gz
    bcftools annotate -a annots.tab.gz -h annots.hdr -c CHROM,POS,REF,ALT,-,TAG file.vcf
    # Annotate from a tab-delimited file with regions (1-based coordinates, inclusive)
    tabix -s1 -b2 -e3 annots.tab.gz
    bcftools annotate -a annots.tab.gz -h annots.hdr -c CHROM,FROM,TO,TAG input.vcf
    # Annotate from a bed file (0-based coordinates, half-closed, half-open intervals)
    bcftools annotate -a annots.bed.gz -h annots.hdr -c CHROM,FROM,TO,TAG input.vcf
    # Transfer the INFO/END tag, matching by POS,REF,ALT and ID. This example assumes
    # that INFO/END is already present in the VCF header.
    bcftools annotate -a annots.tab.gz  -c CHROM,POS,~ID,REF,ALT,INFO/END input.vcf
    # For (many) more examples see http://samtools.github.io/bcftools/howtos/annotate.html</pre> <h3>bcftools call <i>[OPTIONS]</i> <i>FILE</i></h3>
<p>This command replaces the former <b>bcftools view</b> caller. Some of the original functionality has been temporarily lost in the process of transition under <i>htslib</i> &lt;http://github.com/samtools/htslib&gt;, but will be added back on popular demand. The original calling model can be invoked with the <b>-c</b> option.</p> <h3>File format options:</h3>
<p><b>--no-version</b></p>
<p>see <b>Common Options</b></p>
<p><b>-o, --output</b> <i>FILE</i></p>
<p>see <b>Common Options</b></p>
<p><b>-O, --output-type</b> <i>b</i>|<i>u</i>|<i>z</i>|<i>v</i>[0-9]</p>
<p>see <b>Common Options</b></p>
<p><b>--ploidy</b> <i>ASSEMBLY</i>[<i>?</i>]</p>
<p>predefined ploidy, use <i>list</i> (or any other unused word) to print a list of all predefined assemblies. Append a question mark to print the actual definition. See also <b>--ploidy-file</b>.</p>
<p><b>--ploidy-file</b> <i>FILE</i></p>
<p>ploidy definition given as a space/tab-delimited list of CHROM, FROM, TO, SEX, PLOIDY. The SEX codes are arbitrary and correspond to the ones used by <b>--samples-file</b>. The default ploidy can be given using the starred records (see below), unlisted regions have ploidy 2. The default ploidy definition is</p>
 <pre>    X 1 60000 M 1
    X 2699521 154931043 M 1
    Y 1 59373566 M 1
    Y 1 59373566 F 0
    MT 1 16569 M 1
    MT 1 16569 F 1
    *  * *     M 2
    *  * *     F 2</pre> <p><b>-r, --regions</b> <i>chr</i>|<i>chr:pos</i>|<i>chr:from-to</i>|<i>chr:from-</i>[,...]</p>
<p>see <b>Common Options</b></p>
<p><b>-R, --regions-file</b> <i>file</i></p>
<p>see <b>Common Options</b></p>
<p><b>--regions-overlap</b> <i>0</i>|<i>1</i>|<i>2</i></p>
<p>see <b>Common Options</b></p>
<p><b>-s, --samples</b> <i>LIST</i></p>
<p>see <b>Common Options</b></p>
<p><b>-S, --samples-file</b> <i>FILE</i></p>
<p>see <b>Common Options</b></p>
<p><b>-t, --targets</b> <i>LIST</i></p>
<p>see <b>Common Options</b></p>
<p><b>-T, --targets-file</b> <i>FILE</i></p>
<p>see <b>Common Options</b></p>
<p><b>--targets-overlap</b> <i>0</i>|<i>1</i>|<i>2</i></p>
<p>see <b>Common Options</b></p>
<p><b>--threads</b> <i>INT</i></p>
<p>see <b>Common Options</b></p>
<p><b>-W</b>[<i>FMT</i>]<b>, -W</b>[=<i>FMT</i>]<b>, --write-index</b>[=<i>FMT</i>]</p>
<p>Automatically index the output file. <i>FMT</i> is optional and can be one of &quot;tbi&quot; or &quot;csi&quot; depending on output file format.</p> <h3>Input/output options:</h3>
<p><b>-A, --keep-alts</b></p>
<p>output all alternate alleles present in the alignments even if they do not appear in any of the genotypes</p>
<p><b>-</b>*<b>, --keep-unseen-allele</b></p>
<p>keep the unobserved allele &lt;*&gt; or &lt;NON_REF&gt;, useful mainly for gVCF output</p>
<p><b>-f, --format-fields</b> <i>list</i></p>
<p>comma-separated list of FORMAT fields to output for each sample. Currently GQ and GP fields are supported. For convenience, the fields can be given as lower case letters. Prefixed with &quot;^&quot; indicates a request for tag removal of auxiliary tags useful only for calling.</p>
<p><b>-F, --prior-freqs</b> <i>AN</i>,<i>AC</i></p>
<p>take advantage of prior knowledge of population allele frequencies. The workflow looks like this:</p>
 <pre>    # Extract AN,AC values from an existing VCF, such 1000Genomes
    bcftools query -f'%CHROM\t%POS\t%REF\t%ALT\t%AN\t%AC\n' 1000Genomes.bcf | bgzip -c &gt; AFs.tab.gz
    # If the tags AN,AC are not already present, use the +fill-tags plugin
    bcftools +fill-tags 1000Genomes.bcf | bcftools query -f'%CHROM\t%POS\t%REF\t%ALT\t%AN\t%AC\n' | bgzip -c &gt; AFs.tab.gz
    tabix -s1 -b2 -e2 AFs.tab.gz
    # Create a VCF header description, here we name the tags REF_AN,REF_AC
    cat AFs.hdr
    ##INFO=&lt;ID=REF_AN,Number=1,Type=Integer,Description=&quot;Total number of alleles in reference genotypes&quot;&gt;
    ##INFO=&lt;ID=REF_AC,Number=A,Type=Integer,Description=&quot;Allele count in reference genotypes for each ALT allele&quot;&gt;
    # Now before calling, stream the raw mpileup output through `bcftools annotate` to add the frequencies
    bcftools mpileup [...] -Ou | bcftools annotate -a AFs.tab.gz -h AFs.hdr -c CHROM,POS,REF,ALT,REF_AN,REF_AC -Ou | bcftools call -mv -F REF_AN,REF_AC [...]</pre> <p><b>-G, --group-samples</b> <i>FILE</i>|<i>-</i></p>
<p>by default, all samples are assumed to come from a single population. This option groups samples into populations and apply the HWE assumption within but not across the populations. <i>FILE</i> is a tab-delimited text file with sample names in the first column and group names in the second column. If <i>-</i> is given instead, no HWE assumption is made at all and single-sample calling is performed. (Note that in low coverage data this inflates the rate of false positives.) The <b>-G</b> option requires the presence of per-sample FORMAT/QS or FORMAT/AD tag generated with <b>bcftools mpileup -a QS</b> (or <b>-a AD</b>).</p>
<p><b>-g, --gvcf</b> <i>INT</i>[,...]</p>
<p>output gVCF blocks of homozygous REF calls, with depth (DP) ranges specified by the list of integers. For example, passing <i>5,15</i> will group sites into two types of gVCF blocks, the first with minimum per-sample DP from the interval [5,15) and the latter with minimum depth 15 or more. In this example, sites with minimum per-sample depth less than 5 will be printed as separate records, outside of gVCF blocks.</p>
<p><b>-i, --insert-missed</b> <i>INT</i></p>
<p>output also sites missed by mpileup but present in <b>-T, --targets-file</b>.</p>
<p><b>-M, --keep-masked-ref</b></p>
<p>output sites where REF allele is N</p>
<p><b>-V, --skip-variants</b> <i>snps</i>|<i>indels</i></p>
<p>skip indel/SNP sites</p>
<p><b>-v, --variants-only</b></p>
<p>output variant sites only</p> <h3>Consensus/variant calling options:</h3>
<p><b>-c, --consensus-caller</b></p>
<p>the original <b>samtools</b>/<b>bcftools</b> calling method (conflicts with <b>-m</b>)</p>
<p><b>-C, --constrain</b> <i>alleles</i>|<i>trio</i></p> <p><i>alleles</i></p>
<p>call genotypes given alleles. See also <b>-T, --targets-file</b>.</p>
<p><i>trio</i></p>
<p>call genotypes given the father-mother-child constraint. See also <b>-s, --samples</b> and <b>-n, --novel-rate</b>.</p> <p><b>-m, --multiallelic-caller</b></p>
<p>alternative model for multiallelic and rare-variant calling designed to overcome known limitations in <b>-c</b> calling model (conflicts with <b>-c</b>)</p>
<p><b>-n, --novel-rate</b> <i>float</i>[,...]</p>
<p>likelihood of novel mutation for constrained <b>-C</b> <i>trio</i> calling. The trio genotype calling maximizes likelihood of a particular combination of genotypes for father, mother and the child P(F=i,M=j,C=k) = P(unconstrained) * Pn + P(constrained) * (1-Pn). By providing three values, the mutation rate Pn is set explicitly for SNPs, deletions and insertions, respectively. If two values are given, the first is interpreted as the mutation rate of SNPs and the second is used to calculate the mutation rate of indels according to their length as Pn=<i>float</i>*exp(-a-b*len), where a=22.8689, b=0.2994 for insertions and a=21.9313, b=0.2856 for deletions [pubmed:23975140]. If only one value is given, the same mutation rate Pn is used for SNPs and indels.</p>
<p><b>-p, --pval-threshold</b> <i>float</i></p>
<p>with <b>-c</b>, accept variant if P(ref|D) &lt; <i>float</i>.</p>
<p><b>-P, --prior</b> <i>float</i></p>
<p>expected substitution rate, or 0 to disable the prior. Only with <b>-m</b>.</p>
<p><b>-t, --targets</b> <i>file</i>|<i>chr</i>|<i>chr:pos</i>|<i>chr:from-to</i>|<i>chr:from-</i>[,...]</p>
<p>see <b>Common Options</b></p>
<p><b>-X, --chromosome-X</b></p>
<p>haploid output for male samples (requires PED file with <b>-s</b>)</p>
<p><b>-Y, --chromosome-Y</b></p>
<p>haploid output for males and skips females (requires PED file with <b>-s</b>)</p> <h3>bcftools cnv <i>[OPTIONS]</i> <i>FILE</i></h3>
<p>Copy number variation caller, requires a VCF annotated with the Illumina’s B-allele frequency (BAF) and Log R Ratio intensity (LRR) values. The HMM considers the following copy number states: CN 2 (normal), 1 (single-copy loss), 0 (complete loss), 3 (single-copy gain).</p> <h3>General Options:</h3>
<p><b>-c, --control-sample</b> <i>string</i></p>
<p>optional control sample name. If given, pairwise calling is performed and the <b>-P</b> option can be used</p>
<p><b>-f, --AF-file</b> <i>file</i></p>
<p>read allele frequencies from a tab-delimited file with the columns CHR,POS,REF,ALT,AF</p>
<p><b>-o, --output-dir</b> <i>path</i></p>
<p>output directory</p>
<p><b>-p, --plot-threshold</b> <i>float</i></p>
<p>call <b>matplotlib</b> to produce plots for chromosomes with quality at least <i>float</i>, useful for visual inspection of the calls. With <b>-p 0</b>, plots for all chromosomes will be generated. If not given, a <b>matplotlib</b> script will be created but not called.</p>
<p><b>-r, --regions</b> <i>chr</i>|<i>chr:pos</i>|<i>chr:from-to</i>|<i>chr:from-</i>[,...]</p>
<p>see <b>Common Options</b></p>
<p><b>-R, --regions-file</b> <i>file</i></p>
<p>see <b>Common Options</b></p>
<p><b>--regions-overlap</b> <i>0</i>|<i>1</i>|<i>2</i></p>
<p>see <b>Common Options</b></p>
<p><b>-s, --query-sample</b> <i>string</i></p>
<p>query sample name</p>
<p><b>-t, --targets</b> <i>LIST</i></p>
<p>see <b>Common Options</b></p>
<p><b>-T, --targets-file</b> <i>FILE</i></p>
<p>see <b>Common Options</b></p>
<p><b>--targets-overlap</b> <i>0</i>|<i>1</i>|<i>2</i></p>
<p>see <b>Common Options</b></p>
<p><b>-v, --verbosity</b> <i>INT</i></p>
<p>see <b>Common Options</b></p> <h3>HMM Options:</h3>
<p><b>-a, --aberrant</b> <i>float</i>[,<i>float</i>]</p>
<p>fraction of aberrant cells in query and control. The hallmark of duplications and contaminations is the BAF value of heterozygous markers which is dependent on the fraction of aberrant cells. Sensitivity to smaller fractions of cells can be increased by setting <b>-a</b> to a lower value. Note however, that this comes at the cost of increased false discovery rate.</p>
<p><b>-b, --BAF-weight</b> <i>float</i></p>
<p>relative contribution from BAF</p>
<p><b>-d, --BAF-dev</b> <i>float</i>[,<i>float</i>]</p>
<p>expected BAF deviation in query and control, i.e. the noise observed in the data.</p>
<p><b>-e, --err-prob</b> <i>float</i></p>
<p>uniform error probability</p>
<p><b>-l, --LRR-weight</b> <i>float</i></p>
<p>relative contribution from LRR. With noisy data, this option can have big effect on the number of calls produced. In truly random noise (such as in simulated data), the value should be set high (1.0), but in the presence of systematic noise when LRR are not informative, lower values result in cleaner calls (0.2).</p>
<p><b>-L, --LRR-smooth-win</b> <i>int</i></p>
<p>reduce LRR noise by applying moving average given this window size</p>
<p><b>-O, --optimize</b> <i>float</i></p>
<p>iteratively estimate the fraction of aberrant cells, down to the given fraction. Lowering this value from the default 1.0 to say, 0.3, can help discover more events but also increases noise</p>
<p><b>-P, --same-prob</b> <i>float</i></p>
<p>the prior probability of the query and the control sample being the same. Setting to 0 calls both independently, setting to 1 forces the same copy number state in both.</p>
<p><b>-x, --xy-prob</b> <i>float</i></p>
<p>the HMM probability of transition to another copy number state. Increasing this values leads to smaller and more frequent calls.</p> <h3>bcftools concat <i>[OPTIONS]</i> <i>FILE1</i> <i>FILE2</i> [...]</h3>
<p>Concatenate or combine VCF/BCF files. All source files must have the same sample columns appearing in the same order. Can be used, for example, to concatenate chromosome VCFs into one VCF, or combine a SNP VCF and an indel VCF into one. The input files must be sorted by chr and position. The files must be given in the correct order to produce sorted VCF on output unless the <b>-a, --allow-overlaps</b> option is specified. With the --naive option, the files are concatenated without being recompressed, which is very fast..</p>
<p><b>-a, --allow-overlaps</b></p>
<p>First coordinate of the next file can precede last record of the current file.</p>
<p><b>-c, --compact-PS</b></p>
<p>Do not output PS tag at each site, only at the start of a new phase set block.</p>
<p><b>-d, --rm-dups</b> <i>snps</i>|<i>indels</i>|<i>both</i>|<i>all</i>|<i>exact</i></p>
<p>Output duplicate records of specified type present in multiple files only once. Note that records duplicate within one file are not removed with this option, for that use <b>bcftools norm -d</b> instead.
<br/>
In other words, the default behavior of the program is similar to unix &quot;cat&quot; in that when two files contain a record with the same position, that position will appear twice on output. With <b>-d</b>, every line that finds a matching record in another file will be printed only once.
<br/>
Requires <b>-a, --allow-overlaps</b>.</p>
<p><b>-D, --remove-duplicates</b></p>
<p>Alias for <b>-d exact</b></p>
<p><b>-f, --file-list</b> <i>FILE</i></p>
<p>Read file names from <i>FILE</i>, one file name per line.</p>
<p><b>-l, --ligate</b></p>
<p>Ligate phased VCFs by matching phase at overlapping haplotypes. Note that the option is intended for VCFs with perfect overlap, sites in overlapping regions present in one but missing in the other are dropped.</p>
<p><b>--ligate-force</b></p>
<p>Keep all sites and ligate even non-overlapping chunks and chunks with imperfect overlap</p>
<p><b>--ligate-warn</b></p>
<p>Drop sites in imperfect overlaps</p>
<p><b>--no-version</b></p>
<p>see <b>Common Options</b></p>
<p><b>-n, --naive</b></p>
<p>Concatenate VCF or BCF files without recompression. This is very fast but requires that all files are of the same type (all VCF or all BCF) and have the same headers. This is because all tags and chromosome names in the BCF body rely on the order of the contig and tag definitions in the header. A header check compatibility is performed and the program throws an error if it is not safe to use the option.</p>
<p><b>--naive-force</b></p>
<p>Same as --naive, but header compatibility is not checked. Dangerous, use with caution.</p>
<p><b>-o, --output</b> <i>FILE</i></p>
<p>see <b>Common Options</b></p>
<p><b>-O, --output-type</b> <i>b</i>|<i>u</i>|<i>z</i>|<i>v</i>[0-9]</p>
<p>see <b>Common Options</b></p>
<p><b>-q, --min-PQ</b> <i>INT</i></p>
<p>Break phase set if phasing quality is lower than <i>INT</i></p>
<p><b>-r, --regions</b> <i>chr</i>|<i>chr:pos</i>|<i>chr:from-to</i>|<i>chr:from-</i>[,...]</p>
<p>see <b>Common Options</b>. Requires <b>-a, --allow-overlaps</b>.</p>
<p><b>-R, --regions-file</b> <i>FILE</i></p>
<p>see <b>Common Options</b>. Requires <b>-a, --allow-overlaps</b>.</p>
<p><b>--regions-overlap</b> <i>0</i>|<i>1</i>|<i>2</i></p>
<p>see <b>Common Options</b></p>
<p><b>--threads</b> <i>INT</i></p>
<p>see <b>Common Options</b></p>
<p><b>-v, --verbosity</b> <i>INT</i></p>
<p>see <b>Common Options</b></p>
<p><b>-W</b>[<i>FMT</i>]<b>, -W</b>[=<i>FMT</i>]<b>, --write-index</b>[=<i>FMT</i>]</p>
<p>Automatically index the output file. <i>FMT</i> is optional and can be one of &quot;tbi&quot; or &quot;csi&quot; depending on output file format.</p> <h3>bcftools consensus <i>[OPTIONS]</i> <i>FILE</i></h3>
<p>Create consensus sequence by applying VCF variants to a reference fasta file. By default, the program will apply all ALT variants to the reference fasta to obtain the consensus sequence. Using the <b>--sample</b> (and, optionally, <b>--haplotype</b>) option will apply genotype (haplotype) calls from FORMAT/GT. Note that the program does not act as a primitive variant caller and ignores allelic depth information, such as INFO/AD or FORMAT/AD. For that, consider using the <b>setGT</b> plugin.</p>
<p><b>-a, --absent</b> <i>CHAR</i></p>
<p>replace positions absent from VCF with CHAR</p>
<p><b>-c, --chain</b> <i>FILE</i></p>
<p>write a chain file for liftover</p>
<p><b>-e, --exclude</b> <i>EXPRESSION</i></p>
<p>exclude sites for which <i>EXPRESSION</i> is true. For valid expressions see <b>EXPRESSIONS</b>.</p>
<p><b>-f, --fasta-ref</b> <i>FILE</i></p>
<p>reference sequence in fasta format</p>
<p><b>-H, --haplotype</b> N|<i>R</i>|<i>A</i>|<i>I</i>|<i>LR</i>|<i>LA</i>|<i>SR</i>|<i>SA</i>|<i>NpIu</i></p>
<p>choose which allele from the FORMAT/GT field to use (the codes are case-insensitive):</p><p><i>N</i></p>
<p>N={1,2,3,...}, the allele index within the genotype, regardless of phasing</p>
<p><i>R</i></p>
<p>the REF allele (in heterozygous genotypes)</p>
<p><i>A</i></p>
<p>the ALT allele (in heterozygous genotypes)</p>
<p><i>I</i></p>
<p>IUPAC code for all genotypes</p>
<p><i>LR, LA</i></p>
<p>the longer allele. If both have the same length, use the REF allele (LR), or the ALT allele (LA)</p>
<p><i>SR, SA</i></p>
<p>the shorter allele. If both have the same length, use the REF allele (SR), or the ALT allele (SA)</p>
<p><i>NpIu</i></p>
<p>N={1,2,3,...}, the allele index within genotype for phased genotypes and IUPAC code for unphased genotypes. For example, <i>1pIu</i> or <i>2pIu</i></p> <p>Note that the <b>-H, --haplotype</b> option requires the <b>-s, --samples</b> option, unless exactly one sample is present in the VCF</p>
<p><b>-i, --include</b> <i>EXPRESSION</i></p>
<p>include only sites for which <i>EXPRESSION</i> is true. For valid expressions see <b>EXPRESSIONS</b>.</p>
<p><b>-I, --iupac-codes</b></p>
<p>output variants in the form of IUPAC ambiguity codes determined from FORMAT/GT fields. By default all samples are used and can be subset with <b>-s, --samples</b> and <b>-S, --samples-file</b>. Use <b>-s -</b> to ignore samples and use only the REF and ALT columns. NOTE: prior to version 1.17 the IUPAC codes were determined solely from REF,ALT columns and sample genotypes were not considered.</p>
<p><b>--mark-del</b> <i>CHAR</i></p>
<p>instead of removing sequence, insert character CHAR for deletions</p>
<p><b>--mark-ins</b> <i>uc</i>|<i>lc</i>|<i>CHAR</i></p>
<p>highlight inserted sequence in uppercase (uc), lowercase (lc), or a provided character CHAR, leaving the rest of the sequence as is</p>
<p><b>--mark-snv</b> <i>uc</i>|<i>lc</i></p>
<p>highlight substitutions in uppercase (uc), lowercase (lc), or a provided character CHAR, leaving the rest of the sequence as is</p>
<p><b>-m, --mask</b> <i>FILE</i></p>
<p>BED file or TAB file with regions to be replaced with N (the default) or as specified by the next <b>--mask-with</b> option. See discussion of <b>--regions-file</b> in <b>Common Options</b> for file format details.</p>
<p><b>--mask-with</b> <i>CHAR</i>|<i>lc</i>|<i>uc</i></p>
<p>replace sequence from <b>--mask</b> with CHAR, skipping overlapping variants, or change to lowercase (lc) or uppercase (uc)</p>
<p><b>-M, --missing</b> <i>CHAR</i></p>
<p>instead of skipping the missing genotypes, output the character CHAR (e.g. &quot;?&quot;)</p>
<p><b>-o, --output</b> <i>FILE</i></p>
<p>write output to a file</p>
<p><b>--regions-overlap</b> <i>0</i>|<i>1</i>|<i>2</i></p>
<p>how to treat VCF variants overlapping the target region in the fasta file: see <b>Common Options</b></p>
<p><b>-s, --samples</b> <i>LIST</i></p>
<p>apply variants of the listed samples. See also the option <b>-I, --iupac-codes</b></p>
<p><b>-S, --samples-file</b> <i>FILE</i></p>
<p>apply variants of the samples listed in the file. See also the option <b>-I, --iupac-codes</b></p>
<p><b>-v, --verbosity</b> <i>INT</i></p>
<p>see <b>Common Options</b></p>
<p><b>Examples:</b></p>
 <pre>    # Apply variants present in sample &quot;NA001&quot;, output IUPAC codes for hets
    bcftools consensus -i -s NA001 -f in.fa in.vcf.gz &gt; out.fa
    # Create consensus for one region. The fasta header lines are then expected
    # in the form &quot;&gt;chr:from-to&quot;. Ignore samples and consider only the REF and ALT columns
    samtools faidx ref.fa 8:11870-11890 | bcftools consensus -s - in.vcf.gz -o out.fa
    # For more examples see http://samtools.github.io/bcftools/howtos/consensus-sequence.html</pre> <p><b>Notes:</b></p>
<p>Masking options are applied in the following order</p>
<p>1.mask regions with <b>--mask-with</b> character if <b>--mask</b> is given. All overlapping VCF variants are ignored</p>

<p>2.replace sequence not mentioned in the VCF with the requested character if <b>--absent</b> is given</p>

<p>3.finally apply <b>--mark-del</b>, <b>--mark-ins</b>, <b>--mark-snv</b> masks</p> <h3>bcftools convert <i>[OPTIONS]</i> <i>FILE</i></h3> <h3>VCF input options:</h3>
<p><b>-e, --exclude</b> <i>EXPRESSION</i></p>
<p>exclude sites for which <i>EXPRESSION</i> is true. For valid expressions see <b>EXPRESSIONS</b>.</p>
<p><b>-i, --include</b> <i>EXPRESSION</i></p>
<p>include only sites for which <i>EXPRESSION</i> is true. For valid expressions see <b>EXPRESSIONS</b>.</p>
<p><b>-r, --regions</b> <i>chr</i>|<i>chr:pos</i>|<i>chr:from-to</i>|<i>chr:from-</i>[,...]</p>
<p>see <b>Common Options</b></p>
<p><b>-R, --regions-file</b> <i>FILE</i></p>
<p>see <b>Common Options</b></p>
<p><b>--regions-overlap</b> <i>0</i>|<i>1</i>|<i>2</i></p>
<p>see <b>Common Options</b></p>
<p><b>-s, --samples</b> <i>LIST</i></p>
<p>see <b>Common Options</b></p>
<p><b>-S, --samples-file</b> <i>FILE</i></p>
<p>see <b>Common Options</b></p>
<p><b>-t, --targets</b> <i>LIST</i></p>
<p>see <b>Common Options</b></p>
<p><b>-T, --targets-file</b> <i>FILE</i></p>
<p>see <b>Common Options</b></p>
<p><b>--targets-overlap</b> <i>0</i>|<i>1</i>|<i>2</i></p>
<p>see <b>Common Options</b></p>
<p><b>-W</b>[<i>FMT</i>]<b>, -W</b>[=<i>FMT</i>]<b>, --write-index</b>[=<i>FMT</i>]</p>
<p>Automatically index the output file. <i>FMT</i> is optional and can be one of &quot;tbi&quot; or &quot;csi&quot; depending on output file format.</p> <h3>General options:</h3>
<p><b>--no-version</b></p>
<p>see <b>Common Options</b></p>
<p><b>-o, --output</b> <i>FILE</i></p>
<p>see <b>Common Options</b></p>
<p><b>-O, --output-type</b> <i>b</i>|<i>u</i>|<i>z</i>|<i>v</i>[0-9]</p>
<p>see <b>Common Options</b></p>
<p><b>--threads</b> <i>INT</i></p>
<p>see <b>Common Options</b></p>
<p><b>-v, --verbosity</b> <i>INT</i></p>
<p>see <b>Common Options</b></p> <h3>GEN/SAMPLE conversion:</h3>
<p><b>-G, --gensample2vcf</b> <i>prefix</i> or <i>gen-file</i>,<i>sample-file</i></p>
<p>convert IMPUTE2 output to VCF. One of the ID columns (&quot;SNP ID&quot; or &quot;rsID&quot; in <i></i> &lt;https://www.cog-genomics.org/plink/2.0/formats#gen&gt;) must be of the form &quot;CHROM:POS_REF_ALT&quot; to detect possible strand swaps.  
<br/>
When the <b>--vcf-ids</b> option is given, the other column (autodetected) is used to fill the ID column of the VCF.  
<br/>
See also <b>-g</b> and <b>--3N6</b> options.</p>
<p><b>-g, --gensample</b> <i>prefix</i> or <i>gen-file</i>,<i>sample-file</i></p>
<p>convert from VCF to gen/sample format used by IMPUTE2 and SHAPEIT. The columns of .gen file format are ID1,ID2,POS,A,B followed by three genotype probabilities P(AA), P(AB), P(BB) for each sample. In order to prevent strand swaps, the program uses IDs of the form &quot;CHROM:POS_REF_ALT&quot;. When the <b>--vcf-ids</b> option is given, the second column is set to match the ID column of the VCF.  
<br/>
See also <b>-G</b> and <b>--3N6</b> options.  
<br/>
The file .gen and .sample file format are:</p>
 <pre>  .gen (with --3N6 --vcf-ids)
  ---------------------------
  chr1 1:111485207_G_A rsID1 111485207 G A 0 1 0 0 1 0
  chr1 1:111494194_C_T rsID2 111494194 C T 0 1 0 0 0 1
  .gen (with --vcf-ids)
  ---------------------------
  1:111485207_G_A rsID1 111485207 G A 0 1 0 0 1 0
  1:111494194_C_T rsID2 111494194 C T 0 1 0 0 0 1
  .gen (the default)
  ------------------------------
  1:111485207_G_A 1:111485207_G_A 111485207 G A 0 1 0 0 1 0
  1:111494194_C_T 1:111494194_C_T 111494194 C T 0 1 0 0 0 1
  .sample
  -------
  ID_1 ID_2 missing
  0 0 0
  sample1 sample1 0
  sample2 sample2 0</pre> <p><b>--3N6</b></p>
<p>Expect/Create files in the 3*N+6 column format. This is the new .gen file format with the first column containing the chromosome name, see <i></i> &lt;https://www.cog-genomics.org/plink/2.0/formats#gen&gt;</p>
<p><b>--tag</b> <i>STRING</i></p>
<p>tag to take values for .gen file: GT,PL,GL,GP</p>
<p><b>--sex</b> <i>FILE</i></p>
<p>output sex column in the sample file. The FILE format is</p>
 <pre>    MaleSample    M
    FemaleSample  F</pre> <p><b>--vcf-ids</b></p>
<p>output VCF IDs in the second column instead of CHROM:POS_REF_ALT</p> <h3>gVCF conversion:</h3>
<p><b>--gvcf2vcf</b></p>
<p>convert gVCF to VCF, expanding REF blocks into sites. Note that the <b>-i</b> and <b>-e</b> options work differently with this switch. In this situation the filtering expressions define which sites should be expanded and which sites should be left unmodified, but all sites are printed on output. In order to drop sites, stream first through <b>bcftools view</b>.</p>
<p><b>-f, --fasta-ref</b> <i>file</i></p>
<p>reference sequence in fasta format. Must be indexed with samtools faidx</p> <h3>HAP/SAMPLE conversion:</h3>
<p><b>--hapsample2vcf</b> <i>prefix</i> or <i>hap-file</i>,<i>sample-file</i></p>
<p>convert from hap/sample format to VCF. The columns of .hap file are similar to .gen file above, but there are only two haplotype columns per sample. Note that the first or the second column of the .hap file is expected to be in the form &quot;CHR:POS_REF_ALT[_END]&quot;, with the _END being optional for defining the INFO/END tag when ALT is a symbolic allele. For example:</p>
 <pre>  .hap (with --vcf-ids)
  ---------------------
  1:111485207_G_A rsID1 111485207 G A 0 1 0 0
  1:111495231_A_&lt;DEL&gt;_111495784 rsID3 111495231 A &lt;DEL&gt; 0 0 1 0
  .hap (the default)
  ------------------
  1 1:111485207_G_A 111485207 G A 0 1 0 0
  1 1:111495231_A_&lt;DEL&gt;_111495784 111495231 A &lt;DEL&gt; 0 0 1 0</pre> <p><b>--hapsample</b> <i>prefix</i> or <i>hap-file</i>,<i>sample-file</i></p>
<p>convert from VCF to hap/sample format used by IMPUTE2 and SHAPEIT. The columns of .hap file begin with ID,RSID,POS,REF,ALT. In order to prevent strand swaps, the program uses IDs of the form &quot;CHROM:POS_REF_ALT&quot;.</p>
<p><b>--haploid2diploid</b></p>
<p>with <b>-h</b> option converts haploid genotypes to homozygous diploid genotypes. For example, the program will print <i>0 0</i> instead of the default <i>0 -</i>. This is useful for programs which do not handle haploid genotypes correctly.</p>
<p><b>--sex</b> <i>FILE</i></p>
<p>output sex column in the sample file. The FILE format is</p>
 <pre>    MaleSample    M
    FemaleSample  F</pre> <p><b>--vcf-ids</b></p>
<p>the second column of the .hap file holds the VCF ids, the first column is of the form &quot;CHR:POS_REF_ALT[_END]&quot;. Without the option, the format follows <i></i> &lt;https://www.cog-genomics.org/plink/2.0/formats#haps&gt; with ids (the second column) of the form &quot;CHR:POS_REF_ALT[_END]&quot;</p> <h3>HAP/LEGEND/SAMPLE conversion:</h3>
<p><b>-H, --haplegendsample2vcf</b> <i>prefix</i> or <i>hap-file</i>,<i>legend-file</i>,<i>sample-file</i></p>
<p>convert from hap/legend/sample format used by IMPUTE2 to VCF. See also <b>-h, --hapslegendsample</b> below.</p>
<p><b>-h, --haplegendsample</b> <i>prefix</i> or <i>hap-file</i>,<i>legend-file</i>,<i>sample-file</i></p>
<p>convert from VCF to hap/legend/sample format used by IMPUTE2 and SHAPEIT. The columns of .legend file ID,POS,REF,ALT. In order to prevent strand swaps, the program uses IDs of the form &quot;CHROM:POS_REF_ALT&quot;. The .sample file is quite basic at the moment with columns for population, group and sex expected to be edited by the user. For example:</p>
 <pre>  .hap
  -----
  0 1 0 0 1 0
  0 1 0 0 0 1
  .legend
  -------
  id position a0 a1
  1:111485207_G_A 111485207 G A
  1:111494194_C_T 111494194 C T
  .sample
  -------
  sample population group sex
  sample1 sample1 sample1 2
  sample2 sample2 sample2 2</pre> <p><b>--haploid2diploid</b></p>
<p>with <b>-h</b> option converts haploid genotypes to homozygous diploid genotypes. For example, the program will print <i>0 0</i> instead of the default <i>0 -</i>. This is useful for programs which do not handle haploid genotypes correctly.</p>
<p><b>--sex</b> <i>FILE</i></p>
<p>output sex column in the sample file. The FILE format is</p>
 <pre>    MaleSample    M
    FemaleSample  F</pre> <p><b>--vcf-ids</b></p>
<p>output VCF IDs instead of &quot;CHROM:POS_REF_ALT&quot;. Note that this option can be used with <b>--haplegendsample</b> but not with <b>--haplegendsample2vcf</b>.</p> <h3>TSV conversion:</h3>
<p><b>--tsv2vcf</b> <i>file</i></p>
<p>convert from TSV (tab-separated values) format (such as generated by 23andMe) to VCF. The input file fields can be tab- or space- delimited</p>
<p><b>-c, --columns</b> <i>list</i></p>
<p>comma-separated list of fields in the input file. In the current version, the fields CHROM, POS, ID, and AA or REF, ALT are expected and can appear in arbitrary order. Columns which should be ignored in the input file can be indicated by &quot;-&quot;. The AA field lists alleles on the forward reference strand, for example &quot;CC&quot; or &quot;CT&quot; for diploid genotypes or &quot;C&quot; for haploid genotypes (sex chromosomes). Insertions and deletions are supported only with REF and ALT but not with AA. Missing data can be indicated with &quot;--&quot; or &quot;.&quot;.</p>
<p><b>-f, --fasta-ref</b> <i>file</i></p>
<p>reference sequence in fasta format. Must be indexed with samtools faidx</p>
<p><b>-s, --samples</b> <i>LIST</i></p>
<p>list of sample names. See <b>Common Options</b></p>
<p><b>-S, --samples-file</b> <i>FILE</i></p>
<p>file of sample names. See <b>Common Options</b></p>
<p><b>Example:</b></p>
 <pre># Convert 23andme results into VCF
bcftools convert -c ID,CHROM,POS,AA -s SampleName -f 23andme-ref.fa --tsv2vcf 23andme.txt -o out.vcf.gz
# Convert tab-delimited file into a sites-only VCF (no genotypes), in this example first column to be ignored
bcftools convert -c -,CHROM,POS,REF,ALT -f ref.fa --tsv2vcf calls.txt -o out.bcf</pre> <h3>bcftools csq <i>[OPTIONS]</i> <i>FILE</i></h3>
<p>Haplotype aware consequence predictor which correctly handles combined variants such as MNPs split over multiple VCF records, SNPs separated by an intron (but adjacent in the spliced transcript) or nearby frame-shifting indels which in combination in fact are not frame-shifting.</p>
<p>The output VCF is annotated with INFO/BCSQ and FORMAT/BCSQ tag (configurable with the <b>-c</b> option). The latter is a bitmask of indexes to INFO/BCSQ, with interleaved haplotypes. See the usage examples below for using the %TBCSQ converter in <b>query</b> for extracting a more human readable form from this bitmask. The construction of the bitmask limits the number of consequences that can be referenced per sample in the FORMAT/BCSQ tags. By default this is 15, but if more are required, see the <b>--ncsq</b> option.</p>
<p>Note that the program annotates only records with a functional consequence and intergenic regions will pass through unchanged.</p>
<p>The program requires on input a VCF/BCF file, the reference genome in fasta format (<b>--fasta-ref</b>) and genomic features in the GFF3 format downloadable from the Ensembl website (<b>--gff-annot</b>), and outputs an annotated VCF/BCF file. Currently, only Ensembl GFF3 files are supported.</p>
<p>By default, the input VCF should be phased. If phase is unknown, or only partially known, the <b>--phase</b> option can be used to indicate how to handle unphased data. Alternatively, haplotype aware calling can be turned off with the <b>--local-csq</b> option.</p>
<p>If conflicting (overlapping) variants within one haplotype are detected, a warning will be emitted and predictions will be based on only the first variant in the analysis.</p>
<p>Symbolic alleles are not supported. They will remain unannotated in the output VCF and are ignored for the prediction analysis.</p>
<p><b>-B, --trim-protein-seq</b> <i>INT</i></p>
<p>abbreviate protein-changing predictions to maximum of INT aminoacids. For example, instead of writing the whole modified protein sequence with potentially hundreds of aminoacids, with <b>-B 1</b> only an abbreviated version such as <i>25E..329&gt;25G..94</i> will be written.</p>
<p><b>-C, --genetic-code</b> <i>INT</i>|<i>l</i></p>
<p>specify the genetic code table to use, <i>l</i> to print a list of supported tables</p>
<p><b>-c, --custom-tag</b> <i>STRING</i></p>
<p>use this custom tag to store consequences rather than the default BCSQ tag</p>
<p><b>--dump-gff</b> <i>FILE</i></p>
<p>dump the parsed GFF into a gzipped FILE. Intended for debugging purposes, shows how is the input GFF viewed by the program.</p>
<p><b>-e, --exclude</b> <i>EXPRESSION</i></p>
<p>exclude sites for which <i>EXPRESSION</i> is true. For valid expressions see <b>EXPRESSIONS</b>.</p>
<p><b>-f, --fasta-ref</b> <i>FILE</i></p>
<p>reference sequence in fasta format (required)</p>
<p><b>--force</b></p>
<p>run even if some sanity checks fail. Currently the option enables skipping transcripts in malformatted GFFs with incorrect phase</p>
<p><b>-g, --gff-annot</b> <i>FILE</i></p>
<p>GFF3 annotation file (required), such as <i></i> &lt;http://ftp.ensembl.org/pub/current_gff3/homo_sapiens/&gt;. The script <b>gff2gff</b> can help with conversion from non-standard GFF formats. An example of a minimal working GFF file:</p>
 <pre>    # The program looks for &quot;CDS&quot;, &quot;exon&quot;, &quot;three_prime_UTR&quot; and &quot;five_prime_UTR&quot; lines,
    # looks up their parent transcript (determined from the &quot;Parent=transcript:&quot; attribute),
    # the gene (determined from the transcript's &quot;Parent=gene:&quot; attribute), and the biotype
    # (the most interesting is &quot;protein_coding&quot;).
    #
    # Empty and commented lines are skipped, the following GFF columns are required
    #   1.  chromosome
    #   2.  IGNORED
    #   3.  type (CDS, exon, three_prime_UTR, five_prime_UTR, gene, transcript, etc.)
    #   4.  start of the feature (1-based)
    #   5.  end of the feature (1-based)
    #   6.  IGNORED
    #   7.  strand (+ or -)
    #   8.  phase (0, 1, 2 or .)
    #   9.  semicolon-separated attributes (see below)
    #
    # Attributes required for
    #   gene lines:
    #   - ID=gene:&lt;gene_id&gt;
    #   - biotype=&lt;biotype&gt;
    #   - Name=&lt;gene_name&gt;      [optional]
    #
    #   transcript lines:
    #   - ID=transcript:&lt;transcript_id&gt;
    #   - Parent=gene:&lt;gene_id&gt;
    #   - biotype=&lt;biotype&gt;
    #
    #   other lines (CDS, exon, five_prime_UTR, three_prime_UTR):
    #   - Parent=transcript:&lt;transcript_id&gt;
    #
    # Supported biotypes:
    #   - see the function gff_parse_biotype() in bcftools/csq.c
    1   ignored_field  gene            21  2148  .   -   .   ID=gene:GeneId;biotype=protein_coding;Name=GeneName
    1   ignored_field  transcript      21  2148  .   -   .   ID=transcript:TranscriptId;Parent=gene:GeneId;biotype=protein_coding
    1   ignored_field  three_prime_UTR 21  2054  .   -   .   Parent=transcript:TranscriptId
    1   ignored_field  exon            21  2148  .   -   .   Parent=transcript:TranscriptId
    1   ignored_field  CDS             21  2148  .   -   1   Parent=transcript:TranscriptId
    1   ignored_field  five_prime_UTR  210 2148  .   -   .   Parent=transcript:TranscriptId</pre> <p><b>-i, --include</b> <i>EXPRESSION</i></p>
<p>include only sites for which <i>EXPRESSION</i> is true. For valid expressions see <b>EXPRESSIONS</b>.</p>
<p><b>-l, --local-csq</b></p>
<p>switch off haplotype-aware calling, run localized predictions considering only one VCF record at a time</p>
<p><b>-n, --ncsq</b> <i>INT</i></p>
<p>maximum number of per-haplotype consequences to consider for each site. The INFO/BCSQ column includes all consequences, but only the first <i>INT</i> will be referenced by the FORMAT/BCSQ fields. The default value is 15 which corresponds to one 32-bit integer per diploid sample, after accounting for values reserved by the BCF specification. Note that increasing the value leads to increased size of the output BCF.</p>
<p><b>--no-version</b></p>
<p>see <b>Common Options</b></p>
<p><b>-o, --output</b> <i>FILE</i></p>
<p>see <b>Common Options</b></p>
<p><b>-O, --output-type</b> <i>t</i>|<i>b</i>|<i>u</i>|<i>z</i>|<i>v</i>[0-9]</p>
<p>see <b>Common Options</b>. In addition, a custom tab-delimited plain text output can be printed (<i>t</i>).</p>
<p><b>-p, --phase</b> <i>a</i>|<i>m</i>|<i>r</i>|<i>R</i>|<i>s</i></p>
<p>how to handle unphased heterozygous genotypes:</p><p><i>a</i></p>
<p>take GTs as is, create haplotypes regardless of phase (0/1 → 0|1)</p>
<p><i>m</i></p>
<p>merge all GTs into a single haplotype (0/1 → 1, 1/2 → 1)</p>
<p><i>r</i></p>
<p>require phased GTs, throw an error on unphased heterozygous GTs</p>
<p><i>R</i></p>
<p>create non-reference haplotypes if possible (0/1 → 1|1, 1/2 → 1|2)</p>
<p><i>s</i></p>
<p>skip unphased heterozygous GTs</p> <p><b>-q, --quiet</b></p>
<p>suppress warning messages</p>
<p><b>-r, --regions</b> <i>chr</i>|<i>chr:pos</i>|<i>chr:from-to</i>|<i>chr:from-</i>[,...]</p>
<p>see <b>Common Options</b></p>
<p><b>-R, --regions-file</b> <i>FILE</i></p>
<p>see <b>Common Options</b></p>
<p><b>--regions-overlap</b> <i>0</i>|<i>1</i>|<i>2</i></p>
<p>see <b>Common Options</b></p>
<p><b>-s, --samples</b> <i>LIST</i></p>
<p>samples to include or &quot;-&quot; to apply all variants and ignore samples</p>
<p><b>-S, --samples-file</b> <i>FILE</i></p>
<p>see <b>Common Options</b></p>
<p><b>-t, --targets</b> <i>LIST</i></p>
<p>see <b>Common Options</b></p>
<p><b>-T, --targets-file</b> <i>FILE</i></p>
<p>see <b>Common Options</b></p>
<p><b>--targets-overlap</b> <i>0</i>|<i>1</i>|<i>2</i></p>
<p>see <b>Common Options</b></p>
<p><b>--unify-chr-names</b> <i>0</i>|<i>LIST</i></p>
<p>unify chromosome naming by stripping a prefix in VCF, GFF, fasta, respectively. For example, if the LIST is &quot;chr,Chromosome,-&quot;, the program will trim the &quot;chr&quot; prefix in the VCF, &quot;Chromosome&quot; in the GFF, and the fasta will be left unchanged. The chromosome names in the output VCF will match that of the input VCF. The default is not to modify the sequence names.</p>
<p><b>-v, --verbosity</b> <i>INT</i></p>
<p>see <b>Common Options</b></p>
<p><b>-W</b>[<i>FMT</i>]<b>, -W</b>[=<i>FMT</i>]<b>, --write-index</b>[=<i>FMT</i>]</p>
<p>Automatically index the output file. <i>FMT</i> is optional and can be one of &quot;tbi&quot; or &quot;csi&quot; depending on output file format.</p>
<p><b>Examples:</b></p>
 <pre>    # Basic usage
    bcftools csq -f hs37d5.fa -g Homo_sapiens.GRCh37.82.gff3.gz in.vcf -Ob -o out.bcf
    # Extract the translated haplotype consequences. The following TBCSQ variations
    # are recognised:
    #   %TBCSQ    .. print consequences in all haplotypes in separate columns
    #   %TBCSQ{0} .. print the first haplotype only
    #   %TBCSQ{1} .. print the second haplotype only
    #   %TBCSQ{*} .. print a list of unique consequences present in either haplotype
    bcftools query -f'[%CHROM\t%POS\t%SAMPLE\t%TBCSQ\n]' out.bcf</pre> <p><b>Examples of BCSQ annotation:</b></p>
 <pre>    # Two separate VCF records at positions 2:122106101 and 2:122106102
    # change the same codon. This UV-induced C&gt;T dinucleotide mutation
    # has been annotated fully at the position 2:122106101 with
    #   - consequence type
    #   - gene name
    #   - ensembl transcript ID
    #   - coding strand (+ fwd, - rev)
    #   - amino acid position (in the coding strand orientation)
    #   - list of corresponding VCF variants
    # The annotation at the second position gives the position of the full
    # annotation
    BCSQ=missense|CLASP1|ENST00000545861|-|1174P&gt;1174L|122106101G&gt;A+122106102G&gt;A
    BCSQ=@122106101
    # A frame-restoring combination of two frameshift insertions C&gt;CG and T&gt;TGG
    BCSQ=@46115084
    BCSQ=inframe_insertion|COPZ2|ENST00000006101|-|18AGRGP&gt;18AQAGGP|46115072C&gt;CG+46115084T&gt;TGG
    # Stop gained variant
    BCSQ=stop_gained|C2orf83|ENST00000264387|-|141W&gt;141*|228476140C&gt;T
    # The consequence type of a variant downstream from a stop are prefixed with *
    BCSQ=*missense|PER3|ENST00000361923|+|1028M&gt;1028T|7890117T&gt;C</pre> <p><b>Supported consequence types</b></p>
 <pre>3_prime_utr
5_prime_utr
coding_sequence
feature_elongation
frameshift
inframe_altering
inframe_deletion
inframe_insertion
intergenic
intron
missense
non_coding
splice_acceptor
splice_donor
splice_region
start_lost
start_retained
stop_gained
stop_lost
stop_retained
synonymous</pre> <p>See also <i></i> &lt;https://ensembl.org/info/genome/variation/prediction/predicted_data.html&gt;</p> <h3>bcftools filter <i>[OPTIONS]</i> <i>FILE</i></h3>
<p>Apply fixed-threshold filters.</p>
<p><b>-e, --exclude</b> <i>EXPRESSION</i></p>
<p>exclude sites for which <i>EXPRESSION</i> is true. For valid expressions see <b>EXPRESSIONS</b>.</p>
<p><b>-g, --SnpGap</b> <i>INT</i>[:'indel',<i>mnp</i>,<i>bnd</i>,<i>other</i>,<i>overlap</i>]</p>
<p>filter SNPs within <i>INT</i> base pairs of an indel or other other variant type. The following example demonstrates the logic of <b>--SnpGap</b> <i>3</i> applied on a deletion and an insertion:</p>
 <pre>The SNPs at positions 1 and 7 are filtered, positions 0 and 8 are not:
         0123456789
    ref  .G.GT..G..
    del  .A.G-..A..
Here the positions 1 and 6 are filtered, 0 and 7 are not:
         0123-456789
    ref  .G.G-..G..
    ins  .A.GT..A..</pre> <p><b>-G, --IndelGap</b> <i>INT</i></p>
<p>filter clusters of indels separated by <i>INT</i> or fewer base pairs allowing only one to pass. The following example demonstrates the logic of <b>--IndelGap</b> <i>2</i> applied on a deletion and an insertion:</p>
 <pre>The second indel is filtered:
         012345678901
    ref  .GT.GT..GT..
    del  .G-.G-..G-..
And similarly here, the second is filtered:
         01 23 456 78
    ref  .A-.A-..A-..
    ins  .AT.AT..AT..</pre> <p><b>-i, --include</b> <i>EXPRESSION</i></p>
<p>include only sites for which <i>EXPRESSION</i> is true. For valid expressions see <b>EXPRESSIONS</b>.</p>
<p><b>--mask</b> [^]<i>REGION</i></p>
<p>Soft filter regions, prepepend &quot;^&quot; to negate. Requires <b>-s, --soft-filter</b>.</p>
<p><b>-M, --mask-file</b> [^]<i>FILE</i></p>
<p>Soft filter regions listed in a file, &quot;^&quot; to negate. Requires <b>-s, --soft-filter</b>.</p>
<p><b>--mask-overlap</b> <i>0</i>|<i>1</i>|<i>2</i></p>
<p>Same as <b>--regions-overlap</b> but for <b>--mask/--mask-file</b>. See <b>Common Options</b>. [1]</p>
<p><b>-m, --mode</b> [<i>+x</i>]</p>
<p>define behaviour at sites with existing FILTER annotations. The default mode replaces existing filters of failed sites with a new FILTER string while leaving sites which pass untouched when non-empty and setting to &quot;PASS&quot; when the FILTER string is absent. The &quot;+&quot; mode appends new FILTER strings of failed sites instead of replacing them. The &quot;x&quot; mode resets filters of sites which pass to &quot;PASS&quot;. Modes &quot;+&quot; and &quot;x&quot; can both be set.</p>
<p><b>--no-version</b></p>
<p>see <b>Common Options</b></p>
<p><b>-o, --output</b> <i>FILE</i></p>
<p>see <b>Common Options</b></p>
<p><b>-O, --output-type</b> <i>b</i>|<i>u</i>|<i>z</i>|<i>v</i>[0-9]</p>
<p>see <b>Common Options</b></p>
<p><b>-r, --regions</b> <i>chr</i>|<i>chr:pos</i>|<i>chr:from-to</i>|<i>chr:from-</i>[,...]</p>
<p>see <b>Common Options</b></p>
<p><b>-R, --regions-file</b> <i>file</i></p>
<p>see <b>Common Options</b></p>
<p><b>--regions-overlap</b> <i>0</i>|<i>1</i>|<i>2</i></p>
<p>see <b>Common Options</b></p>
<p><b>-s, --soft-filter</b> <i>STRING</i>|<i>+</i></p>
<p>annotate FILTER column with <i>STRING</i> or, with <i>+</i>, a unique filter name generated by the program (&quot;Filter%d&quot;). Applies to records that do not meet filter expression.</p>
<p><b>-S, --set-GTs</b> <i>.</i>|<i>0</i></p>
<p>set genotypes of failed samples to missing value (<i>.</i>) or reference allele (<i>0</i>)</p>
<p><b>-t, --targets</b> <i>chr</i>|<i>chr:pos</i>|<i>chr:from-to</i>|<i>chr:from-</i>[,...]</p>
<p>see <b>Common Options</b></p>
<p><b>-T, --targets-file</b> <i>file</i></p>
<p>see <b>Common Options</b></p>
<p><b>--targets-overlap</b> <i>0</i>|<i>1</i>|<i>2</i></p>
<p>see <b>Common Options</b></p>
<p><b>--threads</b> <i>INT</i></p>
<p>see <b>Common Options</b></p>
<p><b>-v, --verbosity</b> <i>INT</i></p>
<p>see <b>Common Options</b></p>
<p><b>-W</b>[<i>FMT</i>]<b>, -W</b>[=<i>FMT</i>]<b>, --write-index</b>[=<i>FMT</i>]</p>
<p>Automatically index the output file. <i>FMT</i> is optional and can be one of &quot;tbi&quot; or &quot;csi&quot; depending on output file format.</p> <h3>bcftools gtcheck [<i>OPTIONS</i>] [<b>-g</b> <i>genotypes.vcf.gz</i>] <i>query.vcf.gz</i></h3>
<p>Checks sample identity. The program can operate in two modes. If the <b>-g</b> option is given, the identity of samples from <i>query.vcf.gz</i> is checked against the samples in the <b>-g</b> file. Without the <b>-g</b> option, multi-sample cross-check of samples in <i>query.vcf.gz</i> is performed.</p>
<p>Note that the interpretation of the discordance score depends on the options provided (specifically <b>-e</b> and <b>-u</b>) and on the available annotations (FORMAT/PL vs FORMAT/GT). The discordance score can be interpreted as the number of mismatching genotypes only if GT-vs-GT matching is performed.</p>
<p><b>--distinctive-sites</b> <i>NUM[,MEM[,DIR]]</i></p>
<p>Find sites that can distinguish between at least NUM sample pairs. If the number is smaller or equal to 1, it is interpreted as the fraction of pairs. The optional MEM string sets the maximum memory used for in-memory sorting and DIR is the temporary directory for external sorting. This option requires also <b>--pairs</b> to be given.</p>
<p><b>--dry-run</b></p>
<p>Stop after first record to estimate required time.</p>
<p><b>-e, --exclude</b> [<i>qry</i>|<i>gt</i>]:'EXPRESSION'</p>
<p>Exclude sites from query file (<i>qry:</i>) or genotype file (<i>gt:</i>) for which <i>EXPRESSION</i> is true. For valid expressions see <b>EXPRESSIONS</b>.</p>
<p><b>-E, --error-probability</b> <i>INT</i></p>
<p>Interpret genotypes and genotype likelihoods probabilistically. The value of <i>INT</i> represents genotype quality when GT tag is used (e.g. Q=30 represents one error in 1,000 genotypes and Q=40 one error in 10,000 genotypes) and is ignored when PL tag is used (in that case an arbitrary non-zero integer can be provided).  
<br/>
 
<br/>
If <b>-E</b> is set to 0, the discordance score can be interpreted as the number of mismatching genotypes, but only in the GT-vs-GT matching mode. See the <b>-u, --use</b> option below for additional notes and caveats.  
<br/>
 
<br/>
If performance is an issue, set <b>-E 0</b> for faster run times but less accurate results.  
<br/>
 
<br/>
Note that in previous versions of bcftools (⇐1.18), this option used to be a smaller case <b>-e</b>. It changed to make room for the filtering option <b>-e, --exclude</b> to stay consistent across other commands.</p>
<p><b>-g, --genotypes</b> <i>FILE</i></p>
<p>VCF/BCF file with reference genotypes to compare against</p>
<p><b>-H, --homs-only</b></p>
<p>Homozygous genotypes only, useful with low coverage data (requires <b>-g, --genotypes</b>)</p>
<p><b>-i, --include</b> [<i>qry</i>|<i>gt</i>]:'EXPRESSION'</p>
<p>Include sites from query file (<i>qry:</i>) or genotype file (<i>gt:</i>) for which <i>EXPRESSION</i> is true. For valid expressions see <b>EXPRESSIONS</b>.</p>
<p><b>--n-matches</b> <i>INT</i></p>
<p>Print only top INT matches for each sample, 0 for unlimited. Use negative value to sort by HWE probability rather than the number of discordant sites. Note that average score is used to determine the top matches, not absolute values.</p>
<p><b>--no-HWE-prob</b></p>
<p>Disable calculation of HWE probability to reduce memory requirements with comparisons between very large number of sample pairs.</p>
<p><b>-o, --output</b> <i>FILE</i></p>
<p>Write to <i>FILE</i> rather than to standard output, where it is written by default.</p>
<p><b>-O, --output-type</b> <i>t</i>|<i>z</i></p>
<p>Write a plain (<i>t</i>) or compressed (<i>z</i>) text tab-delimited output.</p>
<p><b>-p, --pairs</b> <i>LIST</i></p>
<p>A comma-separated list of sample pairs to compare. When the <b>-g</b> option is given, the first sample must be from the query file, the second from the <b>-g</b> file, third from the query file etc (qry,gt[,qry,gt..]). Without the <b>-g</b> option, the pairs are created the same way but both samples are from the query file (qry,qry[,qry,qry..])</p>
<p><b>-P, --pairs-file</b> <i>FILE</i></p>
<p>A file with tab-delimited sample pairs to compare. The first sample in the pair must come from the query file, the second from the genotypes file when <b>-g</b> is given</p>
<p><b>-r, --regions</b> <i>chr</i>|<i>chr:pos</i>|<i>chr:from-to</i>|<i>chr:from-</i>[,...]</p>
<p>Restrict to comma-separated list of regions, see <b>Common Options</b></p>
<p>*-R, --regions-file' <i>FILE</i></p>
<p>Restrict to regions listed in a file, see <b>Common Options</b></p>
<p><b>--regions-overlap</b> <i>0</i>|<i>1</i>|<i>2</i></p>
<p>see <b>Common Options</b></p>
<p><b>-s, --samples</b> [<i>qry</i>|<i>gt</i>]:'LIST': List of query samples or <b>-g</b> samples. If neither <b>-s</b> nor <b>-S</b> are given, all possible sample pair combinations are compared</p>
<p><b>-S, --samples-file</b> [<i>qry</i>|<i>gt</i>]:'FILE' File with the query or <b>-g</b> samples to compare. If neither <b>-s</b> nor <b>-S</b> are given, all possible sample pair combinations are compared</p>
<p><b>-t, --targets</b> <i>file</i></p>
<p>see <b>Common Options</b></p>
<p><b>-T, --targets-file</b> <i>file</i></p>
<p>see <b>Common Options</b></p>
<p><b>--targets-overlap</b> <i>0</i>|<i>1</i>|<i>2</i></p>
<p>see <b>Common Options</b></p>
<p><b>-u, --use</b> <i>TAG1</i>[,<i>TAG2</i>]</p>
<p>specifies which tag to use in the query file (<i>TAG1</i>) and the <b>-g</b> (<i>TAG2</i>) file. By default, the PL tag is used in the query file and, when available, the GT tags in the <b>-g</b> file.  
<br/>
 
<br/>
Note that when the requested tag is not available, the program will attempt to use the other tag. The output includes the number of sites that were matched by the four possible modes (for example GT-vs-GT or GT-vs-PL).</p>
<p><b>-v, --verbosity</b> <i>INT</i></p>
<p>see <b>Common Options</b></p>
<p><b>Examples:</b></p>
 <pre>   # Check discordance of all samples from B against all samples in A
   bcftools gtcheck -g A.bcf B.bcf
   # Limit comparisons to the given list of samples
   bcftools gtcheck -s gt:a1,a2,a3 -s qry:b1,b2 -g A.bcf B.bcf
   # Compare only two pairs a1,b1 and a1,b2
   bcftools gtcheck -p a1,b1,a1,b2 -g A.bcf B.bcf</pre> <h3>bcftools head [<i>OPTIONS</i>] [<i>FILE</i>]</h3>
<p>By default, prints all headers from the specified input file to standard output in VCF format. The input file may be in VCF or BCF format; if no <i>FILE</i> is specified, standard input will be read. With appropriate options, only some of the headers and/or additionally some of the variant records will be printed.</p>
<p>The <b>bcftools head</b> command outputs VCF headers almost exactly as they appear in the input file: it may add a ##FILTER=&lt;ID=PASS&gt; header if not already present, but it never adds version or command line information itself.</p> <h3>Options:</h3>
<p><b>-h, --header</b> <i>INT</i></p>
<p>Display only the first <i>INT</i> header lines. By default, all header lines are displayed.</p>
<p><b>-n, --records</b> <i>INT</i></p>
<p>Also display the first <i>INT</i> variant records. By default, no variant records are displayed.</p>
<p><b>-s, --samples</b> <i>INT</i></p>
<p>Display the first <i>INT</i> variant records including the last #CHROM header line with samples. Running with <b>-s 0</b> alone outputs the #CHROM header line only. Note that the list of samples, with each sample per line, can be obtained with bcftools query using the option <b>-l, --list-samples</b>.</p>
<p><b>-v, --verbosity</b> <i>INT</i></p>
<p>see <b>Common Options</b></p> <h3>bcftools index [<i>OPTIONS</i>] <i>in.bcf</i>|<i>in.vcf.gz</i></h3>
<p>Creates index for bgzip compressed VCF/BCF files for random access. CSI (coordinate-sorted index) is created by default. The CSI format supports indexing of chromosomes up to length 2^31. TBI (tabix index) index files, which support chromosome lengths up to 2^29, can be created by using the <i>-t/--tbi</i> option or using the <i>tabix</i> program packaged with htslib. When loading an index file, bcftools will try the CSI first and then the TBI.</p> <h3>Indexing options:</h3>
<p><b>-c, --csi</b></p>
<p>generate CSI-format index for VCF/BCF files [default]</p>
<p><b>-f, --force</b></p>
<p>overwrite index if it already exists</p>
<p><b>-m, --min-shift </b><i>INT</i><b></b><i></i></p>
<p>set minimal interval size for CSI indices to 2^INT; default: 14</p>
<p><b>-o, --output </b><i>FILE</i><b></b><i></i></p>
<p>output file name. If not set, then the index will be created using the input file name plus a <i>.csi</i> or <i>.tbi</i> extension</p>
<p><b>-t, --tbi</b></p>
<p>generate TBI-format index for VCF files</p>
<p><b>--threads</b> <i>INT</i></p>
<p>see <b>Common Options</b></p>
<p><b>-v, --verbosity</b> <i>INT</i></p>
<p>see <b>Common Options</b></p> <h3>Stats options:</h3>
<p><b>-a, --all</b></p>
<p>Used in conjunction with <b>-s, --stats</b>, print per contig stats for all contigs, even those with zero records and those for which no stats are recorded in the index file (shown as <i>.</i>).</p>
<p><b>-n, --nrecords</b></p>
<p>print the number of records based on the CSI or TBI index files</p>
<p><b>-s, --stats</b></p>
<p>Print per contig stats based on the CSI or TBI index files. Output format is three tab-delimited columns listing the contig name, contig length (<i>.</i> if unknown) and number of records for the contig. Contigs with zero records are not printed by default.</p> <h3>bcftools isec [<i>OPTIONS</i>] <i>A.vcf.gz</i> <i>B.vcf.gz</i> [...]</h3>
<p>Creates intersections, unions and complements of VCF files. Depending on the options, the program can output records from one (or more) files which have (or do not have) corresponding records with the same position in the other files.</p>
<p><b>-c, --collapse</b> <i>snps</i>|<i>indels</i>|<i>both</i>|<i>all</i>|<i>some</i>|<i>none</i>|<i>id</i></p>
<p>see <b>Common Options</b></p>
<p><b>-C, --complement</b></p>
<p>output positions present only in the first file but missing in the others</p>
<p><b>-e, --exclude</b> <i>-</i>|<i>EXPRESSION</i></p>
<p>exclude sites for which <i>EXPRESSION</i> is true. If <b>-e</b> (or <b>-i</b>) appears only once, the same filtering expression will be applied to all input files. Otherwise, <b>-e</b> or <b>-i</b> must be given for each input file. To indicate that no filtering should be performed on a file, use &quot;-&quot; in place of <i>EXPRESSION</i>, as shown in the example below. For valid expressions see <b>EXPRESSIONS</b>.</p>
<p><b>-f, --apply-filters</b> <i>LIST</i></p>
<p>see <b>Common Options</b></p>
<p><b>-i, --include</b> <i>EXPRESSION</i></p>
<p>include only sites for which <i>EXPRESSION</i> is true. See discussion of <b>-e, --exclude</b> above.</p>
<p><b>-f, --file-list</b> <i>FILE</i></p>
<p>Read file names from <i>FILE</i>, one file name per line.</p>
<p><b>-n, --nfiles</b> [+-=]<i>INT</i>|~<i>BITMAP</i></p>
<p>output positions present in this many (=), this many or more (+), this many or fewer (-), or the exact same (~) files</p>
<p><b>-o, --output</b> <i>FILE</i></p>
<p>see <b>Common Options</b>. When several files are being output, their names are controlled via <b>-p</b> instead.</p>
<p><b>-O, --output-type</b> <i>b</i>|<i>u</i>|<i>z</i>|<i>v</i>[0-9]</p>
<p>see <b>Common Options</b></p>
<p><b>-p, --prefix</b> <i>DIR</i></p>
<p>if given, subset each of the input files accordingly. See also <b>-w</b>.</p>
<p><b>-r, --regions</b> <i>chr</i>|<i>chr:pos</i>|<i>chr:from-to</i>|<i>chr:from-</i>[,...]</p>
<p>see <b>Common Options</b></p>
<p><b>-R, --regions-file</b> <i>file</i></p>
<p>see <b>Common Options</b></p>
<p><b>--regions-overlap</b> <i>0</i>|<i>1</i>|<i>2</i></p>
<p>see <b>Common Options</b></p>
<p><b>-t, --targets</b> <i>chr</i>|<i>chr:pos</i>|<i>chr:from-to</i>|<i>chr:from-</i>[,...]</p>
<p>see <b>Common Options</b></p>
<p><b>-T, --targets-file</b> <i>file</i></p>
<p>see <b>Common Options</b></p>
<p><b>--targets-overlap</b> <i>0</i>|<i>1</i>|<i>2</i></p>
<p>see <b>Common Options</b></p>
<p><b>-v, --verbosity</b> <i>INT</i></p>
<p>see <b>Common Options</b></p>
<p><b>-w, --write</b> <i>LIST</i></p>
<p>comma-separated list of input files to output given as 1-based indices. With <b>-p</b> and no <b>-w</b>, all files are written.</p>
<p><b>-W</b>[<i>FMT</i>]<b>, -W</b>[=<i>FMT</i>]<b>, --write-index</b>[=<i>FMT</i>]</p>
<p>Automatically index the output file. <i>FMT</i> is optional and defaults to tbi for vcf.gz and csi for bcf. This is done automatically with the <b>-p</b> option if the output format is compressed.</p> <h3>Examples:</h3>
<p>Create intersection and complements of two sets saving the output in dir/*</p>
 <pre>    bcftools isec -p dir A.vcf.gz B.vcf.gz</pre> <p>Filter sites in A (require INFO/MAF&gt;=0.01) and B (require INFO/dbSNP) but not in C, and create an intersection, including only sites which appear in at least two of the files after filters have been applied</p>
 <pre>    bcftools isec -e'MAF&lt;0.01' -i'dbSNP=1' -e- A.vcf.gz B.vcf.gz C.vcf.gz -n +2 -p dir</pre> <p>Extract and write records from A shared by both A and B using exact allele match</p>
 <pre>    bcftools isec -p dir -n=2 -w1 A.vcf.gz B.vcf.gz</pre> <p>Extract records private to A or B comparing by position only</p>
 <pre>    bcftools isec -p dir -n-1 -c all A.vcf.gz B.vcf.gz</pre> <p>Print a list of records which are present in A and B but not in C and D</p>
 <pre>    bcftools isec -n~1100 -c all A.vcf.gz B.vcf.gz C.vcf.gz D.vcf.gz</pre> <h3>bcftools merge [<i>OPTIONS</i>] <i>A.vcf.gz</i> <i>B.vcf.gz</i> [...]</h3>
<p>Merge multiple VCF/BCF files from non-overlapping sample sets to create one multi-sample file. For example, when merging file <i>A.vcf.gz</i> containing samples <i>S1</i>, <i>S2</i> and <i>S3</i> and file <i>B.vcf.gz</i> containing samples <i>S3</i> and <i>S4</i>, the output file will contain five samples named <i>S1</i>, <i>S2</i>, <i>S3</i>, <i>2:S3</i> and <i>S4</i>.</p>
<p>Note that it is responsibility of the user to ensure that the sample names are unique across all files. If they are not, the program will exit with an error unless the option <b>--force-samples</b> is given. The sample names can be also given explicitly using the <b>--print-header</b> and <b>--use-header</b> options.</p>
<p>Note that only records from different files can be merged, never from the same file. For &quot;vertical&quot; merge take a look at <b>bcftools concat</b> or <b>bcftools norm -m</b> instead.</p>
<p><b>--force-no-index</b></p>
<p>synonymous to <b>--no-index</b></p>
<p><b>--force-samples</b></p>
<p>if the merged files contain duplicate samples names, proceed anyway. Duplicate sample names will be resolved by prepending the index of the file as it appeared on the command line to the conflicting sample name (see <i>2:S3</i> in the above example).</p>
<p><b>--force-single</b></p>
<p>run even if only one file is given on input</p>
<p><b>--print-header</b></p>
<p>print only merged header and exit</p>
<p><b>--use-header</b> <i>FILE</i></p>
<p>use the VCF header in the provided text <i>FILE</i></p>
<p><b>-0 --missing-to-ref</b></p>
<p>assume genotypes at missing sites are 0/0</p>
<p><b>-f, --apply-filters</b> <i>LIST</i></p>
<p>see <b>Common Options</b></p>
<p><b>-F, --filter-logic</b> <i>x</i>|<i>+</i></p>
<p>Set the output record to PASS if any of the inputs is PASS (<i>x</i>), or apply all filters (<i>+</i>), which is the default.</p>
<p><b>-g, --gvcf</b> <i>-</i>|<i>FILE</i></p>
<p>merge gVCF blocks, INFO/END tag is expected. If the reference fasta file <i>FILE</i> is not given and the dash (<i>-</i>) is given, unknown reference bases generated at gVCF block splits will be substituted with N’s. The <b>--gvcf</b> option uses the following default INFO rules: <b>-i QS:sum,MinDP:min,I16:sum,IDV:max,IMF:max</b> and the following missing rules: <b>-M PL:max,AD:0</b>.</p>
<p><b>-i, --info-rules</b> <i>-</i>|<i>TAG:METHOD</i>[,...]</p>
<p>Rules for merging INFO fields (scalars or vectors) or <i>-</i> to disable the default rules. <i>METHOD</i> is one of <i>sum</i>, <i>avg</i>, <i>min</i>, <i>max</i>, <i>join</i>. Default is <i>DP:sum,DP4:sum</i> if these fields exist in the input files. Fields with no specified rule will take the value from the first input file. The merged QUAL value is currently set to the maximum. This behaviour is not user controllable at the moment.</p>
<p><b>-l, --file-list</b> <i>FILE</i></p>
<p>Read file names from <i>FILE</i>, one file name per line.</p>
<p><b>-L, --local-alleles</b> <i>INT</i></p>
<p>Sites with many alternate alleles can require extremely large storage space which can exceed the 2GB size limit representable by BCF. This is caused by Number=G tags (such as FORMAT/PL) which store a value for each combination of reference and alternate alleles. The <b>-L, --local-alleles</b> option allows replacement of such tags with a localized tag (FORMAT/LPL) which only includes a subset of alternate alleles relevant for that sample. A new FORMAT/LAA tag is added which lists 1-based indices of the alternate alleles relevant (local) for the current sample. The number <i>INT</i> gives the maximum number of alternate alleles that can be included in the PL tag. The default value is 0 which disables the feature and outputs values for all alternate alleles.</p>
<p><b>-m, --merge</b> <i>snps</i>|<i>indels</i>|<i>both</i>|<i>snp-ins-del</i>|<i>all</i>|<i>none</i>|<i>id</i>[,<i>*</i>]</p>
<p>The option controls what types of multiallelic records can be created. If single asterisk <i>*</i> is appended, the unobserved allele <i>&lt;*&gt;</i> or <i>&lt;NON_REF&gt;</i> will be removed at variant sites; if two asterisks <i>**</i> are appended, the unobserved allele will be removed all sites.</p>
 <pre>-m none        ..  no new multiallelics, output multiple records instead
-m snps        ..  allow multiallelic SNP records
-m indels      ..  allow multiallelic indel records
-m both        ..  both SNP and indel records can be multiallelic
-m both,*      ..  same as above but remove &lt;*&gt; (or &lt;NON_REF&gt;) from variant sites
-m both,**     ..  same as above but remove &lt;*&gt; (or &lt;NON_REF&gt;) at all sites
-m all         ..  SNP records can be merged with indel records
-m snp-ins-del ..  allow multiallelic SNVs, insertions, deletions, but don't mix them
-m id          ..  merge by ID</pre> <p><b>-M, --missing-rules</b> <i>-</i>|<i>TAG:METHOD</i>[,...]</p>
<p>Rules for merging vector tags at multiallelic sites. When input files have different alternate alleles, vector fields pertaining to unobserved alleles are set to missing (<i>.</i>) by default. The <i>METHOD</i> is one of <i>.</i> (the default, use missing values), <i>NUMBER</i> (use a constant value, e.g. 0), <i>max</i> (the maximum value observed for other alleles in the sample). When <b>--gvcf</b> option is set, the rule <b>-M PL:max,AD:0</b> is implied. This can be overridden with providing <b>-M -</b> or <b>-M PL:.,AD:.</b>. Note that if the unobserved allele is explicitly present as <i>&lt;*&gt;</i> or <i>&lt;NON_REF&gt;</i>, then its corresponding value will be used regardless of <b>-M</b> settings.</p>
<p><b>--no-index</b></p>
<p>the option allows files to be merged without indexing them first. In order for this option to work, the user must ensure that the input files have chromosomes in the same order and consistent with the order of sequences in the VCF header.</p>
<p><b>--no-version</b></p>
<p>see <b>Common Options</b></p>
<p><b>-o, --output</b> <i>FILE</i></p>
<p>see <b>Common Options</b></p>
<p><b>-O, --output-type</b> <i>b</i>|<i>u</i>|<i>z</i>|<i>v</i>[0-9]</p>
<p>see <b>Common Options</b></p>
<p><b>-r, --regions</b> <i>chr</i>|<i>chr:pos</i>|<i>chr:from-to</i>|<i>chr:from-</i>[,...]</p>
<p>see <b>Common Options</b></p>
<p><b>-R, --regions-file</b> <i>file</i></p>
<p>see <b>Common Options</b></p>
<p><b>--regions-overlap</b> <i>0</i>|<i>1</i>|<i>2</i></p>
<p>see <b>Common Options</b></p>
<p><b>--threads</b> <i>INT</i></p>
<p>see <b>Common Options</b></p>
<p><b>-v, --verbosity</b> <i>INT</i></p>
<p>see <b>Common Options</b></p>
<p><b>-W</b>[<i>FMT</i>]<b>, -W</b>[=<i>FMT</i>]<b>, --write-index</b>[=<i>FMT</i>]</p>
<p>Automatically index the output file. <i>FMT</i> is optional and can be one of &quot;tbi&quot; or &quot;csi&quot; depending on output file format.</p> <h3>bcftools mpileup [<i>OPTIONS</i>] <b>-f</b> <i>ref.fa</i> <i>in.bam</i> [<i>in2.bam</i> [...]]</h3>
<p>Generate VCF or BCF containing genotype likelihoods for one or multiple alignment (BAM or CRAM) files. This is based on the original <b>samtools mpileup</b> command (with the <b>-v</b> or <b>-g</b> options) producing genotype likelihoods in VCF or BCF format, but not the textual pileup output. The <b>mpileup</b> command was transferred to bcftools in order to avoid errors resulting from use of incompatible versions of samtools and bcftools when using in the mpileup+bcftools call pipeline.</p>
<p>Individuals are identified from the SM tags in the @RG header lines. Multiple individuals can be pooled in one alignment file, also one individual can be separated into multiple files. If sample identifiers are absent, each input file is regarded as one sample.</p>
<p>Note that there are two orthogonal ways to specify locations in the input file; via <b>-r</b> <i>region</i> and <b>-t</b> <i>positions</i>. The former uses (and requires) an index to do random access while the latter streams through the file contents filtering out the specified regions, requiring no index. The two may be used in conjunction. For example a BED file containing locations of genes in chromosome 20 could be specified using <b>-r 20 -t chr20.bed</b>, meaning that the index is used to find chromosome 20 and then it is filtered for the regions listed in the BED file. Also note that the <b>-r</b> option can be much slower than <b>-t</b> with many regions and can require more memory when multiple regions and many alignment files are processed.</p> <h3>Input options</h3>
<p><b>-6, --illumina1.3+</b></p>
<p>Assume the quality is in the Illumina 1.3+ encoding.</p>
<p><b>-A, --count-orphans</b></p>
<p>Include anomalous read pairs in variant calling, i.e. reads with flag PAIRED but not PROPER_PAIR set. By default such reads are discarded.</p>
<p><b>-b, --bam-list</b> <i>FILE</i></p>
<p>List of input alignment files, one file per line [null]</p>
<p><b>-B, --no-BAQ</b></p>
<p>Disable probabilistic realignment for the computation of base alignment quality (BAQ). BAQ is the Phred-scaled probability of a read base being misaligned. Applying this option greatly helps to reduce false SNPs caused by misalignments.</p>
<p><b>-C, --adjust-MQ</b> <i>INT</i></p>
<p>Coefficient for downgrading mapping quality for reads containing excessive mismatches. Mismatches are counted as a proportion of the number of aligned bases (&quot;M&quot;, &quot;X&quot; or &quot;=&quot; CIGAR operations), along with their quality, to derive an upper-bound of the mapping quality. Original mapping qualities lower than this are left intact, while higher ones are capped at the new adjusted score.</p><p>The exact formula is complex and likely tuned to specific instruments and specific alignment tools, so this option is disabled by default (indicated as having a zero value). Variables in the formulae and their meaning are defined below.</p>
 <pre>Variable    Meaning / formula
M           The number of matching CIGAR bases (operation &quot;M&quot;, &quot;X&quot; or &quot;=&quot;).
X           The number of substitutions with quality &gt;= 13.
SubQ        The summed quality of substitution bases included in X, capped
            at a maximum of quality 33 per mismatching base.
ClipQ       The summed quality of soft-clipped or hard-clipped bases. This
            has no minimum or maximum quality threshold per base.  For
            hard-clipped bases the per-base quality is taken as 13.
T           SubQ - 10 * log10(M^X / X!) + ClipQ/5
Cap         MAX(0, INT * sqrt((INT - T) / INT))</pre> <p>Some notes on the impact of this.</p>

<p>•As the number of mismatches increases, the mapping quality cap reduces, eventually resulting in discarded alignments.</p>

<p>•High quality mismatches reduces the cap faster than low quality mismatches.</p>

<p>•The starting INT value also acts as a hard cap on mapping quality, even when zero mismatches are observed.</p>

<p>•Indels have no impact on the mapping quality.</p><p>The intent of this option is to work around aligners that compute a mapping quality using a local alignment without having any regard to the degree of clipping required or consideration of potential contamination or large scale insertions with respect to the reference. A record may align uniquely and have no close second match, but having a high number of mismatches may still imply that the reference is not the correct site.</p>
<p>However we do not recommend use of this parameter unless you fully understand the impact of it and have determined that it is appropriate for your sequencing technology.</p> <p><b>-D, --full-BAQ</b></p>
<p>Run the BAQ algorithm on all reads, not just those in problematic regions. This matches the behaviour for Bcftools 1.12 and earlier.</p><p>By default mpileup uses heuristics to decide when to apply the BAQ algorithm. Most sequences will not be BAQ adjusted, giving a CPU time closer to --no-BAQ, but it will still be applied in regions with suspected problematic alignments. This has been tested to work well on single sample data with even allele frequency, but the reliability is unknown for multi-sample calling and for low allele frequency variants so full BAQ is still recommended in those scenarios.</p> <p><b>-d, --max-depth</b> <i>INT</i></p>
<p>At a position, read maximally <i>INT</i> reads per input file. Note that the original <b>samtools mpileup</b> command had a minimum value of <i>8000/n</i> where <i>n</i> was the number of input files given to mpileup. This means that in <b>samtools mpileup</b> the default was highly likely to be increased and the <b>-d</b> parameter would have an effect only once above the cross-sample minimum of 8000. This behavior was problematic when working with a combination of single- and multi-sample bams, therefore in <b>bcftools mpileup</b> the user is given the full control (and responsibility), and an informative message is printed instead [250]</p>
<p><b>-E, --redo-BAQ</b></p>
<p>Recalculate BAQ on the fly, ignore existing BQ tags</p>
<p><b>-f, --fasta-ref</b> <i>FILE</i></p>
<p>The <b>faidx</b>-indexed reference file in the FASTA format. The file can be optionally compressed by <b>bgzip</b>. Reference is required by default unless the <b>--no-reference</b> option is set [null]</p>
<p><b>--no-reference</b></p>
<p>Do not require the <b>--fasta-ref</b> option.</p>
<p><b>-G, --read-groups</b> <i>FILE</i></p>
<p>list of read groups to include or exclude if prefixed with &quot;^&quot;. One read group per line. This file can also be used to assign new sample names to read groups by giving the new sample name as a second white-space-separated field, like this: &quot;read_group_id new_sample_name&quot;. If the read group name is not unique, also the bam file name can be included: &quot;read_group_id file_name sample_name&quot;. If all reads from the alignment file should be treated as a single sample, the asterisk symbol can be used: &quot;* file_name sample_name&quot;. Alignments without a read group ID can be matched with &quot;?&quot;. <b>NOTE:</b> The meaning of <b>bcftools mpileup -G</b> is the opposite of <b>samtools mpileup -G</b>.</p>
 <pre>    RG_ID_1
    RG_ID_2  SAMPLE_A
    RG_ID_3  SAMPLE_A
    RG_ID_4  SAMPLE_B
    RG_ID_5  FILE_1.bam  SAMPLE_A
    RG_ID_6  FILE_2.bam  SAMPLE_A
    *        FILE_3.bam  SAMPLE_C
    ?        FILE_3.bam  SAMPLE_D</pre> <p><b>--indels-2.0</b></p>
<p>A new EXPERIMENTAL indel calling model which aims to address some known deficiencies of the current indel calling algorithm. Specifically, it uses diploid reference consensus sequence. Note that in the current version it has the potential to increase sensitivity but at the cost of decreased specificity. Only works with short-read sequencing technologies.</p>
<p><b>--indels-cns</b></p>
<p>Another EXPERIMENTAL indel calling method, predating indels-2.0 in PR form, but merged more recently. It also uses a diploid reference consensus, but with added parameters and heuristics to optimise for a variety of sequencing platforms. This is usually faster and more accurate than the default caller and --indels-2.0, but has not been tested on non-diploid samples and samples without approximately even allele frequency.</p>
<p><b>--no-indels-cns</b></p>
<p>May be used to turn off --indels-cns mode when using one of the newer profiles that has this enabled by default.</p>
<p><b>-q, -min-MQ</b> <i>INT</i></p>
<p>Minimum mapping quality for an alignment to be used [0]</p>
<p><b>-Q, --min-BQ</b> <i>INT</i></p>
<p>Minimum base quality for a base to be considered [13]</p>
<p><b>--max-BQ</b> <i>INT</i></p>
<p>Caps the base quality to a maximum value [60]. This can be particularly useful on technologies that produce overly optimistic high qualities, leading to too many false positives or incorrect genotype assignments.</p>
<p><b>-r, --regions</b> <i>CHR</i>|<i>CHR:POS</i>|<i>CHR:FROM-TO</i>|<i>CHR:FROM-</i>[,...]</p>
<p>Only generate mpileup output in given regions. Requires the alignment files to be indexed. If used in conjunction with -l then considers the intersection; see <b>Common Options</b></p>
<p><b>-R, --regions-file</b> <i>FILE</i></p>
<p>As for <b>-r, --regions</b>, but regions read from FILE; see <b>Common Options</b></p>
<p><b>--regions-overlap</b> <i>0</i>|<i>1</i>|<i>2</i></p>
<p>see <b>Common Options</b></p>
<p><b>--ignore-RG</b></p>
<p>Ignore RG tags. Treat all reads in one alignment file as one sample.</p>
<p><b>--ls, --skip-all-set</b></p>
<p>Skip reads with all of the FLAG bits set [null]</p>
<p><b>--ns, --skip-any-set</b></p>
<p>Skip reads with any of the FLAG bits set. This option replaces and is synonymous to the deprecated <b>--ff, --excl-flags</b> [UNMAP,SECONDARY,QCFAIL,DUP]</p>
<p><b>--lu, --skip-all-unset</b></p>
<p>Skip reads with all of the FLAG bits unset. This option replaces and is synonymous to the deprecated <b>--rf, --incl-flags</b> [null]</p>
<p><b>--nu, --skip-any-unset</b></p>
<p>Skip reads with any of the FLAG bits unset [null]</p>
<p><b>-s, --samples</b> <i>LIST</i></p>
<p>list of sample names. See <b>Common Options</b></p>
<p><b>-S, --samples-file</b> <i>FILE</i></p>
<p>file of sample names to include or exclude if prefixed with &quot;^&quot;. One sample per line. This file can also be used to rename samples by giving the new sample name as a second white-space-separated column, like this: &quot;old_name new_name&quot;. If a sample name contains spaces, the spaces can be escaped using the backslash character, for example &quot;Not\ a\ good\ sample\ name&quot;.</p>
<p><b>-t, --targets</b> <i>LIST</i></p>
<p>see <b>Common Options</b></p>
<p><b>-T, --targets-file</b> <i>FILE</i></p>
<p>see <b>Common Options</b></p>
<p><b>--targets-overlap</b> <i>0</i>|<i>1</i>|<i>2</i></p>
<p>see <b>Common Options</b></p>
<p><b>-x, --ignore-overlaps</b></p>
<p>Disable read-pair overlap detection.</p>
<p><b>--seed</b> <i>INT</i></p>
<p>Set the random number seed used when sub-sampling deep regions [0].</p> <h3>Output options</h3>
<p><b>-a, --annotate</b> <i>LIST</i></p>
<p>Comma-separated list of FORMAT and INFO tags to output. (case-insensitive, the &quot;FORMAT/&quot; prefix is optional, and use &quot;?&quot; to list available annotations on the command line) [null]:</p>
 <pre>FORMAT/AD   .. Allelic depth (Number=R,Type=Integer)
FORMAT/ADF  .. Allelic depths on the forward strand (Number=R,Type=Integer)
FORMAT/ADR  .. Allelic depths on the reverse strand (Number=R,Type=Integer)
FORMAT/DP   .. Number of high-quality bases (Number=1,Type=Integer)
FORMAT/SP   .. Phred-scaled strand bias P-value (Number=1,Type=Integer)
FORMAT/SCR  .. Number of soft-clipped reads (Number=1,Type=Integer)
INFO/AD     .. Total allelic depth (Number=R,Type=Integer)
INFO/ADF    .. Total allelic depths on the forward strand (Number=R,Type=Integer)
INFO/ADR    .. Total allelic depths on the reverse strand (Number=R,Type=Integer)
INFO/SCR    .. Number of soft-clipped reads (Number=1,Type=Integer)
FORMAT/DV   .. Deprecated in favor of FORMAT/AD; Number of high-quality non-reference bases, (Number=1,Type=Integer)
FORMAT/DP4  .. Deprecated in favor of FORMAT/ADF and FORMAT/ADR; Number of high-quality ref-forward, ref-reverse,
               alt-forward and alt-reverse bases (Number=4,Type=Integer)
FORMAT/DPR  .. Deprecated in favor of FORMAT/AD; Number of high-quality bases for each observed allele (Number=R,Type=Integer)
INFO/DPR    .. Deprecated in favor of INFO/AD; Number of high-quality bases for each observed allele (Number=R,Type=Integer)</pre> <p><b>-g, --gvcf</b> <i>INT</i>[,...]</p>
<p>output gVCF blocks of homozygous REF calls, with depth (DP) ranges specified by the list of integers. For example, passing <i>5,15</i> will group sites into two types of gVCF blocks, the first with minimum per-sample DP from the interval [5,15) and the latter with minimum depth 15 or more. In this example, sites with minimum per-sample depth less than 5 will be printed as separate records, outside of gVCF blocks.</p>
<p><b>--no-version</b></p>
<p>see <b>Common Options</b></p>
<p><b>-o, --output</b> <i>FILE</i></p>
<p>Write output to <i>FILE</i>, rather than the default of standard output. (The same short option is used for both <b>--open-prob</b> and <b>--output</b>. If <b>-o</b>'s argument contains any non-digit characters other than a leading + or - sign, it is interpreted as <b>--output</b>. Usually the filename extension will take care of this, but to write to an entirely numeric filename use <b>-o</b> <b>./123</b> or <b>--output 123</b>.)</p>
<p><b>-O, --output-type</b> <i>b</i>|<i>u</i>|<i>z</i>|<i>v</i>[0-9]</p>
<p>see <b>Common Options</b></p>
<p><b>--threads</b> <i>INT</i></p>
<p>see <b>Common Options</b></p>
<p><b>-U, --mwu-u</b></p>
<p>The the previous Mann-Whitney U test score from version 1.12 and earlier. This is a probability score, but importantly it folds probabilities above or below the desired score into the same P. The new Mann-Whitney U test score is a &quot;Z score&quot;, expressing the score as the number of standard deviations away from the mean (with zero being matching the mean). It keeps both positive and negative values. This can be important for some tests where errors are asymmetric.</p> <pre>This option changes the INFO field names produced back to the ones
used by the earlier Bcftools releases.  For excample BQBZ becomes
BQB.</pre> <p><b>-v, --verbosity</b> <i>INT</i></p>
<p>see <b>Common Options</b></p>
<p><b>-W</b>[<i>FMT</i>]<b>, -W</b>[=<i>FMT</i>]<b>, --write-index</b>[=<i>FMT</i>]</p>
<p>Automatically index the output file. <i>FMT</i> is optional and can be one of &quot;tbi&quot; or &quot;csi&quot; depending on output file format.</p> <h3>Options for SNP/INDEL genotype likelihood computation</h3>
<p><b>-X, --config</b> <i>STR</i></p>
<p>Specify a platform specific configuration profile. Specifying the profile as &quot;list&quot; will list the available profile names and the parameters they change. There are profiles named after a release, which should be used if you wish to ensure forward compatibility of results. The non-versioned names (eg &quot;illumina&quot;) will always point to the most recent set of parameters for that instrument type. The current values are:</p> <pre>1.12            -Q13 -h100 -m1</pre>  <pre>bgi
bgi-1.20        --indels-cns -B --indel-size 80 -F0.1 --indel-bias 0.9
                --seqq-offset 120</pre>  <pre>illumina-1.18   [ default values ]</pre>  <pre>illumina
illumina-1.20   --indels-cns --seqq-offset 125</pre>  <pre>ont             -B -Q5 --max-BQ 30 -I</pre>  <pre>ont-sup
ont-sup-1.20    --indels-cns -B -Q1 --max-BQ 35 --delta-BQ 99 -F0.2
                -o15 -e1 -h110 --del-bias 0.4 --indel-bias 0.7
                --poly-mqual --seqq-offset 130 --indel-size 80</pre>  <pre>pacbio-ccs-1.18 -D -Q5 --max-BQ 50 -F0.1 -o25 -e1 -M99999</pre>  <pre>pacbio-ccs
pacbio-ccs-1.20  --indels-cns -B -Q5 --max-BQ 50 -F0.1 -o25 -e1 -h300
                 --delta-BQ 10 --del-bias 0.4 --poly-mqual
                 --indel-bias 0.9 --seqq-offset 118 --indel-size 80
                 --score-vs-ref 0.7</pre>  <pre>ultima
ultima-1.20      --indels-cns -B -Q1 --max-BQ 30 --delta-BQ 10 -F0.15
                 -o20 -e10 -h250 --del-bias 0.3 --indel-bias 0.7
                 --poly-mqual --seqq-offset 140 --score-vs-ref 0.3
                 --indel-size 80</pre> <p><b>--ar, --ambig-reads</b> <i>drop</i>|<i>incAD</i>|<i>incAD0</i></p>
<p>What to do with ambiguous indel reads that do not span an entire short tandem repeat region: discard ambiguous reads from calling and do not increment high-quality AD depth counters (<i>drop</i>), exclude from calling but increment AD counters proportionally (<i>incAD</i>), exclude from calling and increment the first value of the AD counter (<i>incAD0</i>) [<i>drop</i>]</p>
<p><b>-e, --ext-prob</b> <i>INT</i></p>
<p>Phred-scaled gap extension sequencing error probability. Reducing <i>INT</i> leads to longer indels [20]</p>
<p><b>-F, --gap-frac</b> <i>FLOAT</i></p>
<p>Minimum fraction of gapped reads [0.002]</p>
<p><b>-h, --tandem-qual</b> <i>INT</i></p>
<p>Coefficient for modeling homopolymer errors. Given an <i>l</i>-long homopolymer run, the sequencing error of an indel of size s is modeled as <i>INT</i>*s/l [500] Increasing this informs the caller that indels in long homopolymers are more likely genuine and less likely to be sequencing artifacts. Hence increasing tandem-qual will have higher recall and lower precision. Bcftools 1.12 and earlier had a default of 100, which was tuned around more error prone instruments. Note changing this may have a minor impact on SNP calling too. For maximum SNP calling accuracy, it may be preferable to adjust this lower again, although this will adversely affect indels.</p>
<p><b>--indel-bias</b> <i>FLOAT</i></p>
<p>Skews the indel scores up or down, trading recall (low false-negative) vs precision (low false-positive) [1.0]. In Bcftools 1.12 and earlier this parameter didn’t exist, but had an implied value of 1.0. If you are planning to do heavy filtering of variants, selecting the best quality ones only (favouring precision over recall), it is advisable to set this lower (such as 0.75) while higher depth samples or where you favour recall rates over precision may work better with a higher value such as 2.0.</p>
<p><b>--del-bias</b> <i>FLOAT</i></p>
<p>Skews the likelihood of deletions over insertions. Defaults to an even distribution value of 1.0. Lower values imply a higher rate of false positive deletions (meaning candidate deletions are less likely to be real).</p>
<p><b>--indel-size</b> <i>INT</i></p>
<p>Indel window size to use when assessing the quality of candidate indels. Note that although the window size approximately corresponds to the maximum indel size considered, it is not an exact threshold [110]</p>
<p><b>--seqq-offset</b> <i>INT</i></p>
<p>Tunes the importance of indel sequence quality per depth. The final &quot;seqQ&quot; quality used is &quot;offset - 5*MIN(depth,20)&quot;. [120]</p>
<p><b>--poly-mqual</b></p>
<p>Use the lowest quality value within a homopolymer run, instead of the quality immediately adjacent to the indel. This may be important for unclocked instruments, particularly ones with a flow chemistry where runs of bases of identical type are incorporated together.</p>
<p><b>-I, --skip-indels</b></p>
<p>Do not perform INDEL calling</p>
<p><b>-L, --max-idepth</b> <i>INT</i></p>
<p>Skip INDEL calling if the average per-sample depth is above <i>INT</i> [250]</p>
<p><b>-m, --min-ireads</b> <i>INT</i></p>
<p>Minimum number gapped reads for indel candidates <i>INT</i> [1]</p>
<p><b>-M, --max-read-len</b> <i>INT</i></p>
<p>The maximum read length permitted by the BAQ algorithm [500]. Variants are still called on longer reads, but they will not be passed through the BAQ method. This limit exists to prevent excessively long BAQ times and high memory usage. Note if partial BAQ is enabled with <i>-D</i> then raising this parameter will likely not have a significant a CPU cost.</p>
<p><b>-o, --open-prob</b> <i>INT</i></p>
<p>Phred-scaled gap open sequencing error probability. Reducing <i>INT</i> leads to more indel calls. (The same short option is used for both <b>--open-prob</b> and <b>--output</b>. When -o’s argument contains only an optional + or - sign followed by the digits 0 to 9, it is interpreted as <b>--open-prob</b>.) [40]</p>
<p><b>-p, --per-sample-mF</b></p>
<p>Apply <b>-m</b> and <b>-F</b> thresholds per sample to increase sensitivity of calling. By default both options are applied to reads pooled from all samples.</p>
<p><b>-P, --platforms</b> <i>STR</i></p>
<p>Comma-delimited list of platforms (determined by <b>@RG-PL</b>) from which indel candidates are obtained. It is recommended to collect indel candidates from sequencing technologies that have low indel error rate such as ILLUMINA [all]</p> <h3>Examples:</h3>
<p>Call SNPs and short INDELs, then mark low quality sites and sites with the read depth exceeding a limit. (The read depth should be adjusted to about twice the average read depth as higher read depths usually indicate problematic regions which are often enriched for artefacts.) One may consider to add <b>-C50</b> to mpileup if mapping quality is overestimated for reads containing excessive mismatches. Applying this option usually helps for BWA-backtrack alignments, but may not other aligners.</p>
 <pre>    bcftools mpileup -Ou -f ref.fa aln.bam | \
    bcftools call -Ou -mv | \
    bcftools filter -s LowQual -e 'QUAL&lt;20 || DP&gt;100' &gt; var.flt.vcf</pre> <h3>bcftools norm [<i>OPTIONS</i>] <i>file.vcf.gz</i></h3>
<p>Left-align and normalize indels, check if REF alleles match the reference, split multiallelic sites into multiple rows; recover multiallelics from multiple rows. Left-alignment and normalization will only be applied if the <b>--fasta-ref</b> option is supplied.</p>
<p><b>-a, --atomize</b></p>
<p>Decompose complex variants, e.g. split MNVs into consecutive SNVs. See also <b>--atom-overlaps</b> and <b>--old-rec-tag</b>.</p>
<p><b>--atom-overlaps</b> <i>.</i>|<i>*</i></p>
<p>Alleles missing because of an overlapping variant can be set either to missing (.) or to the star alele (*), as recommended by the VCF specification. IMPORTANT: Note that asterisk is expaneded by shell and must be put in quotes or escaped by a backslash:</p>
 <pre>    # Before atomization:
    100  CC  C,GG   1/2
    # After:
    #   bcftools norm -a --atom-overlaps .
    100         C         G      ./1
    100         CC         C      1/.
    101         C         G      ./1
    # After:
    #   bcftools norm -a --atom-overlaps '*'
    #   bcftools norm -a --atom-overlaps \*
    100         C         G,*    2/1
    100         CC         C,*    1/2
    101         C         G,*    2/1</pre> <p><b>-c, --check-ref</b> <i>e</i>|<i>w</i>|<i>x</i>|<i>s</i></p>
<p>what to do when incorrect or missing REF allele is encountered: exit (<i>e</i>), warn (<i>w</i>), exclude (<i>x</i>), or set/fix (<i>s</i>) bad sites. The <i>w</i> option can be combined with <i>x</i> and <i>s</i>. Note that <i>s</i> can swap alleles and will update genotypes (GT) and AC counts, but will not attempt to fix PL or other fields. Also note, and this cannot be stressed enough, that <i>s</i> will NOT fix strand issues in your VCF, do NOT use it for that purpose!!! (Instead see <i></i> &lt;http://samtools.github.io/bcftools/howtos/plugin.af-dist.html&gt; and <i></i> &lt;http://samtools.github.io/bcftools/howtos/plugin.fixref.html&gt;.)</p>
<p><b>-d, --rm-dup</b> <i>snps</i>|<i>indels</i>|<i>both</i>|<i>all</i>|<i>exact</i></p>
<p>If a record is present multiple times, output only the first instance. See also <b>--collapse</b> in <b>Common Options</b>.</p>
<p><b>-D, --remove-duplicates</b></p>
<p>If a record is present in multiple files, output only the first instance. Alias for <b>-d exact</b>, deprecated.</p>
<p><b>-e, --exclude</b> <i>EXPRESSION</i></p>
<p>do not normalize input records for which <i>EXPRESSION</i> is true. For valid expressions see <b>EXPRESSIONS</b>. Note that duplicate removal ignores this option.</p>
<p><b>-f, --fasta-ref</b> <i>FILE</i></p>
<p>reference sequence. Supplying this option will turn on left-alignment and normalization, however, see also the <b>--do-not-normalize</b> option below.</p>
<p><b>--force</b></p>
<p>try to proceed with <b>-m-</b> even if malformed tags with incorrect number of fields are encountered, discarding such tags. (Experimental, use at your own risk.)</p>
<p><b>-g, --gff-annot</b> <i>FILE</i></p>
<p>when a GFF file is provided, follow HGVS 3’rule and right-align variants in transcripts on the forward strand. In case of overlapping transcripts, the default mode is to left-align the variant. For a description of the supported GFF3 file format see <b>bcftools csq</b>.</p>
<p><b>-i, --include</b> <i>EXPRESSION</i></p>
<p>normalize only input records for which <i>EXPRESSION</i> is true. For valid expressions see <b>EXPRESSIONS</b>. Note that duplicate removal ignores this option.</p>
<p><b>--keep-sum</b> <i>TAG</i>[,...]</p>
<p>keep vector sum constant when splitting multiallelic sites. Only AD tag is currently supported. See also <i></i> &lt;https://github.com/samtools/bcftools/issues/360&gt;</p>
<p><b>-m, --multiallelics</b> <b>-</b>|<b>+</b>[<i>snps</i>|<i>indels</i>|<i>both</i>|<i>any</i>]</p>
<p>split multiallelic sites into biallelic records (<b>-</b>) or join biallelic sites into multiallelic records (<b>+</b>). An optional type string can follow which controls variant types which should be split or merged together: If only SNP records should be split or merged, specify <i>snps</i>; if both SNPs and indels should be merged separately into two records, specify <i>both</i>; if SNPs and indels should be merged into a single record, specify <i>any</i>.  
<br/>
 
<br/>
Note that multiallelic sites with both SNPs and indels will be split into biallelic sites with both <b>-m -snps</b> and <b>-m -indels</b>.</p>
<p><b>--multi-overlaps</b> <i>0</i>|<i>.</i></p>
<p>use the reference (<i>0</i>) or missing (<i>.</i>) allele for overlapping alleles after splitting multiallelic sites</p>
<p><b>--no-version</b></p>
<p>see <b>Common Options</b></p>
<p><b>-N, --do-not-normalize</b></p>
<p>the <i>-c s</i> option can be used to fix or set the REF allele from the reference <i>-f</i>. The <i>-N</i> option will not turn on indel normalisation as the <i>-f</i> option normally implies</p>
<p><b>--old-rec-tag</b> <i>STR</i></p>
<p>Add INFO/STR annotation with the original record. The format of the annotation is CHROM|POS|REF|ALT|USED_ALT_IDX.</p>
<p><b>-o, --output</b> <i>FILE</i></p>
<p>see <b>Common Options</b></p>
<p><b>-O, --output-type</b> <i>b</i>|<i>u</i>|<i>z</i>|<i>v</i>[0-9]</p>
<p>see <b>Common Options</b></p>
<p><b>-r, --regions</b> <i>chr</i>|<i>chr:pos</i>|<i>chr:from-to</i>|<i>chr:from-</i>[,...]</p>
<p>see <b>Common Options</b></p>
<p><b>-R, --regions-file</b> <i>file</i></p>
<p>see <b>Common Options</b></p>
<p><b>--regions-overlap</b> <i>0</i>|<i>1</i>|<i>2</i></p>
<p>see <b>Common Options</b></p>
<p><b>-s, --strict-filter</b></p>
<p>when merging (<i>-m+</i>), merged site is PASS only if all sites being merged PASS</p>
<p><b>-S, --sort</b> <i>pos</i>|<i>lex</i></p>
<p>when splitting sites or processing duplicates, sort records on output by POS only (<i>pos</i>, the default) or by POS and lexicographically by REF+ALT (<i>lex</i>)</p>
<p><b>-t, --targets</b> <i>LIST</i></p>
<p>see <b>Common Options</b></p>
<p><b>-T, --targets-file</b> <i>FILE</i></p>
<p>see <b>Common Options</b></p>
<p><b>--targets-overlap</b> <i>0</i>|<i>1</i>|<i>2</i></p>
<p>see <b>Common Options</b></p>
<p><b>--threads</b> <i>INT</i></p>
<p>see <b>Common Options</b></p>
<p><b>-v, --verbosity</b> <i>INT</i></p>
<p>see <b>Common Options</b></p>
<p><b>-w, --site-win</b> <i>INT</i></p>
<p>maximum distance between two records to consider when locally sorting variants which changed position during the realignment</p>
<p><b>-W</b>[<i>FMT</i>]<b>, -W</b>[=<i>FMT</i>]<b>, --write-index</b>[=<i>FMT</i>]</p>
<p>Automatically index the output file. <i>FMT</i> is optional and can be one of &quot;tbi&quot; or &quot;csi&quot; depending on output file format.</p> <h3>bcftools [plugin <i>NAME</i>|+<i>NAME</i>] <i>[OPTIONS]</i> <i>FILE</i> — <i>[PLUGIN OPTIONS]</i></h3>
<p>A common framework for various utilities. The plugins can be used the same way as normal commands only their name is prefixed with &quot;+&quot;. Most plugins accept two types of parameters: general options shared by all plugins followed by a separator, and a list of plugin-specific options. There are some exceptions to this rule, some plugins do not accept the common options and implement their own parameters. Therefore please pay attention to the usage examples that each plugin comes with.</p> <h3>VCF input options:</h3>
<p><b>-e, --exclude</b> <i>EXPRESSION</i></p>
<p>exclude sites for which <i>EXPRESSION</i> is true. For valid expressions see <b>EXPRESSIONS</b>.</p>
<p><b>-i, --include</b> <i>EXPRESSION</i></p>
<p>include only sites for which <i>EXPRESSION</i> is true. For valid expressions see <b>EXPRESSIONS</b>.</p>
<p><b>-r, --regions</b> <i>chr</i>|<i>chr:pos</i>|<i>chr:from-to</i>|<i>chr:from-</i>[,...]</p>
<p>see <b>Common Options</b></p>
<p><b>-R, --regions-file</b> <i>file</i></p>
<p>see <b>Common Options</b></p>
<p><b>--regions-overlap</b> <i>0</i>|<i>1</i>|<i>2</i></p>
<p>see <b>Common Options</b></p>
<p><b>-t, --targets</b> <i>chr</i>|<i>chr:pos</i>|<i>chr:from-to</i>|<i>chr:from-</i>[,...]</p>
<p>see <b>Common Options</b></p>
<p><b>-T, --targets-file</b> <i>file</i></p>
<p>see <b>Common Options</b></p>
<p><b>--targets-overlap</b> <i>0</i>|<i>1</i>|<i>2</i></p>
<p>see <b>Common Options</b></p> <h3>VCF output options:</h3>
<p><b>--no-version</b></p>
<p>see <b>Common Options</b></p>
<p><b>-o, --output</b> <i>FILE</i></p>
<p>see <b>Common Options</b></p>
<p><b>-O, --output-type</b> <i>b</i>|<i>u</i>|<i>z</i>|<i>v</i>[0-9]</p>
<p>see <b>Common Options</b></p>
<p><b>--threads</b> <i>INT</i></p>
<p>see <b>Common Options</b></p>
<p><b>-W</b>[<i>FMT</i>]<b>, -W</b>[=<i>FMT</i>]<b>, --write-index</b>[=<i>FMT</i>]</p>
<p>Automatically index the output file. <i>FMT</i> is optional and can be one of &quot;tbi&quot; or &quot;csi&quot; depending on output file format.</p> <h3>Plugin options:</h3>
<p><b>-h, --help</b></p>
<p>list plugin’s options</p>
<p><b>-l, --list-plugins</b></p>
<p>List all available plugins.</p><p>By default, appropriate system directories are searched for installed plugins. You can override this by setting the BCFTOOLS_PLUGINS environment variable to a colon-separated list of directories to search. If BCFTOOLS_PLUGINS begins with a colon, ends with a colon, or contains adjacent colons, the system directories are also searched at that position in the list of directories.</p> <p><b>-v, --verbosity</b> <i>INT</i></p>
<p>see <b>Common Options</b></p>
<p><b>-V, --version</b></p>
<p>print version string and exit</p> <h3>List of plugins coming with the distribution:</h3>
<p><b>ad-bias</b></p>
<p>find positions with wildly varying ALT allele frequency (Fisher test on FMT/AD)</p>
<p><b>add-variantkey</b></p>
<p>add VariantKey INFO fields VKX and RSX</p>
<p><b>af-dist</b></p>
<p>collect AF deviation stats and GT probability distribution given AF and assuming HWE</p>
<p><b>vrfs</b></p>
<p>assess site noisiness (variant read frequency score) from a large number of unaffected parental samples</p>
<p><b>allele-length</b></p>
<p>count the frequency of the length of REF, ALT and REF+ALT</p>
<p><b>check-ploidy</b></p>
<p>check if ploidy of samples is consistent for all sites</p>
<p><b>check-sparsity</b></p>
<p>print samples without genotypes in a region or chromosome</p>
<p><b>color-chrs</b></p>
<p>color shared chromosomal segments, requires trio VCF with phased GTs</p>
<p><b>contrast</b></p>
<p>runs a basic association test, per-site or in a region, and checks for novel alleles and genotypes in two groups of samples. Adds the following INFO annotations:</p>
<p>•PASSOC .. Fisher’s exact test probability of genotypic association (REF vs non-REF allele)</p>

<p>•FASSOC .. proportion of non-REF allele in controls and cases</p>

<p>•NASSOC .. number of control-ref, control-alt, case-ref and case-alt alleles</p>

<p>•NOVELAL .. lists samples with a novel allele not observed in the control group</p>

<p>•NOVELGT .. lists samples with a novel genotype not observed in the control group</p> <p><b>counts</b></p>
<p>a minimal plugin which counts number of SNPs, Indels, and total number of sites.</p>
<p><b>dosage</b></p>
<p>print genotype dosage. By default the plugin searches for PL, GL and GT, in that order.</p>
<p><b>fill-from-fasta</b></p>
<p>fill INFO or REF field based on values in a fasta file</p>
<p><b>fill-tags</b></p>
<p>set various INFO tags. The list of tags supported in this version:</p>
<p>•INFO/AC Number:A Type:Integer .. Allele count in genotypes</p>

<p>•INFO/AC_Hom Number:A Type:Integer .. Allele counts in homozygous genotypes</p>

<p>•INFO/AC_Het Number:A Type:Integer .. Allele counts in heterozygous genotypes</p>

<p>•INFO/AC_Hemi Number:A Type:Integer .. Allele counts in hemizygous genotypes</p>

<p>•INFO/AF Number:A Type:Float .. Allele frequency</p>

<p>•INFO/AN Number:1 Type:Integer .. Total number of alleles in called genotypes</p>

<p>•INFO/ExcHet Number:A Type:Float .. Test excess heterozygosity; 1=good, 0=bad</p>

<p>•INFO/END Number:1 Type:Integer .. End position of the variant</p>

<p>•INFO/F_MISSING Number:1 Type:Float .. Fraction of missing genotypes</p>

<p>•INFO/HWE Number:A Type:Float .. HWE test (PMID:15789306); 1=good, 0=bad</p>

<p>•INFO/MAF Number:A Type:Float .. Minor Allele frequency</p>

<p>•INFO/NS Number:1 Type:Integer .. Number of samples with data</p>

<p>•INFO/TYPE Number:. Type:String .. The record type (REF,SNP,MNP,INDEL,etc)</p>

<p>•FORMAT/VAF Number:A Type:Float .. The fraction of reads with the alternate allele, requires FORMAT/AD or ADF+ADR</p>

<p>•FORMAT/VAF1 Number:1 Type:Float .. The same as FORMAT/VAF but for all alternate alleles cumulatively</p>

<p>•TAG=func(TAG) Number:1 Type:Integer .. Experimental support for user-defined expressions such as &quot;DP=sum(DP)&quot;</p> <p><b>fixploidy</b></p>
<p>sets correct ploidy</p>
<p><b>fixref</b></p>
<p>determine and fix strand orientation</p>
<p><b>frameshifts</b></p>
<p>annotate frameshift indels</p>
<p><b>GTisec</b></p>
<p>count genotype intersections across all possible sample subsets in a vcf file</p>
<p><b>GTsubset</b></p>
<p>output only sites where the requested samples all exclusively share a genotype</p>
<p><b>guess-ploidy</b></p>
<p>determine sample sex by checking genotype likelihoods (GL,PL) or genotypes (GT) in the non-PAR region of chrX.</p>
<p><b>gvcfz</b></p>
<p>compress gVCF file by resizing non-variant blocks according to specified criteria</p>
<p><b>impute-info</b></p>
<p>add imputation information metrics to the INFO field based on selected FORMAT tags</p>
<p><b>indel-stats</b></p>
<p>calculates per-sample or de novo indels stats. The usage and format is similar to <b>smpl-stats</b> and <b>trio-stats</b></p>
<p><b>isecGT</b></p>
<p>compare two files and set non-identical genotypes to missing</p>
<p><b>mendelian</b></p>
<p>count Mendelian consistent / inconsistent genotypes (deprecated, use +mendelian2 instead)</p>
<p><b>mendelian2</b></p>
<p>count Mendelian consistent / inconsistent genotypes.</p>
<p><b>missing2ref</b></p>
<p>sets missing genotypes (&quot;./.&quot;) to ref allele (&quot;0/0&quot; or &quot;0|0&quot;)</p>
<p><b>parental-origin</b></p>
<p>determine parental origin of a CNV region</p>
<p><b>prune</b></p>
<p>annotate sites with or prune sites by the number of variants within a window, Lewontin’s D (doi:10.1093/molbev/msz265), Ragsdale’s D (doi:10.1534/genetics.108.093153), or correlation coefficient r-squared.</p>
<p><b>remove-overlaps</b></p>
<p>remove overlapping variants and duplicate sites</p>
<p><b>scatter</b></p>
<p>intended as an inverse to bcftools concat, scatter VCF by chunks or regions, creating multiple VCFs.</p>
<p><b>setGT</b></p>
<p>general tool to set genotypes according to rules requested by the user</p>
<p><b>smpl-stats</b></p>
<p>calculates basic per-sample stats. The usage and format is similar to <b>indel-stats</b> and <b>trio-stats</b>.</p>
<p><b>split</b></p>
<p>split VCF by sample, creating single- or multi-sample VCFs</p>
<p><b>split-vep</b></p>
<p>extract fields from structured annotations such as INFO/CSQ created by VEP or INFO/BCSQ created by bcftools/csq. These can be added as a new INFO field to the VCF or in a custom text format. See <i></i> &lt;http://samtools.github.io/bcftools/howtos/plugin.split-vep.html&gt; for more.</p>
<p><b>tag2tag</b></p>
<p>Convert between similar tags, such as GL,PL,GP or QR,QA,QS or tags with localized alleles e.g. LPL,LAD. See <i></i> &lt;http://samtools.github.io/bcftools/howtos/plugin.tag2tag.html&gt; for more.</p>
<p><b>trio-dnm2</b></p>
<p>screen variants for possible de-novo mutations in trios</p>
<p><b>trio-stats</b></p>
<p>calculate transmission rate in trio children. The usage and format is similar to <b>indel-stats</b> and <b>smpl-stats</b>.</p>
<p><b>trio-switch-rate</b></p>
<p>calculate phase switch rate in trio samples, children samples must have phased GTs</p>
<p><b>variant-distance</b></p>
<p>annotate sites with the distance to the nearest variant</p>
<p><b>variantkey-hex</b></p>
<p>generate unsorted VariantKey-RSid index files in hexadecimal format</p>
<p><b>vcf2table</b></p>
<p>print the variants as a set of tables</p> <h3>Examples:</h3> <pre># List options common to all plugins
bcftools plugin
# List available plugins
bcftools plugin -l
# Run a plugin
bcftools plugin counts in.vcf
# Run a plugin using the abbreviated &quot;+&quot; notation
bcftools +counts in.vcf
# Run a plugin from an explicit location
bcftools +/path/to/counts.so in.vcf
# The input VCF can be streamed just like in other commands
cat in.vcf | bcftools +counts
# Print usage information of plugin &quot;dosage&quot;
bcftools +dosage -h
# Replace missing genotypes with 0/0
bcftools +missing2ref in.vcf
# Replace missing genotypes with 0|0
bcftools +missing2ref in.vcf -- -p</pre> <h3>Plugins troubleshooting:</h3>
<p>Things to check if your plugin does not show up in the <b>bcftools plugin -l</b> output:</p>

<p>•Run with the <b>-v</b> option for verbose output: <b>bcftools plugin -lv</b></p>

<p>•Does the environment variable BCFTOOLS_PLUGINS include the correct path?</p> <h3>Plugins API:</h3> <pre>// Short description used by 'bcftools plugin -l'
const char *about(void);
// Longer description used by 'bcftools +name -h'
const char *usage(void);
// Called once at startup, allows initialization of local variables.
// Return 1 to suppress normal VCF/BCF header output, -1 on critical
// errors, 0 otherwise.
int init(int argc, char **argv, bcf_hdr_t *in_hdr, bcf_hdr_t *out_hdr);
// Called for each VCF record, return NULL to suppress the output
bcf1_t *process(bcf1_t *rec);
// Called after all lines have been processed to clean up
void destroy(void);</pre> <h3>bcftools polysomy [<i>OPTIONS</i>] <i>file.vcf.gz</i></h3>
<p>Detect number of chromosomal copies in VCFs annotates with the Illumina’s B-allele frequency (BAF) values. Note that this command is not compiled in by default, see the section <b>Optional Compilation with GSL</b> in the INSTALL file for help.</p> <h3>General options:</h3>
<p><b>-o, --output-dir</b> <i>path</i></p>
<p>output directory</p>
<p><b>-r, --regions</b> <i>chr</i>|<i>chr:pos</i>|<i>chr:from-to</i>|<i>chr:from-</i>[,...]</p>
<p>see <b>Common Options</b></p>
<p><b>-R, --regions-file</b> <i>file</i></p>
<p>see <b>Common Options</b></p>
<p><b>--regions-overlap</b> <i>0</i>|<i>1</i>|<i>2</i></p>
<p>see <b>Common Options</b></p>
<p><b>-s, --sample</b> <i>string</i></p>
<p>sample name</p>
<p><b>-t, --targets</b> <i>LIST</i></p>
<p>see <b>Common Options</b></p>
<p><b>-T, --targets-file</b> <i>FILE</i></p>
<p>see <b>Common Options</b></p>
<p><b>--targets-overlap</b> <i>0</i>|<i>1</i>|<i>2</i></p>
<p>see <b>Common Options</b></p>
<p><b>-v, --verbosity</b> <i>INT</i></p>
<p>verbose debugging output which gives hints about the thresholds and decisions made by the program. Note that the exact output can change between versions. See also <b>Common Options</b></p> <h3>Algorithm options:</h3>
<p><b>-b, --peak-size</b> <i>float</i></p>
<p>the minimum peak size considered as a good match can be from the interval [0,1] where larger is stricter</p>
<p><b>-c, --cn-penalty</b> <i>float</i></p>
<p>a penalty for increasing copy number state. How this works: multiple peaks are always a better fit than a single peak, therefore the program prefers a single peak (normal copy number) unless the absolute deviation of the multiple peaks fit is significantly smaller. Here the meaning of &quot;significant&quot; is given by the <i>float</i> from the interval [0,1] where larger is stricter.</p>
<p><b>-f, --fit-th</b> <i>float</i></p>
<p>threshold for goodness of fit (normalized absolute deviation), smaller is stricter</p>
<p><b>-i, --include-aa</b></p>
<p>include also the AA peak in CN2 and CN3 evaluation. This usually requires increasing <b>-f</b>.</p>
<p><b>-m, --min-fraction</b> <i>float</i></p>
<p>minimum distinguishable fraction of aberrant cells. The experience shows that trustworthy are estimates of 20% and more.</p>
<p><b>-p, --peak-symmetry</b> <i>float</i></p>
<p>a heuristics to filter failed fits where the expected peak symmetry is violated. The <i>float</i> is from the interval [0,1] and larger is stricter</p> <h3>bcftools query [<i>OPTIONS</i>] <i>file.vcf.gz</i> [<i>file.vcf.gz</i> [...]]</h3>
<p>Extracts fields from VCF or BCF files and outputs them in user-defined format.</p>
<p><b>-e, --exclude</b> <i>EXPRESSION</i></p>
<p>exclude sites for which <i>EXPRESSION</i> is true. For valid expressions see <b>EXPRESSIONS</b>.</p>
<p><b>--force-samples</b></p>
<p>continue even when some samples requested via <b>-s/-S</b> do not exist</p>
<p><b>-f, --format</b> <i>FORMAT</i></p>
<p>learn by example, see below</p>
<p><b>-F, --print-filtered</b> <i>STR</i></p>
<p>by default, samples failing <b>-i/-e</b> filtering expressions are suppressed from output when FORMAT fields are queried (for example <i>%CHROM %POS [ %GT]</i>). With <b>-F</b>, such fields will be still printed but instead of their actual value, <i>STR</i> will be used.</p>
<p><b>-H, --print-header</b></p>
<p>print header. By default, the header is printed with column indices, e.g. &quot;#[1]CHROM&quot;. These can be suppressed by giving the option twice, &quot;-HH&quot;.</p>
<p><b>-i, --include</b> <i>EXPRESSION</i></p>
<p>include only sites for which <i>EXPRESSION</i> is true. For valid expressions see <b>EXPRESSIONS</b>.</p>
<p><b>-l, --list-samples</b></p>
<p>list sample names and exit</p>
<p><b>-N, --disable-automatic-newline</b></p>
<p>disable automatic addition of a missing newline character at the end of the formatting expression. By default, the program checks if the expression contains a newline and appends it if not, to prevent formatting the entire output into a single line by mistake. Note that versions prior to 1.18 had no automatic check and newline had to be included explicitly.</p>
<p><b>-o, --output</b> <i>FILE</i></p>
<p>see <b>Common Options</b></p>
<p><b>-r, --regions</b> <i>chr</i>|<i>chr:pos</i>|<i>chr:from-to</i>|<i>chr:from-</i>[,...]</p>
<p>see <b>Common Options</b></p>
<p><b>-R, --regions-file</b> <i>file</i></p>
<p>see <b>Common Options</b></p>
<p><b>--regions-overlap</b> <i>0</i>|<i>1</i>|<i>2</i></p>
<p>see <b>Common Options</b></p>
<p><b>-s, --samples</b> <i>LIST</i></p>
<p>see <b>Common Options</b></p>
<p><b>-S, --samples-file</b> <i>FILE</i></p>
<p>see <b>Common Options</b></p>
<p><b>-t, --targets</b> <i>chr</i>|<i>chr:pos</i>|<i>chr:from-to</i>|<i>chr:from-</i>[,...]</p>
<p>see <b>Common Options</b></p>
<p><b>-T, --targets-file</b> <i>file</i></p>
<p>see <b>Common Options</b></p>
<p><b>--targets-overlap</b> <i>0</i>|<i>1</i>|<i>2</i></p>
<p>see <b>Common Options</b></p>
<p><b>-u, --allow-undef-tags</b></p>
<p>do not throw an error if there are undefined tags in the format string, print &quot;.&quot; instead</p>
<p><b>-v, --vcf-list</b> <i>FILE</i></p>
<p>process multiple VCFs listed in the file</p>
<p><b>--verbosity</b> <i>INT</i></p>
<p>see <b>Common Options</b></p> <h3>Format:</h3> <pre>%CHROM          The CHROM column (similarly also other columns: POS, ID, REF, ALT, QUAL, FILTER)
%END            End position of the REF allele
%END0           End position of the REF allele in 0-based coordinates
%FIRST_ALT      Alias for %ALT{0}
%FORMAT         Prints all FORMAT fields or a subset of samples with -s or -S
%GT             Genotype (e.g. 0/1)
%FUNCTION       Functions supported by the -i/-e filtering expressions (e.g. &quot;[ %sSUM(FMT/AD)] %SUM(FMT/AD) %SUM(INFO/AD)&quot;)
%INFO           Prints the whole INFO column
%INFO/TAG       Any tag in the INFO column
%IUPACGT        Genotype translated to IUPAC ambiguity codes (e.g. M instead of C/A)
%LINE           Prints the whole line
%MASK           Indicates presence of the site in other files (with multiple files)
%N_PASS(expr)   Number of samples that pass the filtering expression (see *&lt;&lt;expressions,EXPRESSIONS&gt;&gt;*)
%POS0           POS in 0-based coordinates
%PBINOM(TAG)    Calculate phred-scaled binomial probability, the allele index is determined from GT
%SAMPLE         Sample name
%TAG{INT}       Curly brackets to print a subfield (e.g. INFO/TAG{1}, the indexes are 0-based)
%TBCSQ          Translated FORMAT/BCSQ. See the csq command above for explanation and examples.
%TGT            Translated genotype (e.g. C/A)
%TYPE           Variant type (REF, SNP, MNP, INDEL, BND, OTHER)
%VKX            VariantKey, biallelic hexadecimal encoding of CHROM,POS,REF,ALT (https://github.com/tecnickcom/variantkey)
[]              Format fields must be enclosed in brackets to loop over all samples
\n              new line
\t              tab character</pre>  <pre>Everything else is printed verbatim.</pre> <h3>Examples:</h3> <pre># Print chromosome, position, ref allele and the first alternate allele
bcftools query -f '%CHROM  %POS  %REF  %ALT{0}\n' file.vcf.gz</pre>  <pre># Similar to above, but use tabs instead of spaces, add sample name and genotype
bcftools query -f '%CHROM\t%POS\t%REF\t%ALT[\t%SAMPLE=%GT]\n' file.vcf.gz</pre>  <pre># Print FORMAT/GT fields followed by FORMAT/GT fields
bcftools query -f 'GQ:[ %GQ] \t GT:[ %GT]\n' file.vcf</pre>  <pre># Make a BED file: chr, pos (0-based), end pos (1-based), id
bcftools query -f'%CHROM\t%POS0\t%END\t%ID\n' file.bcf</pre>  <pre># Print only samples with alternate (non-reference) genotypes
bcftools query -f'[%CHROM:%POS %SAMPLE %GT\n]' -i'GT=&quot;alt&quot;' file.bcf</pre>  <pre># Print all samples at sites with at least one alternate genotype
bcftools view -i'GT=&quot;alt&quot;' file.bcf -Ou | bcftools query -f'[%CHROM:%POS %SAMPLE %GT\n]'</pre>  <pre># Print phred-scaled binomial probability from FORMAT/AD tag for all heterozygous genotypes
bcftools query -i'GT=&quot;het&quot;' -f'[%CHROM:%POS %SAMPLE %GT %PBINOM(AD)\n]' file.vcf</pre>  <pre># Print the second value of AC field if bigger than 10. Note the (unfortunate) difference in
# index subscript notation: formatting expressions (-f) uses &quot;{}&quot; while filtering expressions
# (-i) use &quot;[]&quot;. This is for historic reasons and backward-compatibility.
bcftools query -f '%AC{1}\n' -i 'AC[1]&gt;10' file.vcf.gz</pre>  <pre># Print all samples at sites where at least one sample has DP=1 or DP=2. In the second case
# print only samples with DP=1 or DP=2, the difference is in the logical operator used, || vs |.
bcftools query -f '[%SAMPLE %GT %DP\n]' -i 'FMT/DP=1 || FMT/DP=2' file.vcf
bcftools query -f '[%SAMPLE %GT %DP\n]' -i 'FMT/DP=1 |  FMT/DP=2' file.vcf</pre>  <pre># Refer to ID column vs INFO/ID tag vs FORMAT/ID tag
bcftools query -f 'columnID=%ID   infoID=%INFO/ID  [fmtID=%ID ]  [columnID=%/ID]'</pre> <h3>bcftools reheader [<i>OPTIONS</i>] <i>file.vcf.gz</i></h3>
<p>Modify header of VCF/BCF files, change sample names.</p>
<p><b>-f, --fai</b> <i>FILE</i></p>
<p>add to the header contig names and their lengths from the provided fasta index file (.fai). Lengths of existing contig lines will be updated and contig lines not present in the fai file will be removed</p>
<p><b>-h, --header</b> <i>FILE</i></p>
<p>new VCF header</p>
<p><b>-o, --output</b> <i>FILE</i></p>
<p>see <b>Common Options</b></p>
<p><b>-s, --samples</b> <i>FILE</i></p>
<p>new sample names, one name per line, in the same order as they appear in the VCF file. Alternatively, only samples which need to be renamed can be listed as &quot;old_name new_name\n&quot; pairs separated by whitespaces, each on a separate line. If a sample name contains spaces, the spaces can be escaped using the backslash character, for example &quot;Not\ a\ good\ sample\ name&quot;.</p>
<p><b>-T, --temp-prefix</b> <i>PATH</i></p>
<p>this option is ignored, but left for compatibility with earlier versions of bcftools.</p>
<p><b>--threads</b> <i>INT</i></p>
<p>see <b>Common Options</b></p>
<p><b>-v, --verbosity</b> <i>INT</i></p>
<p>see <b>Common Options</b></p> <h3>bcftools roh [<i>OPTIONS</i>] <i>file.vcf.gz</i></h3>
<p>A program for detecting runs of homo/autozygosity. Only bi-allelic sites are considered. The results can be visualized in HTML/JavaScript using the <b>roh-viz</b> script.</p> <h3>The HMM model:</h3> <pre>Notation:
  D  = Data, AZ = autozygosity, HW = Hardy-Weinberg (non-autozygosity),
  f  = non-ref allele frequency
Emission probabilities:
  oAZ = P_i(D|AZ) = (1-f)*P(D|RR) + f*P(D|AA)
  oHW = P_i(D|HW) = (1-f)^2 * P(D|RR) + f^2 * P(D|AA) + 2*f*(1-f)*P(D|RA)
Transition probabilities:
  tAZ = P(AZ|HW)  .. from HW to AZ, the -a parameter
  tHW = P(HW|AZ)  .. from AZ to HW, the -H parameter
  ci  = P_i(C)  .. probability of cross-over at site i, from genetic map
  AZi = P_i(AZ) .. probability of site i being AZ/non-AZ, scaled so that AZi+HWi = 1
  HWi = P_i(HW)
  P_{i+1}(AZ) = oAZ * max[(1 - tAZ * ci) * AZ{i-1} , tAZ * ci * (1-AZ{i-1})]
  P_{i+1}(HW) = oHW * max[(1 - tHW * ci) * (1-AZ{i-1}) , tHW * ci * AZ{i-1}]</pre> <h3>General Options:</h3>
<p><b>--AF-dflt</b> <i>FLOAT</i></p>
<p>in case allele frequency is not known, use the <i>FLOAT</i>. By default, sites where allele frequency cannot be determined, or is 0, are skipped.</p>
<p><b>--AF-tag</b> <i>TAG</i></p>
<p>use the specified INFO tag <i>TAG</i> as an allele frequency estimate instead of the default AC and AN tags. Sites which do not have <i>TAG</i> will be skipped.</p>
<p><b>--AF-file</b> <i>FILE</i></p>
<p>Read allele frequencies from a tab-delimited file containing the columns: CHROM\tPOS\tREF,ALT\tAF. The file can be compressed with <b>bgzip</b> and indexed with tabix -s1 -b2 -e2. Sites which are not present in the <i>FILE</i> or have different reference or alternate allele will be skipped. Note that such a file can be easily created from a VCF using:</p>
 <pre>    bcftools query -f'%CHROM\t%POS\t%REF,%ALT\t%INFO/TAG\n' file.vcf | bgzip -c &gt; freqs.tab.gz</pre> <p><b>-b, --buffer-size</b> <i>INT</i>[,<i>INT</i>]</p>
<p>when the entire many-sample file cannot fit into memory, a sliding buffer approach can be used. The first value is the number of sites to keep in memory. If negative, it is interpreted as the maximum memory to use, in MB. The second, optional, value sets the number of overlapping sites. The default overlap is set to roughly 1% of the buffer size.</p>
<p><b>-e, --estimate-AF</b> <i>FILE</i></p>
<p>estimate the allele frequency by recalculating INFO/AC and INFO/AN on the fly, using the specified <i>TAG</i> which can be either FORMAT/GT (&quot;GT&quot;) or FORMAT/PL (&quot;PL&quot;). If <i>TAG</i> is not given, &quot;GT&quot; is assumed. Either all samples (&quot;-&quot;) or samples listed in <i>FILE</i> will be included. For example, use &quot;PL,-&quot; to estimate AF from FORMAT/PL of all samples. If neither <b>-e</b> nor the other <b>--AF-...</b> options are given, the allele frequency is estimated from AC and AN counts which are already present in the INFO field.</p>
<p><b>--exclude</b> <i>EXPRESSION</i></p>
<p>exclude sites for which <i>EXPRESSION</i> is true. For valid expressions see <b>EXPRESSIONS</b>.</p>
<p><b>-G, --GTs-only</b> <i>FLOAT</i></p>
<p>use genotypes (FORMAT/GT fields) ignoring genotype likelihoods (FORMAT/PL), setting PL of unseen genotypes to <i>FLOAT</i>. Safe value to use is 30 to account for GT errors.</p>
<p><b>--include</b> <i>EXPRESSION</i></p>
<p>include only sites for which <i>EXPRESSION</i> is true. For valid expressions see <b>EXPRESSIONS</b>.</p>
<p><b>-I, --skip-indels</b></p>
<p>skip indels as their genotypes are usually enriched for errors</p>
<p><b>-m, --genetic-map</b> <i>FILE</i></p>
<p>genetic map in the format required also by IMPUTE2. Only the first and third column are used (position and Genetic_Map(cM)). The <i>FILE</i> can be a single file or a file mask, where string &quot;{CHROM}&quot; is replaced with chromosome name.</p>
<p><b>-M, --rec-rate</b> <i>FLOAT</i></p>
<p>constant recombination rate per bp. In combination with <b>--genetic-map</b>, the <b>--rec-rate</b> parameter is interpreted differently, as <i>FLOAT</i>-fold increase of transition probabilities, which allows the model to become more sensitive yet still account for recombination hotspots. Note that also the range of the values is therefore different in both cases: normally the parameter will be in the range (1e-3,1e-9) but with <b>--genetic-map</b> it will be in the range (10,1000).</p>
<p><b>-o, --output</b> <i>FILE</i></p>
<p>Write output to the <i>FILE</i>, by default the output is printed on stdout</p>
<p><b>-O, --output-type</b> <i>s</i>|<i>r</i>[<i>z</i>]</p>
<p>Generate per-site output (<i>s</i>) or per-region output (<i>r</i>). By default both types are printed and the output is uncompressed. Add <i>z</i> for a compressed output.</p>
 <pre>    # Output fields:
    RG = predicted homo/autozygous regions
        - Sample
        - Chromosome
        - Start
        - End
        - Length (bp)
        - Number of markers
        - Quality .. average phred score in the region from the forward-backward algorithm
    ST = per-site output showing:
        - Sample
        - Chromosome
        - Position
        - State .. predicted state from the Viterbi algorithm, 0 for normal (HW, Hardy-Weinberg) or 1 for autozygous (AZ)
        - Quality .. quality score from the forward-backward algorithm</pre> <p><b>-r, --regions</b> <i>chr</i>|<i>chr:pos</i>|<i>chr:from-to</i>|<i>chr:from-</i>[,...]</p>
<p>see <b>Common Options</b></p>
<p><b>-R, --regions-file</b> <i>file</i></p>
<p>see <b>Common Options</b></p>
<p><b>--regions-overlap</b> <i>0</i>|<i>1</i>|<i>2</i></p>
<p>see <b>Common Options</b></p>
<p><b>-s, --samples</b> <i>LIST</i></p>
<p>see <b>Common Options</b></p>
<p><b>-S, --samples-file</b> <i>FILE</i></p>
<p>see <b>Common Options</b></p>
<p><b>-t, --targets</b> <i>chr</i>|<i>chr:pos</i>|<i>chr:from-to</i>|<i>chr:from-</i>[,...]</p>
<p>see <b>Common Options</b></p>
<p><b>-T, --targets-file</b> <i>file</i></p>
<p>see <b>Common Options</b></p>
<p><b>--targets-overlap</b> <i>0</i>|<i>1</i>|<i>2</i></p>
<p>see <b>Common Options</b></p>
<p><b>-v, --verbosity</b> <i>INT</i></p>
<p>see <b>Common Options</b></p> <h3>HMM Options:</h3>
<p><b>-a, --hw-to-az</b> <i>FLOAT</i></p>
<p>P(AZ|HW) transition probability from AZ (autozygous) to HW (Hardy-Weinberg) state</p>
<p><b>-H, --az-to-hw</b> <i>FLOAT</i></p>
<p>P(HW|AZ) transition probability from HW to AZ state</p>
<p><b>-V, --viterbi-training</b> <i>FLOAT</i></p>
<p>estimate HMM parameters using Baum-Welch algorithm, using the convergence threshold <i>FLOAT</i>, e.g. 1e-10 (experimental)</p> <h3>bcftools sort [<i>OPTIONS</i>] file.bcf</h3>
<p><b>-m, --max-mem</b> <i>FLOAT</i>[<i>kMG</i>]</p>
<p>Maximum memory to use. Approximate, affects the number of temporary files written to the disk. Note that if the command fails at this step because of too many open files, your system limit on the number of open files (&quot;ulimit&quot;) may need to be increased.</p>
<p><b>-o, --output</b> <i>FILE</i></p>
<p>see <b>Common Options</b></p>
<p><b>-O, --output-type</b> <i>b</i>|<i>u</i>|<i>z</i>|<i>v</i>[0-9]</p>
<p>see <b>Common Options</b></p>
<p><b>-T, --temp-dir</b> <i>DIR</i></p>
<p>Use this directory to store temporary files. If the last six characters of the string DIR are XXXXXX, then these are replaced with a string that makes the directory name unique.</p>
<p><b>-v, --verbosity</b> <i>INT</i></p>
<p>see <b>Common Options</b></p>
<p><b>-W</b>[<i>FMT</i>]<b>, -W</b>[=<i>FMT</i>]<b>, --write-index</b>[=<i>FMT</i>]</p>
<p>Automatically index the output file. <i>FMT</i> is optional and can be one of &quot;tbi&quot; or &quot;csi&quot; depending on output file format.</p> <h3>bcftools stats [<i>OPTIONS</i>] <i>A.vcf.gz</i> [<i>B.vcf.gz</i>]</h3>
<p>Parses VCF or BCF and produces text file stats which is suitable for machine processing and can be plotted using <b>plot-vcfstats</b>. When two files are given, the program generates separate stats for intersection and the complements. By default only sites are compared, <b>-s</b>/<b>-S</b> must given to include also sample columns. When one VCF file is specified on the command line, then stats by non-reference allele frequency, depth distribution, stats by quality and per-sample counts, singleton stats, etc. are printed. When two VCF files are given, then stats such as concordance (Genotype concordance by non-reference allele frequency, Genotype concordance by sample, Non-Reference Discordance) and correlation are also printed. Per-site discordance (PSD) is also printed in <b>--verbose</b> mode.</p>
<p><b>--af-bins</b> <i>LIST</i>|<i>FILE</i></p>
<p>comma separated list of allele frequency bins (e.g. 0.1,0.5,1) or a file listing the allele frequency bins one per line (e.g. 0.1\n0.5\n1)</p>
<p><b>--af-tag</b> <i>TAG</i></p>
<p>allele frequency INFO tag to use for binning. By default the allele frequency is estimated from AC/AN, if available, or directly from the genotypes (GT) if not.</p>
<p><b>-1, --1st-allele-only</b></p>
<p>consider only the 1st alternate allele at multiallelic sites</p>
<p><b>-c, --collapse</b> <i>snps</i>|<i>indels</i>|<i>both</i>|<i>all</i>|<i>some</i>|<i>none</i></p>
<p>see <b>Common Options</b></p>
<p><b>-d, --depth</b> <i>INT</i>,<i>INT</i>,<i>INT</i></p>
<p>ranges of depth distribution: min, max, and size of the bin</p>
<p><b>--debug</b></p>
<p>produce verbose per-site and per-sample output</p>
<p><b>-e, --exclude</b> <i>EXPRESSION</i></p>
<p>exclude sites for which <i>EXPRESSION</i> is true. For valid expressions see <b>EXPRESSIONS</b>.</p>
<p><b>-E, --exons</b> <i>file.gz</i></p>
<p>tab-delimited file with exons for indel frameshifts statistics. The columns of the file are CHR, FROM, TO, with 1-based, inclusive, positions. The file is BGZF-compressed and indexed with tabix</p>
 <pre>    tabix -s1 -b2 -e3 file.gz</pre> <p><b>-f, --apply-filters</b> <i>LIST</i></p>
<p>see <b>Common Options</b></p>
<p><b>-F, --fasta-ref</b> <i>ref.fa</i></p>
<p>faidx indexed reference sequence file to determine INDEL context</p>
<p><b>-i, --include</b> <i>EXPRESSION</i></p>
<p>include only sites for which <i>EXPRESSION</i> is true. For valid expressions see <b>EXPRESSIONS</b>.</p>
<p><b>-I, --split-by-ID</b></p>
<p>collect stats separately for sites which have the ID column set (&quot;known sites&quot;) or which do not have the ID column set (&quot;novel sites&quot;).</p>
<p><b>-r, --regions</b> <i>chr</i>|<i>chr:pos</i>|<i>chr:from-to</i>|<i>chr:from-</i>[,...]</p>
<p>see <b>Common Options</b></p>
<p><b>-R, --regions-file</b> <i>file</i></p>
<p>see <b>Common Options</b></p>
<p><b>--regions-overlap</b> <i>0</i>|<i>1</i>|<i>2</i></p>
<p>see <b>Common Options</b></p>
<p><b>-s, --samples</b> <i>LIST</i></p>
<p>see <b>Common Options</b></p>
<p><b>-S, --samples-file</b> <i>FILE</i></p>
<p>see <b>Common Options</b></p>
<p><b>-t, --targets</b> <i>chr</i>|<i>chr:pos</i>|<i>chr:from-to</i>|<i>chr:from-</i>[,...]</p>
<p>see <b>Common Options</b></p>
<p><b>-T, --targets-file</b> <i>file</i></p>
<p>see <b>Common Options</b></p>
<p><b>--targets-overlap</b> <i>0</i>|<i>1</i>|<i>2</i></p>
<p>see <b>Common Options</b></p>
<p><b>-u, --user-tstv</b> <i>&lt;TAG[:min:max:n]&gt;</i></p>
<p>collect Ts/Tv stats for any tag using the given binning [0:1:100]</p>
<p><b>-v, --verbosity</b> <i>INT</i></p>
<p>see <b>Common Options</b></p> <h3>bcftools view [<i>OPTIONS</i>] <i>file.vcf.gz</i> [<i>REGION</i> [...]]</h3>
<p>View, subset and filter VCF or BCF files by position and filtering expression. Convert between VCF and BCF. Former <b>bcftools subset</b>.</p> <h3>Output options</h3>
<p><b>-G, --drop-genotypes</b></p>
<p>drop individual genotype information (after subsetting if <b>-s</b> option is set)</p>
<p><b>-h, --header-only</b></p>
<p>output the VCF header only (see also <b>bcftools head</b>)</p>
<p><b>-H, --no-header</b></p>
<p>suppress the header in VCF output</p>
<p><b>--with-header</b></p>
<p>output both VCF header and records (this is the default, but the option is useful for explicitness or to reset the effects of <b>-h</b> or <b>-H</b>)</p>
<p><b>-l, --compression-level</b> [<i>0-9</i>]</p>
<p>compression level. 0 stands for uncompressed, 1 for best speed and 9 for best compression.</p>
<p><b>--no-version</b></p>
<p>see <b>Common Options</b></p>
<p><b>-O, --output-type</b> <i>b</i>|<i>u</i>|<i>z</i>|<i>v</i>[0-9]</p>
<p>see <b>Common Options</b></p>
<p><b>-o, --output</b> <i>FILE</i>: output file name. If not present, the default is to print to standard output (stdout).</p>
<p><b>-r, --regions</b> <i>chr</i>|<i>chr:pos</i>|<i>chr:from-to</i>|<i>chr:from-</i>[,...]</p>
<p>see <b>Common Options</b></p>
<p><b>-R, --regions-file</b> <i>file</i></p>
<p>see <b>Common Options</b></p>
<p><b>--regions-overlap</b> <i>0</i>|<i>1</i>|<i>2</i></p>
<p>see <b>Common Options</b></p>
<p><b>-t, --targets</b> <i>chr</i>|<i>chr:pos</i>|<i>chr:from-to</i>|<i>chr:from-</i>[,...]</p>
<p>see <b>Common Options</b></p>
<p><b>-T, --targets-file</b> <i>file</i></p>
<p>see <b>Common Options</b></p>
<p><b>--targets-overlap</b> <i>0</i>|<i>1</i>|<i>2</i></p>
<p>see <b>Common Options</b></p>
<p><b>--threads</b> <i>INT</i></p>
<p>see <b>Common Options</b></p>
<p><b>--verbosity</b> <i>INT</i></p>
<p>see <b>Common Options</b></p>
<p><b>-W</b>[<i>FMT</i>]<b>, -W</b>[=<i>FMT</i>]<b>, --write-index</b>[=<i>FMT</i>]</p>
<p>Automatically index the output file. <i>FMT</i> is optional and can be one of &quot;tbi&quot; or &quot;csi&quot; depending on output file format.</p> <h3>Subset options:</h3>
<p><b>-A, --trim-unseen-alleles</b></p>
<p>remove the unseen allele <i>&lt;*&gt;</i> or <i>&lt;NON_REF&gt;</i> at variant sites when the option is given once (-A) or at all sites when the options is given twice (<i>-AA</i>).</p>
<p><b>-a, --trim-alt-alleles</b></p>
<p>remove alleles not seen in the genotype fields from the ALT column. Note that if no alternate allele remains after trimming, the record itself is not removed but ALT is set to &quot;.&quot;. If the option <b>-s</b> or <b>-S</b> is given, removes alleles not seen in the subset. INFO and FORMAT tags declared as Type=A, G or R will be trimmed as well.</p>
<p><b>--force-samples</b></p>
<p>only warn about unknown subset samples</p>
<p><b>-I, --no-update</b></p>
<p>do not (re)calculate INFO fields for the subset (currently INFO/AC and INFO/AN)</p>
<p><b>-s, --samples</b> <i>LIST</i></p>
<p>see <b>Common Options</b>. Note that it is possible to create multiple subsets simultaneously using the <b>split</b> plugin.</p>
<p><b>-S, --samples-file</b> <i>FILE</i></p>
<p>see <b>Common Options</b>. Note that it is possible to create multiple subsets simultaneously using the <b>split</b> plugin.</p> <h3>Filter options:</h3>
<p>Note that filter options below dealing with counting the number of alleles will, for speed, first check for the values of AC and AN in the INFO column to avoid parsing all the genotype (FORMAT/GT) fields in the VCF. This means that filters like <i>--uncalled</i>, --exclude-uncalled', or <i>--min-af 0.1</i> will be calculated from INFO/AC and INFO/AN when available or FORMAT/GT otherwise. However, it will not attempt to use any other existing field, like INFO/AF for example. For that, use <i>--exclude AF&lt;0.1</i> instead.</p>
<p>Also note that one must be careful when sample subsetting and filtering is performed in a single command because the order of internal operations can influence the result. For example, the <b>-i/-e</b> filtering is performed before sample removal, but the <b>-P</b> filtering is performed after, and some are inherently ambiguous, for example allele counts can be taken from the INFO column when present but calculated on the fly when absent. Therefore it is strongly recommended to spell out the required order explicitly by separating such commands into two steps. (Make sure to use the <b>-O u</b> option when piping!)</p>
<p><b>-c, --min-ac</b> <i>INT</i>[<i>:nref</i>|<i>:alt1</i>|<i>:minor</i>|<i>:major</i>|:'nonmajor']</p>
<p>minimum allele count (INFO/AC) of sites to be printed. Specifying the type of allele is optional and can be set to non-reference (<i>nref</i>, the default), 1st alternate (<i>alt1</i>), the least frequent (<i>minor</i>), the most frequent (<i>major</i>) or sum of all but the most frequent (<i>nonmajor</i>) alleles.</p>
<p><b>-C, --max-ac</b> <i>INT</i>[<i>:nref</i>|<i>:alt1</i>|<i>:minor</i>|:'major'|:'nonmajor']</p>
<p>maximum allele count (INFO/AC) of sites to be printed. Specifying the type of allele is optional and can be set to non-reference (<i>nref</i>, the default), 1st alternate (<i>alt1</i>), the least frequent (<i>minor</i>), the most frequent (<i>major</i>) or sum of all but the most frequent (<i>nonmajor</i>) alleles.</p>
<p><b>-e, --exclude</b> <i>EXPRESSION</i></p>
<p>exclude sites for which <i>EXPRESSION</i> is true. For valid expressions see <b>EXPRESSIONS</b>.</p>
<p><b>-f, --apply-filters</b> <i>LIST</i></p>
<p>see <b>Common Options</b></p>
<p><b>-g, --genotype</b> [^][<i>hom</i>|<i>het</i>|<i>miss</i>]</p>
<p>include only sites with one or more homozygous (<i>hom</i>), heterozygous (<i>het</i>) or missing (<i>miss</i>) genotypes. When prefixed with <i>^</i>, the logic is reversed; thus <i>^het</i> excludes sites with heterozygous genotypes.</p>
<p><b>-i, --include</b> <i>EXPRESSION</i></p>
<p>include sites for which <i>EXPRESSION</i> is true. For valid expressions see <b>EXPRESSIONS</b>.</p>
<p><b>-k, --known</b></p>
<p>print known sites only (ID column is not &quot;.&quot;)</p>
<p><b>-m, --min-alleles</b> <i>INT</i></p>
<p>print sites with at least <i>INT</i> alleles listed in REF and ALT columns</p>
<p><b>-M, --max-alleles</b> <i>INT</i></p>
<p>print sites with at most <i>INT</i> alleles listed in REF and ALT columns. Use <b>-m2 -M2 -v snps</b> to only view biallelic SNPs.</p>
<p><b>-n, --novel</b></p>
<p>print novel sites only (ID column is &quot;.&quot;)</p>
<p><b>-p, --phased</b></p>
<p>print sites where all samples are phased. Haploid genotypes are considered phased. Missing genotypes considered unphased unless the phased bit is set.</p>
<p><b>-P, --exclude-phased</b></p>
<p>exclude sites where all samples are phased</p>
<p><b>-q, --min-af</b> <i>FLOAT</i>[<i>:nref</i>|<i>:alt1</i>|<i>:minor</i>|<i>:major</i>|<i>:nonmajor</i>]</p>
<p>minimum allele frequency (INFO/AC / INFO/AN) of sites to be printed. Specifying the type of allele is optional and can be set to non-reference (<i>nref</i>, the default), 1st alternate (<i>alt1</i>), the least frequent (<i>minor</i>), the most frequent (<i>major</i>) or sum of all but the most frequent (<i>nonmajor</i>) alleles.</p>
<p><b>-Q, --max-af</b> <i>FLOAT</i>[<i>:nref</i>|<i>:alt1</i>|<i>:minor</i>|<i>:major</i>|<i>:nonmajor</i>]</p>
<p>maximum allele frequency (INFO/AC / INFO/AN) of sites to be printed. Specifying the type of allele is optional and can be set to non-reference (<i>nref</i>, the default), 1st alternate (<i>alt1</i>), the least frequent (<i>minor</i>), the most frequent (<i>major</i>) or sum of all but the most frequent (<i>nonmajor</i>) alleles.</p>
<p><b>-u, --uncalled</b></p>
<p>print sites without a called genotype, i.e. print sites with all genotypes missing. Note that the missingness is determined from INFO/AN and AC tags when available to avoid parsing sample fields.</p>
<p><b>-U, --exclude-uncalled</b></p>
<p>exclude sites without a called genotype, i.e. print sites with at least one non-missing genotype. Note that the missingness is determined from INFO/AN and AC tags when available to avoid parsing sample fields.</p>
<p><b>-v, --types</b> <i>snps</i>|<i>indels</i>|<i>mnps</i>|<i>other</i></p>
<p>comma-separated list of variant types to select. Site is selected if any of the ALT alleles is of the type requested. Types are determined by comparing the REF and ALT alleles in the VCF record not INFO tags like INFO/INDEL or INFO/VT. Use <b>--include</b> to select based on INFO tags.</p>
<p><b>-V, --exclude-types</b> <i>snps</i>|<i>indels</i>|<i>mnps</i>|<i>ref</i>|<i>bnd</i>|<i>other</i></p>
<p>comma-separated list of variant types to exclude. Site is excluded if any of the ALT alleles is of the type requested. Types are determined by comparing the REF and ALT alleles in the VCF record not INFO tags like INFO/INDEL or INFO/VT. Use <b>--exclude</b> to exclude based on INFO tags.</p>
<p><b>-x, --private</b></p>
<p>print sites where only the subset samples carry an non-reference allele. Requires <b>--samples</b> or <b>--samples-file</b>.</p>
<p><b>-X, --exclude-private</b></p>
<p>exclude sites where only the subset samples carry an non-reference allele</p> <h3>bcftools help [<i>COMMAND</i>] | bcftools --help [<i>COMMAND</i>]</h3>
<p>Display a brief usage message listing the bcftools commands available. If the name of a command is also given, e.g., bcftools help view, the detailed usage message for that particular command is displayed.</p> <h3>bcftools [<i>--version</i>|<i>-v</i>]</h3>
<p>Display the version numbers and copyright information for bcftools and the important libraries used by bcftools.</p> <h3>bcftools [<i>--version-only</i>]</h3>
<p>Display the full bcftools version number in a machine-readable format.</p> <h2>SCRIPTS</h2> <h3>gff2gff</h3>
<p>Attempts to fix a GFF file to be correctly parsed by <b>csq</b>.</p>
 <pre>zcat in.gff.gz | gff2gff | gzip -c &gt; out.gff.gz</pre> <h3>plot-vcfstats [<i>OPTIONS</i>] <i>file.vchk</i> [...]</h3>
<p>Script for processing output of <b>bcftools stats</b>. It can merge results from multiple outputs (useful when running the stats for each chromosome separately), plots graphs and creates a PDF presentation.</p>
<p><b>-m, --merge</b></p>
<p>Merge vcfstats files to STDOUT, skip plotting.</p>
<p><b>-p, --prefix</b> <i>DIR</i></p>
<p>The output directory. This directory will be created if it does not exist.</p>
<p><b>-P, --no-PDF</b></p>
<p>Skip the PDF creation step.</p>
<p><b>-r, --rasterize</b></p>
<p>Rasterize PDF images for faster rendering. This is the default and the opposite of <b>-v, --vectors</b>.</p>
<p><b>-s, --sample-names</b></p>
<p>Use sample names for xticks rather than numeric IDs.</p>
<p><b>-t, --title</b> <i>STRING</i></p>
<p>Identify files by these titles in plots. The option can be given multiple times, for each ID in the <b>bcftools stats</b> output. If not present, the script will use abbreviated source file names for the titles.</p>
<p><b>-v, --vectors</b></p>
<p>Generate vector graphics for PDF images, the opposite of <b>-r, --rasterize</b>.</p>
<p><b>-T, --main-title</b> <i>STRING</i></p>
<p>Main title for the PDF.</p>
<p><b>Example:</b></p>
 <pre># Generate the stats
bcftools stats -s - &gt; file.vchk</pre>  <pre># Plot the stats
plot-vcfstats -p outdir file.vchk</pre>  <pre># The final looks can be customized by editing the generated
# 'outdir/plot.py' script and re-running manually
cd outdir &amp;&amp; python plot.py &amp;&amp; pdflatex summary.tex</pre> <h3>roh-viz [<i>OPTIONS</i>]</h3>
<p>Script for visualizing the output of <b>bcftools roh</b>. It creates a HTML/JavaScript document which can be interactively viewed in your favorite web browser.</p>
<p><b>-i, --RoH-file</b> <i>FILE</i></p>
<p>Output of bcftools/roh</p>
<p><b>-l, --min-length</b> <i>NUM</i></p>
<p>Mimimum length of ROH [1e6]</p>
<p><b>-o, --output</b> <i>FILE</i></p>
<p>HTML output file</p>
<p><b>-r, --regions</b> <i>LIST</i></p>
<p>List of chromosomes/regions</p>
<p><b>-s, --samples</b> <i>LIST</i></p>
<p>List of samples to show</p>
<p><b>-v, --VCF-file</b> <i>FILE</i></p>
<p>VCF file to determine homozygosity rate</p>
<p><b>-h, -?, --help</b> This help message</p>
<p><b>Example:</b></p>
 <pre># Find RoH regions
bcftools roh --AF-dflt 0.5 -G 30 -Or -o roh.txt file.bcf</pre>  <pre># Create HTML/JavaScript visualization
roh-viz -r roh.txt -v file.bcf -o output.html</pre> <h2>FILTERING EXPRESSIONS</h2>
<p>These filtering expressions are accepted by most of the commands.</p>
<p><b>Valid expressions may contain:</b></p>

<p>•numerical constants, string constants, file names (indicated by the prefix <i>@</i>)</p> <pre>1, 1.0, 1e-4
&quot;String&quot;
@file_name</pre> 
<p>•arithmetic operators (addition, multiplication, subtraction, division, modulo)</p> <pre>+, *, -, /, %</pre> 
<p>•comparison operators</p> <pre>== (same as =), &gt;, &gt;=, &lt;=, &lt;, !=</pre> 
<p>•regex operators &quot;\~&quot; and its negation &quot;!~&quot;. The expressions are case sensitive unless &quot;/i&quot; is added.</p> <pre>INFO/HAYSTACK ~ &quot;needle&quot;
INFO/HAYSTACK ~ &quot;NEEDless/i&quot;</pre> 
<p>•parentheses</p> <pre>(, )</pre> 
<p>•logical operators. See also the examples below and the <i>filtering tutorial</i> &lt;http://samtools.github.io/bcftools/howtos/filtering.html&gt; about the distinction between &quot;&amp;&amp;&quot; vs &quot;&amp;&quot; and &quot;||&quot; vs &quot;|&quot;.</p> <pre>&amp;&amp;,  &amp;, ||,  |</pre> 
<p>•INFO tags, FORMAT tags, column names</p> <pre>INFO/DP or DP
FORMAT/DV, FMT/DV, or DV
FILTER, QUAL, ID, CHROM, POS, REF, ALT[0]</pre> 
<p>•the FILTER column can be queried as follows:</p> <pre>FILTER=&quot;PASS&quot;
FILTER=&quot;.&quot;
FILTER=&quot;A&quot;          .. exact match, for example &quot;A;B&quot; does not pass
FILTER=&quot;A;B&quot;        .. exact match, &quot;A;B&quot; and &quot;B;A&quot; pass, everything else fails
FILTER!=&quot;A&quot;         .. exact match, for example &quot;A;B&quot; does pass
FILTER~&quot;A&quot;          .. subset match, for example both &quot;A&quot; and &quot;A;B&quot; pass
FILTER~&quot;A;B&quot;        .. subset match, pass only if both &quot;A&quot; and &quot;B&quot; are present
FILTER!~&quot;A&quot;         .. complement match, for example both &quot;A&quot; and &quot;A;B&quot; fail
FILTER!~&quot;A;B&quot;       .. complement match, fail if both &quot;A&quot; and &quot;B&quot; are present</pre> 
<p>•1 (or 0) to test the presence (or absence) of a flag</p> <pre>FlagA=1 &amp;&amp; FlagB=0</pre> 
<p>•&quot;.&quot; to test missing values</p> <pre>DP=&quot;.&quot;, DP!=&quot;.&quot;, ALT=&quot;.&quot;</pre> 
<p>•missing genotypes can be matched regardless of phase and ploidy (&quot;.|.&quot;, &quot;./.&quot;, &quot;.&quot;, &quot;0|.&quot;) using these expressions</p> <pre>GT=&quot;mis&quot;, GT~&quot;\.&quot;, GT!~&quot;\.&quot;</pre> 
<p>•missing genotypes can be matched including the phase and ploidy (&quot;.|.&quot;, &quot;./.&quot;, &quot;.&quot;) using these expressions</p> <pre>GT=&quot;.|.&quot;, GT=&quot;./.&quot;, GT=&quot;.&quot;</pre> 
<p>•sample genotype: reference (haploid or diploid), alternate (hom or het, haploid or diploid), missing genotype, homozygous, heterozygous, haploid, ref-ref hom, alt-alt hom, ref-alt het, alt-alt het, haploid ref, haploid alt (case-insensitive)</p> <pre>GT=&quot;ref&quot;
GT=&quot;alt&quot;
GT=&quot;mis&quot;
GT=&quot;hom&quot;
GT=&quot;het&quot;
GT=&quot;hap&quot;
GT=&quot;RR&quot;
GT=&quot;AA&quot;
GT=&quot;RA&quot; or GT=&quot;AR&quot;
GT=&quot;Aa&quot; or GT=&quot;aA&quot;
GT=&quot;R&quot;
GT=&quot;A&quot;</pre> 
<p>•TYPE for variant type in REF,ALT columns (indel,snp,mnp,ref,bnd,other,overlap, see <b>TERMINOLOGY</b>). Use the regex operator &quot;\~&quot; to require at least one allele of the given type or the equal sign &quot;=&quot; to require that all alleles are of the given type. Compare</p> <pre>TYPE=&quot;snp&quot;
TYPE~&quot;snp&quot;
TYPE!=&quot;snp&quot;
TYPE!~&quot;snp&quot;</pre> 
<p>•array subscripts (0-based), &quot;*&quot; for any element, &quot;-&quot; to indicate a range. Note that for querying FORMAT vectors, the colon &quot;:&quot; can be used to select a sample and an element of the vector, as shown in the examples below.</p> <pre>INFO/AF[0] &gt; 0.3             .. first AF value bigger than 0.3
FORMAT/AD[0:0] &gt; 30          .. first AD value of the first sample bigger than 30
FORMAT/AD[0:1]               .. first sample, second AD value
FORMAT/AD[1:0]               .. second sample, first AD value
DP4[*] == 0                  .. any DP4 value
FORMAT/DP[0]   &gt; 30          .. DP of the first sample bigger than 30
FORMAT/DP[1-3] &gt; 10          .. samples 2-4
FORMAT/DP[1-]  &lt; 7           .. all samples but the first
FORMAT/DP[0,2-4] &gt; 20        .. samples 1, 3-5
FORMAT/AD[0:1]               .. first sample, second AD field
FORMAT/AD[0:*], AD[0:] or AD[0] .. first sample, any AD field
FORMAT/AD[*:1] or AD[:1]        .. any sample, second AD field
(DP4[0]+DP4[1])/(DP4[2]+DP4[3]) &gt; 0.3
CSQ[*] ~ &quot;missense_variant.*deleterious&quot;</pre> 
<p>•in addition to array subscripts shown above, it is possible to subscript arrays of Number=R tags by alleles found in FORMAT/GT (starting with version 1.17). For example</p> <pre>FORMAT/AD[GT] &gt; 10        .. require support of more than 10 reads for each allele
FORMAT/AD[0:GT] &gt; 10      .. same as above, but in the first sample
sSUM(FORMAT/AD[GT]) &gt; 20  .. require total sample depth bigger than 20</pre> 
<p>•with many samples it can be more practical to provide a file with sample names, one sample name per line</p> <pre>GT[@samples.txt]=&quot;het&quot; &amp; binom(AD)&lt;0.01</pre> 
<p>•function on FORMAT tags (over samples) and INFO tags (over vector fields): maximum; minimum; arithmetic mean (AVG is synonymous with MEAN); median; standard deviation from mean; sum; string length; absolute value; number of elements:</p> <pre>MAX, MIN, AVG, MEAN, MEDIAN, STDEV, SUM, STRLEN, ABS, COUNT</pre> <p>Note that functions above evaluate to a single value across all samples and are intended to select sites, not samples, even when applied on FORMAT tags. However, when prefixed with SMPL_ (or &quot;s&quot; for brevity, e.g. SMPL_MAX or sMAX), they will evaluate to a vector of per-sample values when applied on FORMAT tags:</p>
 <pre>SMPL_MAX, SMPL_MIN, SMPL_AVG, SMPL_MEAN, SMPL_MEDIAN, SMPL_STDEV, SMPL_SUM,
sMAX, sMIN, sAVG, sMEAN, sMEDIAN, sSTDEV, sSUM</pre> 
<p>•two-tailed binomial and fisher test. Note that for N=0 the test evaluates to a missing value and when FORMAT/GT is used to determine the vector indices, it evaluates to 1 for homozygous genotypes.</p> <pre>binom(FMT/AD)                .. GT can be used to determine the correct index
binom(AD[0],AD[1])           .. or the fields can be given explicitly
phred(binom())               .. the same as binom but phred-scaled</pre>  <pre>fisher(INFO/DP4)
fisher(FORMAT/DP4)
fisher(FMT/ADF,FMT/ADR)              .. GT can be used to determine the correct indices
fisher(FMT/ADF[:0,1],FMT/ADR[:0,1])  .. or the fields can be given explicitly</pre> 
<p>•variables calculated on the fly if not present: number of alternate alleles; number of samples; count of alternate alleles; minor allele count (similar to AC but always picks the allele with frequency smaller than 0.5); frequency of alternate alleles (AF=AC/AN); frequency of minor alleles (MAF=MAC/AN); number of alleles in called genotypes; number of samples with missing genotype; fraction of samples with missing genotype; indel length (deletions negative, insertions positive, balanced substitutions zero)</p> <pre>N_ALT, N_SAMPLES, AC, MAC, AF, MAF, AN, N_MISSING, F_MISSING, ILEN</pre> 
<p>•the number (N_PASS) or fraction (F_PASS) of samples which pass the expression</p> <pre>N_PASS(GQ&gt;90 &amp; GT!=&quot;mis&quot;) &gt; 90
F_PASS(GQ&gt;90 &amp; GT!=&quot;mis&quot;) &gt; 0.9</pre> 
<p>•custom perl filtering. Note that this command is not compiled in by default, see the section <b>Optional Compilation with Perl</b> in the INSTALL file for help and misc/demo-flt.pl for a working example. The demo defined the perl subroutine &quot;severity&quot; which can be invoked from the command line as follows:</p> <pre>perl:path/to/script.pl; perl.severity(INFO/CSQ) &gt; 3</pre> <p><b>Notes:</b></p>

<p>•String comparisons and regular expressions are case-insensitive</p>

<p>•Comma in strings is interpreted as a separator and when multiple values are compared, the OR logic is used. Consequently, the following two expressions are equivalent but not the third:</p> <pre>-i 'TAG=&quot;hello,world&quot;'
-i 'TAG=&quot;hello&quot; || TAG=&quot;world&quot;'
-i 'TAG=&quot;hello&quot; &amp;&amp; TAG=&quot;world&quot;'</pre> 
<p>•Variables and function names are case-insensitive, but not tag names. For example, &quot;qual&quot; can be used instead of &quot;QUAL&quot;, &quot;strlen()&quot; instead of &quot;STRLEN()&quot; , but not &quot;dp&quot; instead of &quot;DP&quot;.</p>

<p>•When querying multiple values, all elements are tested and the OR logic is used on the result. For example, when querying &quot;TAG=1,2,3,4&quot;, it will be evaluated as follows:</p> <pre>-i 'TAG[*]=1'   .. true, the record will be printed
-i 'TAG[*]!=1'  .. true
-e 'TAG[*]=1'   .. false, the record will be discarded
-e 'TAG[*]!=1'  .. false
-i 'TAG[0]=1'   .. true
-i 'TAG[0]!=1'  .. false
-e 'TAG[0]=1'   .. false
-e 'TAG[0]!=1'  .. true</pre> 
<p>•When arithmetic operators are used on vectors A and B, the following logic is used to compute the resulting vector C:</p>
<p>•C_i = A_i + B_i when length(A)==B(A) and sets length(C)=length(A)</p>

<p>•C_i = A_i + B_0 when length(B)=1 and sets length(C)=length(A)</p>

<p>•C_i = A_0 + B_i when length(A)=1 and sets length(C)=length(B)</p>

<p>•throw an error when length(A)!=length(B) AND length(A)!=1 AND length(B)!=1</p> <p><b>Examples:</b></p>
 <pre>MIN(DV)&gt;5       .. selects the whole site, evaluates min across all values and samples</pre>  <pre>SMPL_MIN(DV)&gt;5  .. selects matching samples, evaluates within samples</pre>  <pre>MIN(DV/DP)&gt;0.3</pre>  <pre>MIN(DP)&gt;10 &amp; MIN(DV)&gt;3</pre>  <pre>FMT/DP&gt;10  &amp; FMT/GQ&gt;10 .. both conditions must be satisfied within one sample</pre>  <pre>FMT/DP&gt;10 &amp;&amp; FMT/GQ&gt;10 .. the conditions can be satisfied in different samples</pre>  <pre>QUAL&gt;10 |  FMT/GQ&gt;10   .. true for sites with QUAL&gt;10 or a sample with GQ&gt;10, but selects only samples with GQ&gt;10</pre>  <pre>QUAL&gt;10 || FMT/GQ&gt;10   .. true for sites with QUAL&gt;10 or a sample with GQ&gt;10, plus selects all samples at such sites</pre>  <pre>TYPE=&quot;snp&quot; &amp;&amp; QUAL&gt;=10 &amp;&amp; (DP4[2]+DP4[3] &gt; 2)</pre>  <pre>COUNT(GT=&quot;hom&quot;)=0      .. no homozygous genotypes at the site</pre>  <pre>AVG(GQ)&gt;50             .. average (arithmetic mean) of genotype qualities bigger than 50</pre>  <pre>ID=@file               .. selects lines with ID present in the file</pre>  <pre>ID!=@~/file            .. skip lines with ID present in the ~/file</pre>  <pre>INFO/TAG=@file         .. selects lines with INFO/TAG value present in the file</pre>  <pre>MAF[0]&lt;0.05    .. select rare variants at 5% cutoff</pre>  <pre>POS&gt;=100   .. restrict your range query, e.g. 20:100-200 to strictly sites with POS in that range.</pre> <p><b>Shell expansion:</b></p>
<p>Note that expressions must often be quoted because some characters have special meaning in the shell. An example of expression enclosed in single quotes which cause that the whole expression is passed to the program as intended:</p>
 <pre>bcftools view -i 'ID!=&quot;.&quot; &amp; MAF[0]&lt;0.01'</pre> <p>Please refer to the documentation of your shell for details.</p> <h2>TERMINOLOGY</h2>
<p>The program and the documentation uses the following terminology, multiple terms can be used interchangeably for the same VCF record type</p>
 <pre>REF   ALT
---------
C     .         .. reference allele / non-variant site / ref-only site
C     T         .. SNP or SNV (single-nucleotide polymorphism or variant), used interchangeably
CC    TT        .. MNP (multi-nucleotide polymorphism)
CAAA  C         .. indel, deletion (regardless of length)
C     CAAA      .. indel, insertion (regardless of length)
C     &lt;*&gt;       .. gVCF block, the allele &lt;*&gt; is a placeholder for alternate allele possibly missed because of low coverage
C     &lt;NON_REF&gt; .. synonymous to &lt;*&gt;
C     *         .. overlapping deletion
C     &lt;INS&gt;     .. symbolic allele, known also as 'other [than above]'</pre> <h2>PERFORMANCE</h2>
<p>HTSlib was designed with BCF format in mind. When parsing VCF files, all records are internally converted into BCF representation. Simple operations, like removing a single column from a VCF file, can be therefore done much faster with standard UNIX commands, such as <b>awk</b> or <b>cut</b>. Therefore it is recommended to use BCF as input/output format whenever possible to avoid large overhead of the VCF → BCF → VCF conversion.</p> <h2>BUGS</h2>
<p>Please report any bugs you encounter on the github website: <i></i> &lt;http://github.com/samtools/bcftools&gt;</p> <h2>AUTHORS</h2>
<p>Heng Li from the Sanger Institute wrote the original C version of htslib, samtools and bcftools. Bob Handsaker from the Broad Institute implemented the BGZF library. Petr Danecek is maintaining and further developing bcftools, together with the rest of the <i>samtools team</i> &lt;https://www.sanger.ac.uk/tool/samtools-bcftools-htslib&gt;. Many other people contributed to the program and to the file format specifications, both directly and indirectly by providing patches, testing and reporting bugs. We thank them all.</p> <h2>RESOURCES</h2>
<p>BCFtools GitHub website: <i></i> &lt;http://github.com/samtools/bcftools&gt;</p>
<p>Samtools GitHub website: <i></i> &lt;http://github.com/samtools/samtools&gt;</p>
<p>HTSlib GitHub website: <i></i> &lt;http://github.com/samtools/htslib&gt;</p>
<p>File format specifications: <i></i> &lt;http://samtools.github.io/hts-specs&gt;</p>
<p>BCFtools documentation: <i></i> &lt;http://samtools.github.io/bcftools&gt;</p>
<p>BCFtools wiki page: <i></i> &lt;https://github.com/samtools/bcftools/wiki&gt;</p> <h2>COPYING</h2>
<p>The MIT/Expat License or GPL License, see the LICENSE document for details. Copyright (c) Genome Research Ltd.</p>

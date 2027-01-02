---
title: "macs3_callpeak(1)"
name: "macs3_callpeak"
section: "1"
letter: "m"
url: "/docs/linux/man/1-macs3_callpeak/"
description: "mac3_callpeak – Model-based Analysis for ChIP-Sequencing"
---

<p>mac3_callpeak – Model-based Analysis for ChIP-Sequencing</p> <h2>DESCRIPTION</h2>
<p>usage: macs3 callpeak [-h] <b>-t</b> TFILE [TFILE ...] [-c [CFILE ...]]</p>
<dl> 
<dt>[-f {AUTO,BAM,SAM,BED,ELAND,ELANDMULTI,ELANDEXPORT,BOWTIE,BAMPE,BEDPE,FRAG}]</dt> 
<dd>[-g GSIZE] [-s TSIZE] [--keep-dup KEEPDUPLICATES] [--barcodes BARCODEFILE] [--max-count MAXCOUNT] [--outdir OUTDIR] [-n NAME] [-B] [--verbose VERBOSE] [--trackline] [--SPMR] [--nomodel] [--shift SHIFT] [--extsize EXTSIZE] [--bw BW] [--d-min D_MIN] [-m MFOLD MFOLD] [--fix-bimodal] [-q QVALUE | <b>-p</b> PVALUE] [--scale-to {large,small}] [--down-sample] [--seed SEED] [--tempdir TEMPDIR] [--nolambda] [--slocal SMALLLOCAL] [--llocal LARGELOCAL] [--max-gap MAXGAP] [--min-length MINLEN] [--broad] [--broad-cutoff BROADCUTOFF] [--cutoff-analysis] [--call-summits] [--fe-cutoff FECUTOFF] [--to-large] [--ratio RATIO] [--buffer-size BUFFER_SIZE]</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl> <h3>Input files arguments:</h3>
<dl> 
<dt><b>-t</b>, <b>--treatment</b> TFILE [TFILE ...]</dt> 
<dd>ChIP-seq treatment file. If multiple files are given as '-t A B C', then they will all be read and pooled together. REQUIRED.</dd> 
<dt><b>-c</b>, <b>--control</b> [CFILE ...]</dt> 
<dd>Control file. If multiple files are given as '-c A B C', they will be pooled to estimate ChIP-seq background noise.</dd> 
<dt><b>-f</b>, <b>--format</b> {AUTO,BAM,SAM,BED,ELAND,ELANDMULTI,ELANDEXPORT,BOWTIE,BAMPE,BEDPE,FRAG}</dt> 
<dd>Format of tag file, &quot;AUTO&quot;, &quot;BED&quot; or &quot;ELAND&quot; or &quot;ELANDMULTI&quot; or &quot;ELANDEXPORT&quot; or &quot;SAM&quot; or &quot;BAM&quot; or &quot;BOWTIE&quot; or &quot;BAMPE&quot; or &quot;BEDPE&quot; or &quot;FRAG&quot;. The default AUTO option will let MACS decide which format (except for BAMPE, BEDPE, and FRAG which should be explicitly set) the file is. Please check the definition in README. Please note that if the format is set as BAMPE, BEDPE, or FRAG, MACS3 will call its special Paired-end mode to call peaks by piling up the actual ChIPed fragments defined by both aligned ends, instead of predicting the fragment size first and extending reads. Also please note that the BEDPE only contains three columns, and is NOT the same BEDPE format used by BEDTOOLS. The FRAG format is for single-cell ATACseq fragment file which is a five columns BEDPE file with extra barcode and fragment count column. Please note that if FRAG is used, MACS3 won't remove any duplicates, i.e. `--keep-dup` will be always set as `all`. DEFAULT: &quot;AUTO&quot;</dd> 
<dt><b>-g</b>, <b>--gsize</b> GSIZE</dt> 
<dd>Effective genome size. It can be 1.0e+9 or 1000000000, or shortcuts:'hs' for human (2,913,022,398), 'mm' for mouse (2,652,783,500), 'ce' for C. elegans (100,286,401) and 'dm' for fruitfly (142,573,017), Default:hs. The effective genome size numbers for the above four species are collected from Deeptools https: //deeptools.readthedocs.io/en/develop/content/feature/ effectiveGenomeSize.html Please refer to deeptools to define the best genome size you plan to use.</dd> 
<dt><b>-s</b>, <b>--tsize</b> TSIZE</dt> 
<dd>Tag size/read length. This will override the auto detected tag size. DEFAULT: Not set</dd> 
<dt><b>--keep-dup</b> KEEPDUPLICATES</dt> 
<dd>It controls the behavior towards duplicate tags at the exact same location <b>--</b> the same coordination and the same strand. The 'auto' option makes MACS calculate the maximum tags at the exact same location based on binomal distribution using 1e-5 as pvalue cutoff; and the 'all' option keeps every tags. If an integer is given, at most this number of tags will be kept at the same location. Note, if you've used samtools or picard to flag reads as 'PCR/Optical duplicate' in bit 1024, MACS3 will still read them although the reads may be decided by MACS3 as duplicate later. If you plan to rely on samtools/picard/any other tool to filter duplicates, please remove those duplicate reads and save a new alignment file then ask MACS3 to keep all by '--keep-dup all'. Also, please note that if the format is FRAG, this option will be ignored and MACS3 will behave always like '--keep-dup all'. The default is to keep one tag at the same location. Default: 1</dd> 
<dt><b>--barcodes</b> BARCODEFILE</dt> 
<dd>A plain text file containing the barcodes for the fragment file while the format is 'FRAG'. Won't have any effect if the format is not 'FRAG'. Each row in the file should only have the barcode string. MACS3 will extract only the fragments for the specified barcodes.</dd> 
<dt><b>--max-count</b> MAXCOUNT</dt> 
<dd>In the FRAG format file, the fifth column indicates the count of fragments found at the exact same location from the same barcode. By default, MACS3 treats each fragment count as indicated. However, if this option is enabled and set as a positive integer, MACS3 will not count more than the specified number. If this is set as 0, MACS3 will behave as the default setting to keep all counts. Please note that `callpeak <b>-f</b> FRAG <b>--max-count</b> 1` is supposed to generate the same result as `callpeak <b>-f</b> BEDPE <b>--keep-dup</b> all` on fragment files. This option will be ignored if the format is not FRAG.</dd>
</dl> <h3>Output arguments:</h3>
<dl> 
<dt><b>--outdir</b> OUTDIR</dt> 
<dd>If specified all output files will be written to that directory. Default: the current working directory</dd> 
<dt><b>-n</b>, <b>--name</b> NAME</dt> 
<dd>Experiment name, which will be used to generate output file names. DEFAULT: &quot;NA&quot;</dd> 
<dt><b>-B</b>, <b>--bdg</b></dt> 
<dd>Whether or not to save extended fragment pileup, and local lambda tracks (two files) at every bp into a bedGraph file. DEFAULT: False</dd> 
<dt><b>--verbose</b> VERBOSE</dt> 
<dd>Set verbose level of runtime message. 0: only show critical message, 1: show additional warning message, 2: show process information, 3: show debug messages. DEFAULT:2</dd> 
<dt><b>--trackline</b></dt> 
<dd>Instruct MACS to include trackline in the header of output files, including the bedGraph, narrowPeak, gappedPeak, BED format files. To include this trackline is necessary while uploading them to the UCSC genome browser. You can also mannually add these trackline to corresponding output files. For example, in order to upload narrowPeak file to UCSC browser, add this to as the first line <b>--</b> `track type=narrowPeak name=&quot;my_peaks&quot; description=&quot;my peaks&quot;`. Default: Not to include trackline.</dd> 
<dt><b>--SPMR</b></dt> 
<dd>If True, MACS will SAVE signal per million reads for fragment pileup profiles. It won't interfere with computing pvalue/qvalue during peak calling, since internally MACS3 keeps using the raw pileup and scaling factors between larger and smaller dataset to calculate statistics measurements. If you plan to use the signal output in bedGraph to call peaks using bdgcmp and bdgpeakcall, you shouldn't use this option because you will end up with different results. However, this option is recommended for displaying normalized pileup tracks across many datasets. Require <b>-B</b> to be set. Default: False</dd>
</dl> <h3>Shifting model arguments:</h3>
<dl> 
<dt><b>--nomodel</b></dt> 
<dd>Whether or not to build the shifting model. If True, MACS will not build model. by default it means shifting size = 100, try to set extsize to change it. It's highly recommended that while you have many datasets to process and you plan to compare different conditions, aka differential calling, use both 'nomodel' and 'extsize' to make signal files from different datasets comparable. DEFAULT: False</dd> 
<dt><b>--shift</b> SHIFT</dt> 
<dd>(NOT the legacy <b>--shiftsize</b> option!) The arbitrary shift in bp. Use discretion while setting it other than default value. When NOMODEL is set, MACS will use this value to move cutting ends (5') towards 5'-&gt;3' direction then apply EXTSIZE to extend them to fragments. When this value is negative, ends will be moved toward 3'-&gt;5' direction. Recommended to keep it as default 0 for ChIP-Seq datasets, or <b>-1</b> * half of EXTSIZE together with EXTSIZE option for detecting enriched cutting loci such as certain DNAseI-Seq datasets. Note, you can't set values other than 0 if format is BAMPE or BEDPE for paired-end data. DEFAULT: 0.</dd> 
<dt><b>--extsize</b> EXTSIZE</dt> 
<dd>The arbitrary extension size in bp. When nomodel is true, MACS will use this value as fragment size to extend each read towards 3' end, then pile them up. It's exactly twice the number of obsolete SHIFTSIZE. In previous language, each read is moved 5'-&gt;3' direction to middle of fragment by 1/2 d, then extended to both direction with 1/2 d. This is equivalent to say each read is extended towards 5'-&gt;3' into a d size fragment. DEFAULT: 200. EXTSIZE and SHIFT can be combined when necessary. Check SHIFT option.</dd> 
<dt><b>--bw</b> BW</dt> 
<dd>Band width for picking regions to compute fragment size. This value is only used while building the shifting model. Tweaking this is not recommended. DEFAULT: 300</dd> 
<dt><b>--d-min</b> D_MIN</dt> 
<dd>Minimum fragment size in basepair. Any predicted fragment size less than this will be excluded. DEFAULT: 20</dd> 
<dt><b>-m</b>, <b>--mfold</b> MFOLD MFOLD</dt> 
<dd>Select the regions within MFOLD range of highconfidence enrichment ratio against background to build model. Fold-enrichment in regions must be lower than upper limit, and higher than the lower limit. Use as &quot;-m 10 30&quot;. This setting is only used while building the shifting model. Tweaking it is not recommended. DEFAULT:5 50</dd> 
<dt><b>--fix-bimodal</b></dt> 
<dd>Whether turn on the auto pair model process. If set, when MACS failed to build paired model, it will use the nomodel settings, the <b>--exsize</b> parameter to extend each tags towards 3' direction. Not to use this automate fixation is a default behavior now. DEFAULT: False</dd>
</dl> <h3>Peak calling arguments:</h3>
<dl> 
<dt><b>-q</b>, <b>--qvalue</b> QVALUE</dt> 
<dd>Minimum FDR (q-value) cutoff for peak detection. DEFAULT: 0.05. <b>-q</b>, and <b>-p</b> are mutually exclusive.</dd> 
<dt><b>-p</b>, <b>--pvalue</b> PVALUE</dt> 
<dd>Pvalue cutoff for peak detection. DEFAULT: not set. <b>-q</b>, and <b>-p</b> are mutually exclusive. If pvalue cutoff is set, qvalue will not be calculated and reported as <b>-1</b> in the final .xls file.</dd> 
<dt><b>--scale-to</b> {large,small}</dt> 
<dd>When set to 'small', scale the larger sample up to the smaller sample. When set to 'larger', scale the smaller sample up to the bigger sample. By default, scale to 'small'. This option replaces the obsolete ' <b>--to-large</b>' option. The default behavior is recommended since it will lead to less significant p/q-values in general but more specific results. Keep in mind that scaling down will influence control/input sample more. DEFAULT: 'small', the choice is either 'small' or 'large'.</dd> 
<dt><b>--down-sample</b></dt> 
<dd>When set, random sampling method will scale down the bigger sample. By default, MACS uses linear scaling. Warning: This option will make your result unstable and irreproducible since each time, random reads would be selected. Consider to use 'randsample' script instead. &lt;not implmented&gt;If used together with <b>--SPMR</b>, 1 million unique reads will be randomly picked.&lt;/not implemented&gt; Caution: due to the implementation, the final number of selected reads may not be as you expected! DEFAULT: False</dd> 
<dt><b>--seed</b> SEED</dt> 
<dd>Set the random seed while down sampling data. Must be a non-negative integer in order to be effective. DEFAULT: not set</dd> 
<dt><b>--tempdir</b> TEMPDIR</dt> 
<dd>Optional directory to store temp files. DEFAULT: <i>/tmp</i></dd> 
<dt><b>--nolambda</b></dt> 
<dd>If True, MACS will use fixed background lambda as local lambda for every peak region. Normally, MACS calculates a dynamic local lambda to reflect the local bias due to the potential chromatin accessibility.</dd> 
<dt><b>--slocal</b> SMALLLOCAL</dt> 
<dd>The small nearby region in basepairs to calculate dynamic lambda. This is used to capture the bias near the peak summit region. Invalid if there is no control data. If you set this to 0, MACS will skip slocal lambda calculation. *Note* that MACS will always perform a d-size local lambda calculation while the control data is available. The final local bias would be the maximum of the lambda value from d, slocal, and llocal size windows. While control is not available, d and slocal lambda won't be considered. DEFAULT: 1000</dd> 
<dt><b>--llocal</b> LARGELOCAL</dt> 
<dd>The large nearby region in basepairs to calculate dynamic lambda. This is used to capture the surround bias. If you set this to 0, MACS will skip llocal lambda calculation. *Note* that MACS will always perform a d-size local lambda calculation while the control data is available. The final local bias would be the maximum of the lambda value from d, slocal, and llocal size windows. While control is not available, d and slocal lambda won't be considered. DEFAULT: 10000.</dd> 
<dt><b>--max-gap</b> MAXGAP</dt> 
<dd>Maximum gap between significant sites to cluster them together. The DEFAULT value is the detected read length/tag size.</dd> 
<dt><b>--min-length</b> MINLEN</dt> 
<dd>Minimum length of a peak. The DEFAULT value is the predicted fragment size d. Note, if you set a value smaller than the fragment size, it may have NO effect on the result. For BROAD peak calling, try to set a large value such as 500bps. You can also use '-- cutoff-analysis' option with default setting, and check the column 'avelpeak' under different cutoff values to decide a reasonable minlen value.</dd> 
<dt><b>--broad</b></dt> 
<dd>If set, MACS will try to call broad peaks using the <b>--broad-cutoff</b> setting. Please tweak '--broad-cutoff' setting to control the peak calling behavior. At the meantime, either <b>-q</b> or <b>-p</b> cutoff will be used to define regions with 'stronger enrichment' inside of broad peaks. The maximum gap is expanded to 4 * MAXGAP (<b>--max-gap</b> parameter). As a result, MACS will output a 'gappedPeak' and a 'broadPeak' file instead of 'narrowPeak' file. Note, a broad peak will be reported even if there is no 'stronger enrichment' inside. DEFAULT: False</dd> 
<dt><b>--broad-cutoff</b> BROADCUTOFF</dt> 
<dd>Cutoff for broad region. This option is not available unless <b>--broad</b> is set. If <b>-p</b> is set, this is a pvalue cutoff, otherwise, it's a qvalue cutoff. Please note that in broad peakcalling mode, MACS3 uses this setting to control the overall peak calling behavior, then uses <b>-q</b> or <b>-p</b> setting to define regions inside broad region as 'stronger' enrichment. DEFAULT: 0.1</dd> 
<dt><b>--cutoff-analysis</b></dt> 
<dd>While set, MACS3 will analyze number or total length of peaks that can be called by different p-value cutoff then output a summary table to help user decide a better cutoff. The table will be saved in NAME_cutoff_analysis.txt file. Note, minlen and maxgap may affect the results. WARNING: May take ~30 folds longer time to finish. The result can be useful for users to decide a reasonable cutoff value. DEFAULT: False</dd>
</dl> <h3>Post-processing options:</h3>
<dl> 
<dt><b>--call-summits</b></dt> 
<dd>If set, MACS will use a more sophisticated signal processing approach to find subpeak summits in each enriched peak region. DEFAULT: False</dd> 
<dt><b>--fe-cutoff</b> FECUTOFF</dt> 
<dd>When set, the value will be used as the minimum requirement to filter out peaks with low foldenrichment. Note, MACS3 adds one as pseudocount while calculating fold-enrichment. By default, it is set as 1 so there is no filtering. DEFAULT: 1.0</dd>
</dl> <h3>Obsolete options:</h3>
<dl> 
<dt><b>--to-large</b></dt> 
<dd>Obsolete option. Please use '--scale-to large' instead.</dd> 
<dt><b>--ratio</b> RATIO</dt> 
<dd>Obsolete option. Originally designed to normalize treatment and control with customized ratio, now it won't have any effect.</dd>
</dl> <h3>Other options:</h3>
<dl> 
<dt><b>--buffer-size</b> BUFFER_SIZE</dt> 
<dd>Buffer size for incrementally increasing internal array size to store reads alignment information. In most cases, you don't have to change this parameter. However, if there are large number of chromosomes/contigs/scaffolds in your alignment, it's recommended to specify a smaller buffer size in order to decrease memory usage (but it will take longer time to read alignment files). Minimum memory requested for reading an alignment file is about # of CHROMOSOME * BUFFER_SIZE * 8 Bytes. DEFAULT: 100000</dd>
</dl> <h2>EXAMPLES</h2> <h3>1. Peak calling for regular TF ChIP-seq:</h3>
<dl> 
 
<dd>$ macs3 callpeak -t ChIP.bam -c Control.bam -f BAM -g hs -n test -B -q 0.01</dd>
</dl> <h3>2. Broad peak calling on Histone Mark ChIP-seq:</h3>
<dl> 
 
<dd>$ macs3 callpeak -t ChIP.bam -c Control.bam --broad -g hs --broad-cutoff 0.1</dd>
</dl> <h3>3. Peak calling on ATAC-seq (paired-end mode):</h3>
<dl> 
 
<dd>$ macs3 callpeak -f BAMPE -t ATAC.bam -g hs -n test -B -q 0.01</dd>
</dl> <h3>4. Peak calling on ATAC-seq (focusing on insertion sites, and using single-end mode):</h3>
<dl> 
 
<dd>$ macs3 callpeak -f BAM -t ATAC.bam -g hs -n test -B -q 0.01 --shift -50 --extension 100</dd>
</dl> <h3>5. Peak calling on scATAC-seq (paired-end mode):</h3>
<dl> 
 
<dd>$ macs3 callpeak -f BEDPE -t scATAC.fragments.tsv.gz -g hs -n test -B -q 0.01</dd>
</dl> <h3>6. Peak calling on scATAC-seq (paired-end mode):</h3>
<dl> 
 
<dd>$ macs3 callpeak -f FRAG -t scATAC.fragments.tsv.gz -g hs -n test -B -q 0.01</dd>
</dl> <h3>7. Peak calling on scATAC-seq (paired-end mode) and only for given barcodes:</h3>
<dl> 
 
<dd>$ macs3 callpeak -f FRAG -t scATAC.fragments.tsv.gz -g hs -n test -B -q 0.01 --barcodes barcodes.txt</dd>
</dl>

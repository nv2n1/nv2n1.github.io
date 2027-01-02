---
title: "salmon-index(1)"
name: "salmon-index"
section: "1"
letter: "s"
url: "/docs/linux/man/1-salmon-index/"
description: "salmon_index – highly-accurate, transcript-level quantification estimates from RNA-seq data"
---

<p>salmon_index – highly-accurate, transcript-level quantification estimates from RNA-seq data</p> <h2>DESCRIPTION</h2>
<p>Index ========== Creates a salmon index.</p> <h3>Command Line Options:</h3>
<dl> 
<dt><b>-v</b> [ <b>--version</b> ]</dt> 
<dd>print version string</dd> 
<dt><b>-h</b> [ <b>--help</b> ]</dt> 
<dd>produce help message</dd> 
<dt><b>-t</b> [ <b>--transcripts</b> ] arg</dt> 
<dd>Transcript fasta file.</dd> 
<dt><b>-k</b> [ <b>--kmerLen</b> ] arg (=31)</dt> 
<dd>The size of k-mers that should be used for the quasi index.</dd> 
<dt><b>-i</b> [ <b>--index</b> ] arg</dt> 
<dd>salmon index.</dd> 
<dt><b>--gencode</b></dt> 
<dd>This flag will expect the input transcript fasta to be in GENCODE format, and will split the transcript name at the first '|' character. These reduced names will be used in the output and when looking for these transcripts in a gene to transcript GTF.</dd> 
<dt><b>--features</b></dt> 
<dd>This flag will expect the input reference to be in the tsv file format, and will split the feature name at the first 'tab' character. These reduced names will be used in the output and when looking for the sequence of the features.GTF.</dd> 
<dt><b>--keepDuplicates</b></dt> 
<dd>This flag will disable the default indexing behavior of discarding sequence-identical duplicate transcripts. If this flag is passed, then duplicate transcripts that appear in the input will be retained and quantified separately.</dd> 
<dt><b>-p</b> [ <b>--threads</b> ] arg (=2)</dt> 
<dd>Number of threads to use during indexing.</dd> 
<dt><b>--keepFixedFasta</b></dt> 
<dd>Retain the fixed fasta file (without short transcripts and duplicates, clipped, etc.) generated during indexing</dd> 
<dt><b>-f</b> [ <b>--filterSize</b> ] arg (=-1) The size of the Bloom filter that will be used</dt> 
<dd>by TwoPaCo during indexing. The filter will be of size 2^{filterSize}. The default value of <b>-1</b> means that the filter size will be automatically set based on the number of distinct k-mers in the input, as estimated by nthll.</dd> 
<dt><b>--tmpdir</b> arg</dt> 
<dd>The directory location that will be used for TwoPaCo temporary files; it will be created if need be and be removed prior to indexing completion. The default value will cause a (temporary) subdirectory of the salmon index directory to be used for this purpose.</dd> 
<dt><b>--sparse</b></dt> 
<dd>Build the index using a sparse sampling of k-mer positions This will require less memory (especially during quantification), but will take longer to construct and can slow down mapping / alignment</dd> 
<dt><b>-d</b> [ <b>--decoys</b> ] arg</dt> 
<dd>Treat these sequences ids from the reference as the decoys that may have sequence homologous to some known transcript. for example in case of the genome, provide a list of chromosome name <b>---</b> one per line</dd> 
<dt><b>-n</b> [ <b>--no-clip</b> ]</dt> 
<dd>Don't clip poly-A tails from the ends of target sequences</dd> 
<dt><b>--type</b> arg (=puff)</dt> 
<dd>The type of index to build; the only option is &quot;puff&quot; in this version of salmon.</dd>
</dl>

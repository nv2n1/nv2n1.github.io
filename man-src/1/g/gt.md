---

title: "gt(1)"
name: "gt"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt/"
description: "gt – The GenomeTools genome analysis system."
---

<p>gt – The GenomeTools genome analysis system.</p> <h2>SYNOPSIS</h2>
<pre><code>gt [option ...] [tool | script] [argument ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>-i</b> [<i>yes|no</i>]</p>
<p>enter interactive mode after executing <i>tool</i> or <i>script</i></p>
<p><b>-q</b> [<i>yes|no</i>]</p>
<p>suppress warnings</p>
<p><b>-test</b> [<i>yes|no</i>]</p>
<p>perform unit tests and exit</p>
<p><b>-seed</b> [<i>value</i>]</p>
<p>set seed for random number generator manually. 0 generates a seed from current time and process id</p>
<p><b>-help</b></p>
<p>display help and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p>
<p>Tools:</p>

<p>•<b>bed_to_gff3</b></p>

<p>•<b>cds</b></p>

<p>•<b>chain2dim</b></p>

<p>•<b>chseqids</b></p>

<p>•<b>clean</b></p>

<p>•<b>compreads</b></p>

<p>•<b>condenseq</b></p>

<p>•<b>congruence</b></p>

<p>•<b>convertseq</b></p>

<p>•<b>csa</b></p>

<p>•<b>dot</b></p>

<p>•<b>dupfeat</b></p>

<p>•<b>encseq</b></p>

<p>•<b>encseq2spm</b></p>

<p>•<b>eval</b></p>

<p>•<b>extractfeat</b></p>

<p>•<b>extractseq</b></p>

<p>•<b>fastq_sample</b></p>

<p>•<b>featureindex</b></p>

<p>•<b>fingerprint</b></p>

<p>•<b>genomediff</b></p>

<p>•<b>gff3</b></p>

<p>•<b>gff3_to_gtf</b></p>

<p>•<b>gff3validator</b></p>

<p>•<b>gtf_to_gff3</b></p>

<p>•<b>hop</b></p>

<p>•<b>id_to_md5</b></p>

<p>•<b>inlineseq_add</b></p>

<p>•<b>inlineseq_split</b></p>

<p>•<b>interfeat</b></p>

<p>•<b>loccheck</b></p>

<p>•<b>ltrclustering</b></p>

<p>•<b>ltrdigest</b></p>

<p>•<b>ltrharvest</b></p>

<p>•<b>matchtool</b></p>

<p>•<b>matstat</b></p>

<p>•<b>md5_to_id</b></p>

<p>•<b>merge</b></p>

<p>•<b>mergefeat</b></p>

<p>•<b>mgth</b></p>

<p>•<b>mkfeatureindex</b></p>

<p>•<b>mkfmindex</b></p>

<p>•<b>mmapandread</b></p>

<p>•<b>orffinder</b></p>

<p>•<b>packedindex</b></p>

<p>•<b>prebwt</b></p>

<p>•<b>readjoiner</b></p>

<p>•<b>repfind</b></p>

<p>•<b>scriptfilter</b></p>

<p>•<b>seed_extend</b></p>

<p>•<b>select</b></p>

<p>•<b>seq</b></p>

<p>•<b>seqfilter</b></p>

<p>•<b>seqids</b></p>

<p>•<b>seqmutate</b></p>

<p>•<b>seqorder</b></p>

<p>•<b>seqstat</b></p>

<p>•<b>seqtransform</b></p>

<p>•<b>seqtranslate</b></p>

<p>•<b>sequniq</b></p>

<p>•<b>shredder</b></p>

<p>•<b>shulengthdist</b></p>

<p>•<b>simreads</b></p>

<p>•<b>sketch</b></p>

<p>•<b>sketch_page</b></p>

<p>•<b>snpper</b></p>

<p>•<b>speck</b></p>

<p>•<b>splicesiteinfo</b></p>

<p>•<b>splitfasta</b></p>

<p>•<b>stat</b></p>

<p>•<b>suffixerator</b></p>

<p>•<b>tagerator</b></p>

<p>•<b>tallymer</b></p>

<p>•<b>tirvish</b></p>

<p>•<b>uniq</b></p>

<p>•<b>uniquesub</b></p>

<p>•<b>wtree</b></p>
<p>Set the environment variable GT_MEM_BOOKKEEPING=on to enable memory bookkeeping (e.g., like this: env GT_MEM_BOOKKEEPING=on gt).</p>
<p>Set the environment variable GT_ENV_OPTIONS=-spacepeak to show a spacepeak after program run. Set the environment variable GT_ENV_OPTIONS=-showtime to show processing times for some program parts if implemented.</p>
<p>Set the environment variable GT_SEED to an integer value to supply a seed for the random number generator. Can be overridden by the -seed option.</p>
<p>Combinations are possible. Running the gt binary with GT_ENV_OPTIONS=-help shows all possible &quot;environment options&quot;.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/genometools/genometools/issues.</p>

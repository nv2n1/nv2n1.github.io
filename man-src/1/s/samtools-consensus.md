---
title: "samtools-consensus(1)"
name: "samtools-consensus"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samtools-consensus/"
description: "samtools-consensus – produces a consensus FASTA/FASTQ/PILEUP"
---

<p>samtools-consensus – produces a consensus FASTA/FASTQ/PILEUP</p> <h2>SYNOPSIS</h2>
<pre><code>samtools consensus [-saAMq] [-r region] [-f format] [-l line-len] [-d min-depth] [-C cutoff] [-c call-fract] [-H het-fract] in.bam</code></pre><h2>DESCRIPTION</h2>
<p>Generate consensus from a SAM, BAM or CRAM file based on the contents of the alignment records. The consensus is written either as FASTA, FASTQ, or a pileup oriented format. This is selected using the <b>-f </b><i>FORMAT</i> option.</p>
<p>The default output for FASTA and FASTQ formats include one base per non-gap consensus. Hence insertions with respect to the aligned reference will be included and deletions removed. This behaviour can be controlled with the <b>--show-ins</b> and <b>--show-del</b> options. This could be used to compute a new reference from sequences assemblies to realign against.</p>
<p>The pileup-style format strictly adheres to one row per consensus location, differing from the one row per reference based used in the related &quot;samtools mpileup&quot; command. This means the base quality values for inserted columns are reported. The base quality value of gaps (either within an insertion or otherwise) are determined as the average of the surrounding non-gap bases. The columns shown are the reference name, position, nth base at that position (zero if not an insertion), consensus call, consensus confidence, sequences and quality values. Note even when a reference is supplied, the consensus base is always report (if non-zero depth) in the 5th column.</p>
<p>Two consensus calling algorithms are offered. The default computes a heterozygous consensus in a Bayesian manner, derived from the &quot;Gap5&quot; consensus algorithm. Quality values are also tweaked to take into account other nearby low quality values. This can also be disabled, using the <b>--no-adj-qual</b> option.</p>
<p>This method also utilises the mapping qualities, unless the <b>--no-use-MQ</b> option is used. Mapping qualities are also auto-scaled to take into account the local reference variation by processing the MD:Z tag, unless <b>--no-adj-MQ</b> is used. Mapping qualities can be capped between a minimum (<b>--low-MQ</b>) and maximum (<b>--high-MQ</b>), although the defaults are liberal and trust the data to be true. Finally an overall scale on the resulting mapping quality can be supplied (<b>--scale-MQ</b>, defaulting to 1.0). This has the effect of favouring more calls with a higher false positive rate (values greater than 1.0) or being more cautious with higher false negative rates and lower false positive (values less than 1.0).</p>
<p>The second method is a simple frequency counting algorithm, summing either +1 for each base type or +<i>qual</i> if the <b>--use-qual</b> option is specified. This is enabled with the <b>--mode simple</b> option.</p>
<p>The summed share of a specific base type is then compared against the total possible and if this is above the <b>--call-fract </b><i>fraction</i> parameter then the most likely base type is called, or &quot;N&quot; otherwise (or absent if it is a gap). The <b>--ambig</b> option permits generation of ambiguity codes instead of &quot;N&quot;, provided the minimum fraction of the second most common base type to the most common is above the <b>--het-fract </b><i>fraction</i><b>.</b></p>
 <h2>OPTIONS</h2>
<p>General options that apply to both algorithms:</p>

<dl> 
<dt><b>-r </b><i>REG</i><b>, --region </b><i>REG</i></dt> 
<dd>Limit the query to region <i>REG</i>. This requires an index.</dd> 
<dt><b>-f </b><i>FMT</i><b>, --format </b><i>FMT</i></dt> 
<dd>Produce format <i>FMT</i>, with &quot;fastq&quot;, &quot;fasta&quot; and &quot;pileup&quot; as permitted options.</dd> 
<dt><b>-l </b><i>N</i><b>, --line-len </b><i>N</i></dt> 
<dd>Sets the maximum line length of line-wrapped fasta and fastq formats to <i>N</i>.</dd> 
<dt><b>-o </b><i>FILE</i><b>, --output </b><i>FILE</i></dt> 
<dd>Output consensus to FILE instead of stdout.</dd> 
<dt><b>-m </b><i>STR</i><b>, --mode </b><i>STR</i></dt> 
<dd>Select the consensus algorithm. Valid modes are &quot;simple&quot; frequency counting and the &quot;bayesian&quot; (Gap5) methods, with Bayesian being the default. (Note case does not matter, so &quot;Bayesian&quot; is accepted too.) There are a variety of bayesian methods. Straight &quot;bayesian&quot; is the best set suitable for the other parameters selected. The choice of internal parameters may change depending on the &quot;--P-indel&quot; score. This method distinguishes between substitution and indel error rates. The old Samtools consensus in version 1.16 did not distinguish types of errors, but for compatibility the &quot;bayesian_116&quot; mode may be selected to replicate this.</dd> 
<dt><b>-a</b></dt> 
<dd>Outputs all bases, from start to end of reference, even when the aligned data does not extend to the ends. This is most useful for construction of a full length reference sequence.  </dd> 
<dt><b>-a -a, -aa</b></dt> 
<dd>Output absolutely all positions, including references with no data aligned against them.  </dd> 
<dt><b>--rf</b>, <b>--incl-flags</b> <i>STR</i>|<i>INT</i></dt> 
<dd>Only include reads with at least one FLAG bit set. Defaults to zero, which filters no reads.  </dd> 
<dt><b>--ff</b>, <b>--excl-flags</b> <i>STR</i>|<i>INT</i></dt> 
<dd>Exclude reads with any FLAG bit set. Defaults to &quot;UNMAP,SECONDARY,QCFAIL,DUP&quot;.  </dd> 
<dt><b>--min-MQ </b><i>INT</i></dt> 
<dd>Filters out reads with a mapping quality below <i>INT</i>. This defaults to zero.  </dd> 
<dt><b>--min-BQ </b><i>INT</i></dt> 
<dd>Filters out bases with a base quality below <i>INT</i>. This defaults to zero.  </dd> 
<dt><b>--show-del</b><i> yes</i><b>/</b><i>no</i></dt> 
<dd>Whether to show deletions as &quot;*&quot; (yes) or to omit from the output (no). Defaults to no.  </dd> 
<dt><b>--show-ins</b><i> yes</i><b>/</b><i>no</i></dt> 
<dd>Whether to show insertions in the consensus. Defaults to yes.  </dd> 
<dt><b>--mark-ins</b></dt> 
<dd>Insertions, when shown, are normally recorded in the consensus with plain 7-bit ASCII (ACGT, or acgt if heterozygous). However this makes it impossible to identify the mapping between consensus coordinates and the original reference coordinates. If fasta output is selected then the option adds an underscore before every inserted base, plus a corresponding character in the quality for fastq format. When used in conjunction with <b>-a --show-del yes</b>, this permits an easy derivation of the consensus to reference coordinate mapping.  </dd> 
<dt><b>-A</b>, <b>--ambig</b></dt> 
<dd>Enables IUPAC ambiguity codes in the consensus output. Without this the output will be limited to A, C, G, T, N and *.  </dd> 
<dt><b>-d </b><i>D</i><b>, --min-depth </b><i>D</i></dt> 
<dd>The minimum depth required to make a call. Defaults to 1. Failing this depth check will produce consensus &quot;N&quot;, or absent if it is an insertion. Note this check is performed after filtering by flags and mapping/base quality.  </dd> 
<dt><b>-T </b><i>ref.fa</i><b>, --reference </b><i>ref.fa</i></dt> 
<dd>For base positions with zero coverage, use the supplied reference instead of &quot;N&quot;. Note this does not replace minimum depth or minimum quality filters as the base is known but considiered low quality so the ambiguity is retained.  </dd> 
<dt><b>--ref-qual </b><i>INT</i></dt> 
<dd>When <b>--reference</b> is given this specifies the quality value to use for reference-derived bases. This defaults to zero.  </dd> 
<dt>The following options apply only to the simple consensus mode:</dt> 
 
<dt><b>-q</b>, <b>--use-qual</b></dt> 
<dd>For the simple consensus algorithm, this enables use of base quality values. Instead of summing 1 per base called, it sums the base quality instead. These sums are also used in the <b>--call-fract</b> and <b>--het-fract</b> parameters too. Quality values are always used for the &quot;Gap5&quot; consensus method and this option has no effect. Note currently quality values only affect SNPs and not inserted sequences, which still get scores with a fixed +1 per base type occurrence.  </dd> 
<dt><b>-H </b><i>H</i><b>, --het-fract </b><i>H</i></dt> 
<dd>For consensus columns containing multiple base types, if the second most frequent type is at least <i>H</i> fraction of the most common type then a heterozygous base type will be reported in the consensus. Otherwise the most common base is used, provided it meets the <i>--call-fract</i> parameter (otherwise &quot;N&quot;). The fractions computed may be modified by the use of quality values if the <b>-q</b> option is enabled. Note although IUPAC has ambiguity codes for A,C,G,T vs any other A,C,G,T it does not have codes for A,C,G,T vs gap (such as in a heterozygous deletion). Given the lack of any official code, we use lower-case letter to symbolise a half-present base type.  </dd> 
<dt><b>-c </b><i>C</i><b>, --call-fract </b><i>C</i></dt> 
<dd>Only used for the simple consensus algorithm. Require at least <i>C</i> fraction of bases agreeing with the most likely consensus call to emit that base type. This defaults to 0.75. Failing this check will output &quot;N&quot;.  </dd> 
<dt><b>-@ </b><i>NTHREADS</i></dt> 
<dd>Specify the number of additional threads to use for computing the consensus. Note if no index is present threads will only be used for parallel decompression meaning asking for more than 2 threads is unlikely to speed up processing. With an index the consensus is computed for multiple regions simultaneously, offering near linear speed ups.  </dd> 
<dt><b>-Z </b><i>BASE_COUNT</i></dt> 
<dd>When using multiple threads this specifies the number of bases per threading job. The default is 500,000 bp for fasta/fastq output and 100,000 for pileup output. Larger blocks may yield improved threading performance at a cost of more memory.  </dd> 
<dt>The following options apply only to Bayesian consensus mode enabled</dt> 
<dd>(default on).  </dd> 
<dt><b>-C </b><i>C</i><b>, --cutoff </b><i>C</i></dt> 
<dd>Only used for the Gap5 consensus mode, which produces a Phred style score for the final consensus quality. If this is below <i>C</i> then the consensus is called as &quot;N&quot;.  </dd> 
<dt><b>--use-MQ</b>, <b>--no-use-MQ</b></dt> 
<dd>Enable or disable the use of mapping qualities. Defaults to on.  </dd> 
<dt><b>--adj-MQ</b>, <b>--no-adj-MQ</b></dt> 
<dd>If mapping qualities are used, this controls whether they are scaled by the local number of mismatches to the reference. The reference is unknown by this tool, so this data is obtained from the MD:Z auxiliary tag (or ignored if not present). Defaults to on.  </dd> 
<dt><b>--NM-halo </b><i>INT</i></dt> 
<dd>Specifies the distance either side of the base call being considered for computing the number of local mismatches.  </dd> 
<dt><b>--low-MQ </b><i>MIN</i>, <b>--high-MQ </b><i>MAX</i></dt> 
<dd>Specifies a minimum and maximum value of the mapping quality. These are not filters and instead simply put upper and lower caps on the values. The defaults are 0 and 60.  </dd> 
<dt><b>--scale-MQ </b><i>FLOAT</i></dt> 
<dd>This is a general multiplicative mapping quality scaling factor. The effect is to globally raise or lower the quality values used in the consensus algorithm. Defaults to 1.0, which leaves the values unchanged.  </dd> 
<dt><b>--P-het </b><i>FLOAT</i></dt> 
<dd>Controls the likelihood of any position being a heterozygous site. This is used in the priors for the Bayesian calculations, and has little difference on deep data. Defaults to 1e-3. Smaller numbers makes the algorithm more likely to call a pure base type. Note the algorithm will always compute the probability of the base being homozygous vs heterozygous, irrespective of whether the output is reported as ambiguous (it will be &quot;N&quot; if deemed to be heterozygous without <b>--ambig</b> mode enabled).  </dd> 
<dt><b>--P-indel </b><i>FLOAT</i></dt> 
<dd>Controls the likelihood of small indels. This is used in the priors for the Bayesian calculations, and has little difference on deep data. Defaults to 2e-4.  </dd> 
<dt><b>--het-scale </b><i>FLOAT</i></dt> 
<dd>This is a multiplicative correction applied per base quality before adding to the heterozygous hypotheses. Reducing it means fewer heterozygous calls are made. This oftens leads a significant reduction in false positive het calls, for some increase in false negatives (mislabelling real heterozygous sites as homozygous). It is usually beneficial to reduce this on instruments where a significant proportion of bases may be aligned in the wrong column due to insertions and deletions leading to alignment errors and reference bias. It can be considered as a het sensitivity tuning parameter. Defaults to 1.0 (nop).  </dd> 
<dt><b>-p</b>, <b>--homopoly-fix</b></dt> 
<dd>Some technologies that call runs of the same base type together always put the lowest quality calls at one end. This can cause problems when reverse complementing and comparing alignments with indels. This option averages the qualities at both ends to avoid orientation biases. Recommended for old 454 or PacBio HiFi data sets.  </dd> 
<dt><b>--homopoly-score </b><i>FLOAT</i></dt> 
<dd>The <b>-p</b> option also reduces confidence values within homopolymers due to an additional likelihood of sequence specific errors. The quality values are multiplied by <i>FLOAT</i>. This defaults to 0.5, but is not used if <b>-p</b> was not specified. Adjusting this score also automatically enables <b>-p</b>.  </dd> 
<dt><b>-t</b>, <b>--qual-calibration</b> <i>FILE</i></dt> 
<dd>Loads a quality calibration table from <i>FILE</i>. The format of this is a series of lines with the following fields, each starting with the literal text &quot;QUAL&quot;: <p> <br/> <b>QUAL</b> <i>value</i> <i>substitution</i> <i>undercall</i> <i>overcall</i></p> <p>Lines starting with a &quot;#&quot; are ignored. Each line maps a recorded quality value to the Phred equivalent score for substitution, undercall and overcall errors. Quality <i>value</i>s are expected to be sorted in increasing numerical order, but may skip values. This allows the consensus algorithm to know the most likely cause of an error, and whether the instrument is more likely to have indel errors (more common in some long read technologies) or substitution errors (more common in clocked short-read instruments).</p> <p>Some pre-defined calibration tables are built in. These are specified with a fake filename starting with a colon. See the <b>-X</b> option for more details.</p> <p>Note due to the additional heuristics applied by the consensus algorithm, these recalibration tables are not a true reflection of the instrument error rates and are a work in progress.</p>  </dd> 
<dt><b>-X</b>, <b>--config </b><i>STR</i></dt> 
<dd>Specifies predefined sets of configuration parameters. Acceptable values for <i>STR</i> are defined below, along with the list of parameters they are equivalent to.</dd>
</dl> <dl> 
<dt><b>hiseq</b></dt> 
<dd>--qual-calibration :hiseq</dd> 
<dt><b>hifi</b></dt> 
<dd>--qual-calibration :hifi --homopoly-fix 0.3 --low-MQ 5 --scale-MQ 1.5 --het-scale 0.37</dd> 
<dt><b>r10.4_sup</b></dt> 
<dd>--qual-calibration :r10.4_sup --homopoly-fix 0.3 --low-MQ 5 --scale-MQ 1.5 --het-scale 0.37</dd> 
<dt><b>r10.4_dup</b></dt> 
<dd>--qual-calibration :r10.4_dup --homopoly-fix 0.3 --low-MQ 5 --scale-MQ 1.5 --het-scale 0.37</dd> 
<dt><b>ultima</b></dt> 
<dd>--qual-calibration :ultima --homopoly-fix 0.3 --low-MQ 10 --scale-MQ 2 --het-scale 0.37</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>-</dt> 
<dd>Create a modified FASTA reference that has a 1:1 coordinate correspondence with the original reference used in alignment.  <pre>samtools consensus -a --show-ins no --show-del yes in.bam -o ref.fa
    </pre>   </dd> 
<dt>-</dt> 
<dd>Create a FASTQ file for the contigs with aligned data, including insertions.  <pre>samtools consensus -f fastq in.bam -o cons.fq
    </pre>   </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by James Bonfield from the Sanger Institute.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1), <i>samtools-mpileup</i>(1),</p>
<p>Samtools website: &lt;http://www.htslib.org/&gt;</p>

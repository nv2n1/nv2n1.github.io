---
title: "vcfwave(1)"
name: "vcfwave"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcfwave/"
description: "vcfwave – reduces complex alleles by pairwise alignment with BiWFA"
---

<p>vcfwave – reduces complex alleles by pairwise alignment with BiWFA</p> <h2>SYNOPSIS</h2>
<pre><code>vcfwave</code></pre><h2>DESCRIPTION</h2>
<p><b>vcfwave</b> reduces complex alleles into simpler primitive representation using pairwise alignment with BiWFA.</p>
<p>Often variant callers are not perfect. <b>vcfwave</b> with its companion tool <b>vcfcreatemulti</b> can take an existing VCF file that contains multiple complex overlapping and even nested alleles and, like Humpty Dumpty, can take them apart and put them together again in a more sane VCF output. Thereby getting rid of false positives and often greatly simplifying the output. We created these tools for the output from long-read pangenome genotypers - with 10K base pair realignments - and is used in the Human Pangenome Reference Consortium analyses (HPRC).</p>
<p><b>vcfwave</b> realigns reference and alternate alleles with the recently introduced super fast bi-wavefront aligner (WFA). <b>vcfwave</b> parses out the original `primitive’ alleles into multiple VCF records and <b>vcfcreatemulti</b> puts them together again. These tools can handle insertions, deletions, inversions and nested sequences. In both tools information is tracked on original positions and genotypes are handled. New records have IDs that reference the source record ID. Deletion alleles will result in haploid (missing allele) genotypes overlapping the deleted region.</p>
<p>A typical workflow will call <b>vcfwave</b> to realign all ALT alleles against the reference and spit out simplified VCF records. Next use a tool such as bcftools norm -m- to normalise the VCF records and split out multiple ALT alleles into separate VCF records. Finally use <b>vcfcreatemulti</b> to create multi-allele VCF records again.</p>
<p>PERFORMANCE:</p>
<p>Unlike traditional aligners that run in quadratic time, the recently introduced wavefront aligner WFA runs in time O(ns+s^2), proportional to the sequence length n and the alignment score s, using O(s^2) memory (or O(s) using the ultralow/BiWFA mode). Therefore WFA does not choke on longer alignments.</p>
<p>Speed-wise vcfwave can still be faster. See also the performance docs for some metrics and discussion.</p>
<p>READING:</p>
<p>See also the <i>humpty dumpty</i> companion tool vcfcreatemulti.</p> <h3>Options</h3>
<dl> 
<dt>-h, –help</dt> 
<dd>shows help message and exits.</dd>
</dl>
<p>See more below.</p> <h2>EXIT VALUES</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Success</dd> 
<dt><b>not 0</b></dt> 
<dd>Failure</dd>
</dl> <h2>EXAMPLES</h2>
<p>Current command line options:</p>
<dl> 
 
<dd> <pre>&gt;&gt;&gt; head(&quot;vcfwave -h&quot;,26)
&gt;
usage: vcfwave [options] [file]
&gt;
Realign reference and alternate alleles with WFA, parsing out the
'primitive' alleles into multiple VCF records. New records have IDs that
reference the source record ID.  Genotypes/samples are handled
correctly. Deletions generate haploid/missing genotypes at overlapping
sites.
&gt;
options:
    -p, --wf-params PARAMS  use the given BiWFA params (default: 0,19,39,3,81,1)
                            format=match,mismatch,gap1-open,gap1-ext,gap2-open,gap2-ext
    -f, --tag-parsed FLAG   Annotate decomposed records with the source record position
                            (default: ORIGIN).
    -L, --max-length LEN    Do not manipulate records in which either the ALT or
                            REF is longer than LEN (default: unlimited).
    -K, --inv-kmer K        Length of k-mer to use for inversion detection sketching (default: 17).
    -I, --inv-min LEN       Minimum allele length to consider for inverted alignment (default: 64).
    -t, --threads N         Use this many threads for variant decomposition (default is 1).
                            For most datasets threading may actually slow vcfwave down.
    --quiet                 Do not display progress bar.
    -d, --debug             Debug mode.
&gt;
Note the -k,--keep-info switch is no longer in use and ignored.
&gt;
Type: transformation
    </pre> </dd>
</dl>
<p>vcfwave picks complex regions and simplifies nested alignments. For example:</p>
<dl> 
 
<dd> <pre>&gt;&gt;&gt; sh(&quot;grep 10158243 ../samples/10158243.vcf&quot;)
grch38#chr4     10158243        &gt;3655&gt;3662      ACCCCCACCCCCACC ACC,AC,ACCCCCACCCCCAC,ACCCCCACC,ACA     60      .       AC=64,3,2,3,1;AF=0.719101,0.0337079,0.0224719,0.0337079,0.011236;AN=89;AT=&gt;3655&gt;3656&gt;3657&gt;3658&gt;3659&gt;3660&gt;3662,&gt;3655&gt;3656&gt;3660&gt;3662,&gt;3655&gt;3660&gt;3662,&gt;3655&gt;3656&gt;3657&gt;3658&gt;3660&gt;3662,&gt;3655&gt;3656&gt;3657&gt;3660&gt;3662,&gt;3655&gt;3656&gt;3661&gt;3662;NS=45;LV=0     GT      0|0     1|1     1|1     1|0     5|1     0|4     0|1     0|1     1|1     1|1     1|1     1|1     1|1     1|1     1|1     4|3     1|1     1|1     1|1     1|0     1|0     1|0     1|0     1|1     1|1     1|4     1|1     1|1     3|0     1|0     1|1     0|1     1|1     1|1     2|1     1|2     1|1     1|1     0|1     1|1     1|1     1|0     1|2     1|1     0
    </pre> </dd>
</dl>
<p>This aligns and adjusts the genotypes accordingly splitting into multiple records, one for each unique allele found in the alignments:</p>
<dl> 
 
<dd> <pre>&gt;&gt;&gt; sh(&quot;../build/vcfwave -L 1000 ../samples/10158243.vcf|grep -v ^\#&quot;)
grch38#chr4     10158244        &gt;3655&gt;3662_1    CCCCCACCCCCAC   C       60      .       AC=1;AF=0.011236;AN=89;AT=&gt;3655&gt;3656&gt;3657&gt;3660&gt;3662;NS=45;LV=0;ORIGIN=grch38#chr4:10158243;LEN=12;TYPE=del        GT      0|0     0|0     0|0     0|0     1|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0
grch38#chr4     10158244        &gt;3655&gt;3662_2    CCCCCACCCCCACC  C       60      .       AC=3;AF=0.033708;AN=89;AT=&gt;3655&gt;3656&gt;3660&gt;3662;NS=45;LV=0;ORIGIN=grch38#chr4:10158243;LEN=13;TYPE=del     GT      0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     1|0     0|1     0|0     0|0     0|0     0|0     0|0     0|0     0|1     0|0     0
grch38#chr4     10158245        &gt;3655&gt;3662_3    CCCCACCCCCACC   C       60      .       AC=64;AF=0.719101;AN=89;AT=&gt;3655&gt;3656&gt;3657&gt;3658&gt;3659&gt;3660&gt;3662;NS=45;LV=0;ORIGIN=grch38#chr4:10158243;LEN=12;TYPE=del     GT      0|0     1|1     1|1     1|0     0|1     0|0     0|1     0|1     1|1     1|1     1|1     1|1     1|1     1|1     1|1     0|0     1|1     1|1     1|1     1|0     1|0     1|0     1|0     1|1     1|1     1|0     1|1     1|1     0|0     1|0     1|1     0|1     1|1     1|1     0|1     1|0     1|1     1|1     0|1     1|1     1|1     1|0     1|0     1|1     0
grch38#chr4     10158251        &gt;3655&gt;3662_4    CCCCACC C       60      .       AC=3;AF=0.033708;AN=89;AT=&gt;3655&gt;3656&gt;3657&gt;3658&gt;3660&gt;3662;NS=45;LV=0;ORIGIN=grch38#chr4:10158243;LEN=6;TYPE=del    GT      0|0     0|0     0|0     0|0     0|0     0|1     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     1|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|1     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0
grch38#chr4     10158256        &gt;3655&gt;3662_5    CC      C       60      .       AC=2;AF=0.022472;AN=89;AT=&gt;3655&gt;3660&gt;3662;NS=45;LV=0;ORIGIN=grch38#chr4:10158243;LEN=1;TYPE=del   GT      0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|1     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     1|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0|0     0
grch38#chr4     10158257        &gt;3655&gt;3662_6    C       A       60      .       AC=1;AF=0.011236;AN=89;AT=&gt;3655&gt;3656&gt;3657&gt;3660&gt;3662;NS=45;LV=0;ORIGIN=grch38#chr4:10158243;LEN=1;TYPE=snp GT      0|0     .|.     .|.     .|.     .|.     .|.     .|.     .|.     .|.     .|.     .|.     .|.     .|.     .|.     .|.     .|.     .|.     .|.     .|.     .|.     .|.     .|.     .|.     .|.     .|.     .|.     .|.     .|.     .|.     .|.     .|.     .|.     .|.     .|.     .|.     .|.     .|.     .|.     .|.     .|.     .|.     .|.     .|.     .|.     0
    </pre> </dd>
</dl> <h2>./vcfwave -L 10000 ../samples/grch38#chr8_36353854-36453166.vcf &gt; ../test/data/regression/vcfwave_4.vcf</h2> <p>run_stdout(“vcfwave -L 10000 ../samples/grch38#chr8_36353854-36453166.vcf”, ext=“vcf”) output in vcfwave_4.vcf</p> <h2>./vcfwave -L 10000 ../samples/grch38#chr4_10083863-10181258.vcf &gt; ../test/data/regression/vcfwave_5.vcf</h2> <p>run_stdout(“vcfwave -L 10000 ../samples/grch38#chr4_10083863-10181258.vcf”, ext=“vcf”) output in vcfwave_5.vcf</p> <dl> 
 
<dd> <pre>## Inversions
We can also handle inversions.
This test case includes one that was introduced by building a variation graph with an inversion and then decomposing it into a VCF with `vg deconstruct` and finally &quot;popping&quot; the inversion variant with [`vcfbub`](https://github.com/pangenome/vcfbub).
From
    </pre> </dd>
</dl>
<p>a 281 &gt;1&gt;9 AGCCGGGGCAGAAAGTTCTTCCTTGAATGTGGTCATCTGCATTTCAGCTCAGGAATCCTGCAAAAGACAG CTGTCTTTTGCAGGATTCCTGTGCTGAAATGCAGATGACCGCATTCAAGGAAGAACTATCTGCCCCGGCT 60 . AC=1;AF=1;AN=1;AT=&gt;1&gt;2&gt;3&gt;4&gt;5&gt;6&gt;7&gt;8&gt;9,&gt;1&lt;8&gt;10&lt;6&gt;11&lt;4&gt;12&lt;2&gt;9;NS=1;LV=0 GT 1</p>
<dl> 
 
<dd> <pre>To
```python
&gt;&gt;&gt; sh(&quot;../build/vcfwave ../samples/inversion.vcf|grep INV&quot;)
##INFO=&lt;ID=INV,Number=0,Type=Flag,Description=&quot;Inversion detected&quot;&gt;
a       281     &gt;1&gt;9    AGCCGGGGCAGAAAGTTCTTCCTTGAATGTGGTCATCTGCATTTCAGCTCAGGAATCCTGCAAAAGACAG  CTGTCTTTTGCAGGATTCCTGTGCTGAAATGCAGATGACCGCATTCAAGGAAGAACTATCTGCCCCGGCT  60      .       AC=1;AF=1.000000;AN=1;AT=&gt;1&gt;2&gt;3&gt;4&gt;5&gt;6&gt;7&gt;8&gt;9;NS=1;LV=0;LEN=70;INV=YES;TYPE=mnp  GT      1
    </pre> </dd>
</dl>
<p>Note the `INV=YES’ info.</p> <h2>LICENSE</h2>
<p>Copyright 2022-2024 (C) Erik Garrison, Pjotr Prins and vcflib contributors. MIT licensed.</p> <h2>AUTHORS</h2>
<p>Erik Garrison, Pjotr Prins and other vcflib contributors.</p>

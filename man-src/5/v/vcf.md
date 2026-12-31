---
title: "vcf(5)"
name: "vcf"
section: "5"
letter: "v"
url: "/docs/linux/man/5-vcf/"
description: "vcf – Variant Call Format"
---

<p>vcf – Variant Call Format</p> <h2>DESCRIPTION</h2>
<p>The Variant Call Format (VCF) is a TAB-delimited format with each data line consisting of the following fields:</p>
<table> <tr> <td style="text-align: right;">1 </td> <td><b>CHROM</b></td> <td>CHROMosome name</td> </tr> <tr> <td style="text-align: right;">2 </td> <td><b>POS</b></td> <td>the left-most POSition of the variant</td> </tr> <tr> <td style="text-align: right;">3 </td> <td><b>ID</b></td> <td>unique variant IDentifier</td> </tr> <tr> <td style="text-align: right;">4 </td> <td><b>REF</b></td> <td>the REFerence allele</td> </tr> <tr> <td style="text-align: right;">5 </td> <td><b>ALT</b></td> <td>the ALTernate allele(s) (comma-separated)</td> </tr> <tr> <td style="text-align: right;">6 </td> <td><b>QUAL</b></td> <td>variant/reference QUALity</td> </tr> <tr> <td style="text-align: right;">7 </td> <td><b>FILTER</b></td> <td>FILTERs applied</td> </tr> <tr> <td style="text-align: right;">8 </td> <td><b>INFO</b></td> <td>INFOrmation related to the variant (semicolon-separated)</td> </tr> <tr> <td style="text-align: right;">9 </td> <td><b>FORMAT</b></td> <td>FORMAT of the genotype fields (optional; colon-separated)</td> </tr> <tr> <td style="text-align: right;">10+ </td> <td><b>SAMPLE</b></td> <td>SAMPLE genotypes and per-sample information (optional)</td> </tr>
</table>
<p>The following table gives the <b>INFO</b> tags used by samtools and bcftools.</p>
<dl> 
<dt><b>AF1</b></dt> 
<dd>Max-likelihood estimate of the site allele frequency (AF) of the first ALT allele (double)</dd> 
<dt><b>DP</b></dt> 
<dd>Raw read depth (without quality filtering) (int)</dd> 
<dt><b>DP4</b></dt> 
<dd># high-quality reference forward bases, ref reverse, alternate for and alt rev bases (int[4])</dd> 
<dt><b>FQ</b></dt> 
<dd>Consensus quality. Positive: sample genotypes different; negative: otherwise (int)</dd> 
<dt><b>MQ</b></dt> 
<dd>Root-Mean-Square mapping quality of covering reads (int)</dd> 
<dt><b>PC2</b></dt> 
<dd>Phred probability of AF in group1 samples being larger (,smaller) than in group2 (int[2])</dd> 
<dt><b>PCHI2</b></dt> 
<dd>Posterior weighted chi^2 P-value between group1 and group2 samples (double)</dd> 
<dt><b>PV4</b></dt> 
<dd>P-value for strand bias, baseQ bias, mapQ bias and tail distance bias (double[4])</dd> 
<dt><b>QCHI2</b></dt> 
<dd>Phred-scaled PCHI2 (int)</dd> 
<dt><b>RP</b></dt> 
<dd># permutations yielding a smaller PCHI2 (int)</dd> 
<dt><b>CLR</b></dt> 
<dd>Phred log ratio of genotype likelihoods with and without the trio/pair constraint (int)</dd> 
<dt><b>UGT</b></dt> 
<dd>Most probable genotype configuration without the trio constraint (string)</dd> 
<dt><b>CGT</b></dt> 
<dd>Most probable configuration with the trio constraint (string)</dd> 
<dt><b>VDB</b></dt> 
<dd>Tests variant positions within reads. Intended for filtering RNA-seq artifacts around splice sites (float)</dd> 
<dt><b>RPB</b></dt> 
<dd>Mann-Whitney rank-sum test for tail distance bias (float)</dd> 
<dt><b>HWE</b></dt> 
<dd>Hardy-Weinberg equilibrium test (Wigginton et al) (float)</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>https://github.com/samtools/hts-specs</dt> 
<dd>The full VCF/BCF file format specification</dd> 
<dt><i>A note on exact tests of Hardy-Weinberg equilibrium</i></dt> 
<dd>Wigginton JE et al PMID:15789306</dd>
</dl>

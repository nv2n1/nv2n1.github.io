---
title: "beagle(1)"
name: "beagle"
section: "1"
letter: "b"
url: "/docs/linux/man/1-beagle/"
description: "Beagle – Genotype calling, genotype phasing and imputation of ungenotyped markers"
---

<p>Beagle – Genotype calling, genotype phasing and imputation of ungenotyped markers</p> <h2>SYNOPSIS</h2>
<pre><code>java -Xmx[GB]g -jar /usr/share/beagle/beagle.jar [options]</code></pre><h2>DESCRIPTION</h2>
<p>Beagle performs genotype calling, genotype phasing, imputation of ungenotyped markers, and identity-by-descent segment detection. Genotypic imputation works on phased haplotypes using a Li and Stephens haplotype frequency model. Beagle also implements the Refined IBD algorithm for detecting homozygosity-by-descent (HBD) and identity-by-descent (IBD) segments.</p> <h2>OPTIONS</h2> <h3>Data input/output parameters</h3>
<dl> 
<dt><b>gt</b>=<i>filename</i></dt> 
<dd>Optional <br/> Specifies a VCF file containing a GT (genotype) format field for each marker. If a genotype contains the phased allele separator, &quot;|&quot;, then Beagle will preserve the phase of the genotype during the analysis. If you use the gt argument, all genotypes in the output file will be phased and non-missing.</dd> 
<dt><b>gl</b>=<i>filename</i></dt> 
<dd>Optional <br/> Specifies a VCF file containing a GL or PL (genotype likelihood) format field for each marker. Any data in the GT format field will be ignored. If both GL and PL format fields are present for a marker, the GL format will be used.</dd> 
<dt><b>gtgl</b>=<i>filename</i></dt> 
<dd>Optional <br/> Specifies a VCF file containing a GT, GL or PL format field for each marker. If a genotype is non-missing, Beagle will ignore the genotype likelihood. If both GL and PL format fields are present for a marker, the GL field will be used.</dd> 
<dt><b>ref</b>=<i>filename</i></dt> 
<dd>Optional <br/> Specifies a VCF file containing phased reference genotypes. See the impute parameter.</dd> 
<dt><b>out</b>=<i>prefix</i></dt> 
<dd>Required <br/> Specifies the output filename prefix. The prefix may be an absolute or relative filename, but it cannot be a directory name.</dd> 
<dt><b>excludesamples</b>=<i>filename</i></dt> 
<dd>Optional <br/> Specifies a file containing non-reference samples (one sample per line) to be excluded from the analysis and output files.</dd> 
<dt><b>excludemarkers</b>=<i>filename</i></dt> 
<dd>Optional <br/> Specifies a file containing markers (one marker per line) to be excluded from the analysis and the output files. An excluded marker identifier can either be an identifier from the VCF record’s ID field or a genomic coordinate in the format: CHROM:POS.</dd> 
<dt><b>map</b>=<i>filename</i></dt> 
<dd>Optional <br/> Specifies a PLINK format genetic map on the cM scale. HapMap GrCh36 and GrCh37 genetic maps in PLINK format are available for download from the Beagle website. Use of a genetic map is recommended if you are imputing ungenotyped markers. If no genetic map is specified, Beagle will assume a constant recombination rate of 1 cM / Mb.</dd> 
<dt><b>chrom</b>=<i>chrom:start-end</i></dt> 
<dd>Optional <br/> Specifies a chromosome or chromosome interval using a chromosome identifier in the VCF file and the starting and ending positions of the interval. The entire chromosome, the beginning of the chromosome, and the end of a chromosome can be specified by <b>chrom</b>=[chrom], <b>chrom</b>=[chrom:-end], and <b>chrom</b>=[chrom:start-] respectively.</dd> 
<dt><b>maxlr</b>=<i>number_≥_1</i></dt> 
<dd>Default = 5000 <br/> Specifies the maximum likelihood ratio at a genotype. If M is the maximum of the likelihoods of each possible genotype, any likelihood that is less than (M ⁄ maxlr) is set to 0.0 to improve computational efficiency.  </dd>
</dl> <h3>General parameters</h3>
<dl> 
<dt><b>nthreads</b>=<i>positive_integer</i></dt> 
<dd>Default: machine-dependent <br/> Specifies the number of threads of execution. If no <b>nthreads</b> parameter is specified, the <b>nthreads</b> parameter will be set equal to the number of CPU cores on the host machine.</dd> 
<dt><b>lowmem</b>=<i>true/false</i></dt> 
<dd>Default = false <br/> Specifies whether a memory efficient algorithm should be used. The memory efficient algorithm increases run-time by a factor less than 2.0.</dd> 
<dt><b>window</b>=<i>positive_integer</i></dt> 
<dd>Default = 50000 <br/> Specifies the number of markers to include in each sliding window. The <b>window</b> parameter must be at least twice as large as the overlap parameter. The <b>window</b> parameter controls the amount of memory used in the analysis. For human data, it is recommended that the <b>window</b> parameter be greater than or equal to the typical number of markers in 5 cM.</dd> 
<dt><b>overlap</b>=<i>positive_integer</i></dt> 
<dd>Default = 3000 <br/> Specifies the number of markers of overlap between sliding windows. For human data, it is recommended that the overlap be set to the typical number of markers in 0.5 cM (when <b>ibd</b>=false) or 2.0 cM (when <b>ibd</b>=true).</dd> 
<dt><b>seed</b>=<i>integer</i></dt> 
<dd>Default = -99999 <br/> Specifies the seed for the random number generator.  </dd>
</dl> <h3>Phasing and imputation parameters</h3>
<dl> 
<dt><b>niterations</b>=<i>non-negative_integer</i></dt> 
<dd>Default = 5 <br/> Specifies the number of phasing iterations. The phasing iterations are preceded by 10 burn-in iterations which carry out the Beagle version 4.0 phasing algorithm. If you want to phase your data with the Beagle 4.0 phasing algorithm, use <b>niterations</b>=0. Accuracy and compute time increase with the number of iterations.</dd> 
<dt><b>impute</b>=<i>true/false</i></dt> 
<dd>Default = true <br/> Specifies whether markers that are present in the reference panel but absent in your data will be imputed. This option has no effect if the <b>ref</b> and <b>gt</b> arguments are not used.</dd> 
<dt><b>gprobs</b>=<i>true/false</i></dt> 
<dd>Default = false <br/> Specifies whether a GP (genotype probability) format field will be included in the output VCF file when imputing ungenotyped markers. By default, a GP fields is not printed because a DS (alternate allele dose) format field is always printed when imputing ungenotyped markers.</dd> 
<dt><b>ne</b>=<i>integer</i></dt> 
<dd>Default = 1000000 <br/> Specifies the effective population size when imputing ungenotyped markers. The default value is suitable for a large outbred human population. Smaller values in the hundreds or thousands for the <b>ne</b> parameter are suggested for inbred human and animal populations.</dd> 
<dt><b>err</b>=<i>non-negative_number</i></dt> 
<dd>Default = 0.0001 <br/> Specifies the allele miscall rate. The default value should give good results for most sequence and SNP array data.</dd> 
<dt><b>cluster</b>=<i>non-negative_number</i></dt> 
<dd>Default = 0.005 <br/> Specifies the maximum cM distance between individual markers that are combined into an aggregate marker when imputing ungenotyped markers.  </dd>
</dl> <h3>IBD parameters</h3>
<dl> 
<dt><b>ibd</b>=<i>true/false</i></dt> 
<dd>Default = false <br/> Specifies whether IBD analysis will be performed when the <b>gt</b> argument is used.</dd> 
<dt><b>ibdlod</b>=<i>non-negative_integer</i></dt> 
<dd>Default = 3.0 <br/> Specifies the minimum LOD score for reported IBD.</dd> 
<dt><b>ibdscale</b>=<i>non-negative_number</i></dt> 
<dd>Default: data-dependent <br/> Specifies the scale parameter used to build the haplotype frequency model for IBD analysis. If no <b>ibdscale</b> parameter is specified the scale parameter for the IBD analysis will be set to max{2, sqrt[sample size]/100}, which we have found to work well for outbred populations.</dd> 
<dt><b>ibdtrim</b>=<i>non-negative_integer</i></dt> 
<dd>Default = 40 <br/> Specifies the number of markers trimmed from the end of a shared haplotype when testing for IBD. Note: The default <b>ibdtrim</b> parameter is designed for European samples genotyped with a 1M SNP array (~ 1 marker per 3 kb). For human SNP array data, it is recommended to set the <b>ibdtrim</b> parameter to the typical number of markers in a 0.15 cM region. Pilot studies of randomly selected genomic regions can be used to fine-tune the values of the <b>ibdtrim</b> parameter.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>https://faculty.washington.edu/browning/beagle/beagle.html</b></p> <h2>AUTHOR</h2>
<p>Beagle was written by Brian L. Browning.</p>
<p>This manual page was written by Dylan Aïssi &lt;bob.dybian@gmail.com&gt;, for the Debian project (but may be used by others).</p>

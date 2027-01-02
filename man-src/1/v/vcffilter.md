---
title: "vcffilter(1)"
name: "vcffilter"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcffilter/"
description: "vcffilter"
---

<p><b>vcffilter</b></p> <h2>SYNOPSIS</h2>
<pre><code>vcffilter options</code></pre><h2>DESCRIPTION</h2>
<p>VCF filter the specified vcf file using the set of filters</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>options:
    -f, --info-filter     specifies a filter to apply to the info fields of records,
                          removes alleles which do not pass the filter
    -g, --genotype-filter specifies a filter to apply to the genotype fields of records
    -k, --keep-info       used in conjunction with '-g', keeps variant info, but removes genotype
    -s, --filter-sites    filter entire records, not just alleles
    -t, --tag-pass        tag vcf records as positively filtered with this tag, print all records
    -F, --tag-fail        tag vcf records as negatively filtered with this tag, print all records
    -A, --append-filter   append the existing filter tag, don't just replace it
    -a, --allele-tag      apply -t on a per-allele basis.  adds or sets the corresponding INFO field tag
    -v, --invert          inverts the filter, e.g. grep -v
    -o, --or              use logical OR instead of AND to combine filters
    -r, --region          specify a region on which to target the filtering, requires a BGZF
                          compressed file which has been indexed with tabix.  any number of
                          regions may be specified.
Filter the specified vcf file using the set of filters.
Filters are specified in the form &quot;&lt;ID&gt; &lt;operator&gt; &lt;value&gt;:
 -f &quot;DP &gt; 10&quot;  # for info fields
 -g &quot;GT = 1|1&quot; # for genotype fields
 -f &quot;CpG&quot;  # for 'flag' fields
Operators can be any of: =, !, &lt;, &gt;, |, &amp;
Any number of filters may be specified.  They are combined via logical AND
unless --or is specified on the command line.  Obtain logical negation through
the use of parentheses, e.g. &quot;! ( DP = 10 )&quot;
For convenience, you can specify &quot;QUAL&quot; to refer to the quality of the site, even
though it does not appear in the INFO fields.
type: filter
    </pre> </dd>
</dl> <h2>EXIT VALUES</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Success</dd> 
<dt><b>not 0</b></dt> 
<dd>Failure</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>vcflib</b>(1)</p>  <h2>LICENSE</h2>
<p>Copyright 2011-2024 (C) Erik Garrison and vcflib contributors. MIT licensed. Copyright 2020-2024 (C) Pjotr Prins.</p> <h2>AUTHORS</h2>
<p>Erik Garrison and vcflib contributors.</p>

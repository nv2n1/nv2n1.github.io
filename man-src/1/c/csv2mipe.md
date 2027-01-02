---
title: "csv2mipe(1)"
name: "csv2mipe"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csv2mipe/"
description: "csv2mipe.pl – Generates MIPE file based on 3 tab-delimited files based on MIPE version v1.1 arguments: * tab-delimited file with PCR-level data * tab-delimited file with SNP-level data * tab-delimited file with..."
---

<p>csv2mipe.pl – Generates MIPE file based on 3 tab-delimited files <br/> based on MIPE version v1.1 <br/> arguments: * tab-delimited file with PCR-level data <br/> * tab-delimited file with SNP-level data <br/> * tab-delimited file with assay-level data</p>

<pre>  Columns in file with PCR-level data:
    pcr_id
    pcr_modified (might be multiple, divided by semi-colon &quot;;&quot;)
    pcr_project (might be multiple, divided by semi-colon &quot;;&quot;)
    pcr_researcher (might be multiple, divided by semi-colon &quot;;&quot;)
    pcr_species
    source_type
    source_id
    design_seq
    primer1_oligo
    primer1_seq
    primer1_tm
    primer2_oligo
    primer2_seq
    primer2_tm
    design_remark (might be multiple, divided by semi-colon &quot;;&quot;)
    use_seq
    use_revcomp
    use_remark (might be multiple, divided by semi-colon &quot;;&quot;)
    pcr_remark (might be multiple, divided by semi-colon &quot;;&quot;)
  Columns in file with SNP-level data:
    pcr_id
    snp_id
    snp_pos
    snp_amb
    snp_remark (might be multiple, divided by semi-colon &quot;;&quot;)
  Columns in file with assay-level data:
    pcr_id
    snp_id
    assay_id
    assay_type
    assay_enzyme
    assay_oligo
    assay_specific
    assay_tail
    assay_strand
    assay_remark (might be multiple, divided by semi-colon &quot;;&quot;)
</pre> <h2>SYNOPSIS</h2>
<pre><code>csv2mipe.pl &lt;pcr_file.csv&gt; &lt;snp_file.csv&gt; &lt;assay_file.csv&gt;</code></pre><h2>ADDITIONAL INFO</h2>
<p>See http://mipe.sourceforge.net</p> <h2>AUTHOR</h2>
<p>Jan Aerts (jan.aerts@bbsrc.ac.uk)</p>

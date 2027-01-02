---
title: "vcf_melt(1)"
name: "vcf_melt"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcf_melt/"
description: "vcf_melt – Melt a VCF file into a tab delimited set of calls, one per line"
---

<p>vcf_melt – Melt a VCF file into a tab delimited set of calls, one per line</p> <h2>SYNOPSIS</h2>
<pre><code>vcf_melt &lt;vcf-file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This script is part of PyVCF.</p>
<p>VCF files have all the calls from different samples on one line. This script reads vcf on stdin and writes all calls to stdout in tab delimited format with one call in one sample per line. This makes it easy to find a given sample's genotype with, say, grep.</p>

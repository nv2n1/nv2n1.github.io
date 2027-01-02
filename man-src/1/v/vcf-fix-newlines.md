---
title: "vcf-fix-newlines(1)"
name: "vcf-fix-newlines"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcf-fix-newlines/"
description: "vcf-fix-newlines – fix newlines in VCF file"
---

<p>vcf-fix-newlines – fix newlines in VCF file</p> <h2>SYNOPSIS</h2>
<pre><code>vcf-fix-newlines [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>About: Reads in a VCF file with any (commonly used) newline representation and outputs with the</p>
<dl> 
 
<dd>current system's newline representation.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b>, <b>--info</b></dt> 
<dd>Report if the file is consistent with the current platform based.</dd> 
<dt><b>-h</b>, -?, <b>--help</b></dt> 
<dd>This help message.</dd>
</dl> <h3>Example:</h3>
<dl> 
 
<dd>vcf-fix-newlines <b>-i</b> file.vcf vcf-fix-newlines file.vcf.gz &gt; out.vcf cat file.vcf | vcf-fix-newlines &gt; out.vcf</dd>
</dl>

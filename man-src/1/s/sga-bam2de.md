---
title: "sga-bam2de(1)"
name: "sga-bam2de"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sga-bam2de/"
description: "sga-bam2de – Make a distance estimate file from a bam file of reads aligned to contigs"
---

<p>sga-bam2de – Make a distance estimate file from a bam file of reads aligned to contigs</p> <h2>DESCRIPTION</h2>
<p>sga-bam2de.pl - Make a distance estimate file from a bam file of reads aligned to contigs sga-bam2de.pl <b>-n</b> N <b>--prefix</b> lib300 lib300.bam Options:</p>
<dl> 
<dt><b>-n</b> N</dt> 
<dd>Minimum number of pairs required to consider two contigs linked</dd> 
<dt><b>-m</b> LEN</dt> 
<dd>Only find links between contigs with length at least LEN bp (default: 200)</dd> 
<dt><b>-t</b> NUM</dt> 
<dd>Use NUM threads for computing the distance estimates</dd> 
<dt><b>--prefix</b> NAME</dt> 
<dd>Use NAME as the prefix for the outfiles</dd> 
<dt><b>--mind</b> D</dt> 
<dd>Set the minimum distance estimate to test to be D. This should be a negative number if contigs are expected to overlap. Defaults to <b>-99bp</b>.</dd> 
<dt><b>--mina</b> N</dt> 
<dd>Set the minimum alignment length to be N.</dd> 
<dt><b>--help</b></dt> 
<dd>This help output.</dd>
</dl>

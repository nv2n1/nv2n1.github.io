---
title: "bamheadrg.py(1)"
name: "bamheadrg-py"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bamheadrg-py/"
description: "bamheadrg.py – Inject readgroup info"
---

<p>bamheadrg.py – Inject readgroup info</p> <h2>SYNOPSIS</h2>
<pre><code>bamheadrg.py [-h] [-r READGROUP] -d DONOR [-S] [recipient]</code></pre><h2>DESCRIPTION</h2>
<p>Inject readgroup info</p> <h2>OPTIONS</h2> <h3>positional arguments:</h3>
<dl> 
<dt>recipient</dt> 
<dd>SAM file to inject header lines into. If '-' or absent then defaults to stdin.</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-r</b> READGROUP, <b>--readgroup</b> READGROUP</dt> 
<dd>Read group(s) to extract (comma separated)</dd> 
<dt><b>-d</b> DONOR, <b>--donor</b> DONOR</dt> 
<dd>Donor BAM/SAM file to extract read group info</dd> 
<dt><b>-S</b>, <b>--donor_is_sam</b></dt> 
<dd>Donor file is SAM</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>

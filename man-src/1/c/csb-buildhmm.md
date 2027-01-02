---
title: "csb-buildhmm(1)"
name: "csb-buildhmm"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csb-buildhmm/"
description: "csb-buildhmm – build an HMM from a FASTA sequence"
---

<p>csb-buildhmm – build an HMM from a FASTA sequence</p> <h2>DESCRIPTION</h2>
<p>usage: csb-buildhmm [-h] <b>-q</b> QUERY_ID [-t TK_ROOT] [-d DATABASE] [-c TK_CONFIG]</p>
<dl> 
<dt>[--cpu CPU] [--no-ss] [--no-pseudo] [--no-calibration]</dt> 
<dd>query</dd>
</dl>
<p>Build an HMM from a FASTA sequence. This program is a proxy to hhblits/addss.pl and hhmake from the HHpred package. @note: assuming you have the full HHpred package installed and configured.</p> <h3>positional arguments:</h3>
<dl> 
<dt>query</dt> 
<dd>input sequence (FASTA or PDB file)</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-q</b> QUERY_ID, <b>--query-id</b> QUERY_ID</dt> 
<dd>ID of the query, in PDB-like format (accessionCHAIN).Used for naming the output files. Also, if the input is a PDB file with multiple chains, CHAIN is used to pull the required chain from the file.</dd> 
<dt><b>-t</b> TK_ROOT, <b>--tk-root</b> TK_ROOT</dt> 
<dd>path to the ToolkitRoot folder in your HHsuite setup (default=/ebio/abt1_toolkit/share/wye)</dd> 
<dt><b>-d</b> DATABASE, <b>--database</b> DATABASE</dt> 
<dd>custom HHblits database; if not defined, toolkit's unirpto20 will be used</dd> 
<dt><b>-c</b> TK_CONFIG, <b>--tk-config</b> TK_CONFIG</dt> 
<dd>path to a folder containing custom HHsuite configs (e.g. HHPaths.pm) (default=.)</dd> 
<dt><b>--cpu</b> CPU</dt> 
<dd>maximum degree of parallelism (default=1)</dd> 
<dt><b>--no-ss</b></dt> 
<dd>do not include secondary structure (default=False)</dd> 
<dt><b>--no-pseudo</b></dt> 
<dd>do not add emission and transition pseudocounts (default=False)</dd> 
<dt><b>--no-calibration</b></dt> 
<dd>do not calibrate the profile (default=False)</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>

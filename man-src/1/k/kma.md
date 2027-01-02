---
title: "kma(1)"
name: "kma"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kma/"
description: "kma – maps and/or aligns raw reads to a template database"
---

<p>kma – maps and/or aligns raw reads to a template database</p> <h2>DESCRIPTION</h2>
<dl> 
 
<dd>KMA-1.3.23 maps and/or aligns raw reads to a template database.</dd>
</dl>
<dl> 
<dt>Options:</dt> 
<dd>Desc: Default:</dd>
<dd>Input:</dd></dl>
<dl> 
<dt><b>-i</b></dt> 
<dd>Single end input(s) stdin</dd> 
<dt><b>-ipe</b></dt> 
<dd>Paired end input(s)</dd> 
<dt><b>-int</b></dt> 
<dd>Interleaved input(s)</dd>
<dd>Output:</dd></dl>
<dl> 
<dt><b>-o</b></dt> 
<dd>Output prefix</dd> 
<dt><b>-ef</b></dt> 
<dd>Output additional features False</dd> 
<dt><b>-vcf</b></dt> 
<dd>Output vcf file, 2 to apply FT False</dd> 
<dt><b>-sam</b></dt> 
<dd>Output sam, 4/2096 for mapped/aligned False</dd> 
<dt><b>-nc</b></dt> 
<dd>No consensus file False</dd> 
<dt><b>-nc</b></dt> 
<dd>No aln file False</dd> 
<dt><b>-nf</b></dt> 
<dd>No frag file False</dd> 
<dt><b>-matrix</b></dt> 
<dd>Output assembly matrix False</dd> 
<dt><b>-a</b></dt> 
<dd>Output all template mappings False</dd> 
<dt><b>-and</b></dt> 
<dd>Use both mrs and p-value on consensus or</dd> 
<dt><b>-oa</b></dt> 
<dd>Use neither mrs or p-value on consensus False</dd>
<dd>Consensus:</dd></dl>
<dl> 
<dt><b>-bc</b></dt> 
<dd>Minimum support to call bases 0</dd> 
<dt><b>-bcNano</b></dt> 
<dd>Altered indel calling for ONT data False</dd> 
<dt><b>-bcd</b></dt> 
<dd>Minimum depth to cal bases 1</dd> 
<dt><b>-bcg</b></dt> 
<dd>Maintain insignificant gaps False</dd> 
<dt><b>-ID</b></dt> 
<dd>Minimum consensus ID 1.0%</dd> 
<dt><b>-dense</b></dt> 
<dd>Skip insertion in consensus False</dd> 
<dt><b>-ref_fsa</b></dt> 
<dd>Use n's on indels False</dd>
<dd>General:</dd></dl>
<dl> 
<dt><b>-t_db</b></dt> 
<dd>Template DB</dd> 
<dt><b>-p</b></dt> 
<dd>P-value 0.05</dd> 
<dt><b>-shm</b></dt> 
<dd>Use DB in shared memory 0</dd> 
<dt><b>-mmap</b></dt> 
<dd>Memory map *.comp.b False</dd> 
<dt><b>-tmp</b></dt> 
<dd>Set directory for temporary files</dd> 
<dt><b>-t</b></dt> 
<dd>Number of threads 1</dd> 
<dt><b>-status</b></dt> 
<dd>Extra status False</dd> 
<dt><b>-verbose</b></dt> 
<dd>Extra verbose False</dd> 
<dt><b>-c</b></dt> 
<dd>Citation</dd> 
<dt><b>-v</b></dt> 
<dd>Version</dd> 
<dt><b>-h</b></dt> 
<dd>Shows this help message</dd>
<dd>Template mapping:</dd></dl>
<dl> 
<dt><b>-ConClave</b></dt> 
<dd>ConClave version 1</dd> 
<dt><b>-mem_mode</b></dt> 
<dd>Base ConClave on template mappings False</dd> 
<dt><b>-proxi</b></dt> 
<dd>Proximity scoring (negative for soft) False/1.0</dd> 
<dt><b>-ex_mode</b></dt> 
<dd>Searh kmers exhaustively False</dd> 
<dt><b>-deCon</b></dt> 
<dd>Remove contamination False</dd> 
<dt><b>-Sparse</b></dt> 
<dd>Only count kmers False</dd> 
<dt><b>-ss</b></dt> 
<dd>Sparse sorting (q,c,d) q</dd> 
<dt><b>-Mt1</b></dt> 
<dd>Map everything to one template False/0</dd> 
<dt><b>-pm</b></dt> 
<dd>Pairing method (p,u,f) u</dd> 
<dt><b>-1t1</b></dt> 
<dd>One query to one template False</dd> 
<dt><b>-hmm</b></dt> 
<dd>Use a HMM to assign template(s) True</dd> 
<dt><b>-ck</b></dt> 
<dd>Count k-mers over pseudo alignment False</dd>
<dd>Chaining:</dd></dl>
<dl> 
<dt><b>-k</b></dt> 
<dd>K-mersize DB defined</dd> 
<dt><b>-ts</b></dt> 
<dd>Trim front of seeds 0</dd> 
<dt><b>-ssa</b></dt> 
<dd>Seeds soround alignments False</dd> 
<dt><b>-ex_mode</b></dt> 
<dd>Searh kmers exhaustively False</dd> 
<dt><b>-fpm</b></dt> 
<dd>Pairing method (p,u,f) u</dd> 
<dt><b>-mq</b></dt> 
<dd>Minimum mapping quality 0</dd>
<dd>Alignment:</dd></dl>
<dl> 
<dt><b>-ca</b></dt> 
<dd>Circular alignments False</dd> 
<dt><b>-mrs</b></dt> 
<dd>Minimum relative alignment score 0.5</dd> 
<dt><b>-mrc</b></dt> 
<dd>Minimum query coverage 0.0</dd> 
<dt><b>-ml</b></dt> 
<dd>Minimum alignment length 16</dd> 
<dt><b>-reward</b></dt> 
<dd>Score for match 1</dd> 
<dt><b>-penalty</b></dt> 
<dd>Penalty for mismatch 2</dd> 
<dt><b>-gapopen</b></dt> 
<dd>Penalty for gap opening 3</dd> 
<dt><b>-gapextend</b></dt> 
<dd>Penalty for gap extension 1</dd> 
<dt><b>-per</b></dt> 
<dd>Reward for pairing reads 7</dd> 
<dt><b>-Npenalty</b></dt> 
<dd>Penalty matching N 0</dd> 
<dt><b>-transition</b></dt> 
<dd>Penalty for transition 2</dd> 
<dt><b>-transversion</b></dt> 
<dd>Penalty for transversion 2</dd> 
<dt><b>-sasm</b></dt> 
<dd>Skip alignment False</dd>
<dd>Trimming:</dd></dl>
<dl> 
<dt><b>-mp</b></dt> 
<dd>Minimum phred score 20</dd> 
<dt><b>-eq</b></dt> 
<dd>Minimum avg. quality score 0</dd> 
<dt><b>-5p</b></dt> 
<dd>Trim 5 prime 0</dd> 
<dt><b>-3p</b></dt> 
<dd>Trim 3 prime 0</dd> 
<dt><b>-ml</b></dt> 
<dd>Minimum length 16</dd> 
<dt><b>-xl</b></dt> 
<dd>Maximum length on se 2147483647</dd> 
<dt><b>-boot</b></dt> 
<dd>Bootstrap sub-sequence False</dd>
<dd>Presets:</dd></dl>
<dl> 
<dt><b>-apm</b></dt> 
<dd>Sets both pm and fpm u</dd> 
<dt><b>-cge</b></dt> 
<dd>Set CGE penalties and rewards False</dd> 
<dt><b>-mint2</b></dt> 
<dd>Set 2ng gen Mintyper preset False</dd> 
<dt><b>-mint3</b></dt> 
<dd>Set 3rd gen Mintyper preset False</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Nilesh Patra for the Debian distribution and can be used for any other usage of the program.</p>

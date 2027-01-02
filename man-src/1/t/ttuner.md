---
title: "ttuner(1)"
name: "ttuner"
section: "1"
letter: "t"
url: "/docs/linux/man/1-ttuner/"
description: "ttuner – interpretation of DNA Sanger sequencing data"
---

<p>ttuner – interpretation of DNA Sanger sequencing data</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>(Help) This message</dd> 
<dt><b>-Q</b></dt> 
<dd>(Quiet) Turn off status messages</dd> 
<dt><b>-V</b></dt> 
<dd>(Verbose) Output more status messages</dd> 
<dt><b>-nocall</b></dt> 
<dd>Disable base recalling and just use the original called bases read from the input sample file</dd> 
<dt><b>-recalln</b></dt> 
<dd>Disable adding bases to or deleting from the original called sequence. Only recall Ns</dd> 
<dt><b>-het</b></dt> 
<dd>Call call hetezygotes</dd> 
<dt><b>-mix</b></dt> 
<dd>Call mixed bases</dd> 
<dt><b>-min_ratio</b> &lt;ratio&gt;</dt> 
<dd>Override the default threshold ratio of heights of</dd> 
<dt><b>-trim_window</b> &lt;size&gt;</dt> 
<dd>Set the trimming window size for averaging quality to the specified value. The default is 10.</dd>
</dl>
<p><b>-trim_threshold</b> &lt;qv&gt; Set the average quality value used in trimming to</p>
<dl> 
<dt><b>-C</b> &lt;consensusfile&gt;</dt> 
<dd>Specify the name of the FASTA file which contains the consensus sequence</dd> 
<dt><b>-edited_bases</b></dt> 
<dd>Start base recalling from the ABI's edited bases</dd> 
<dt><b>-t</b> &lt;table&gt;</dt> 
<dd>Use specified lookup table. This option overrides the default (automatic choice of the lookup table) as well as the options <b>-3700pop5</b>, <b>-3700pop6</b>, <b>-3100</b>, and <b>-mbace</b>. To get a message showing which table was used, specify <b>-V</b> option</dd> 
<dt><b>-3730</b></dt> 
<dd>Use the built-in ABI 3730-pop7 lookup table</dd> 
<dt><b>-3700pop5</b></dt> 
<dd>Use the built-in ABI 3700-pop5 lookup table</dd> 
<dt><b>-3700pop6</b></dt> 
<dd>Use the built-in ABI 3700-pop6 lookup table</dd> 
<dt><b>-3100</b></dt> 
<dd>Use the built-in ABI 3100-pop6 lookup table</dd> 
<dt><b>-mbace</b></dt> 
<dd>Use the built-in MegaBACE lookup table</dd> 
<dt><b>-c</b></dt> 
<dd>Output SCF file(s), in the current directory</dd> 
<dt><b>-cd</b> &lt;dir&gt;</dt> 
<dd>Output SCF file(s), in the specified directory</dd> 
<dt><b>-cv3</b></dt> 
<dd>Use version 3 for output SCF file. Default is version 2.</dd> 
<dt><b>-o</b> &lt;dir&gt;</dt> 
<dd>Output multi-fasta files of bases (tt.seq), their locations (tt.pos), quality values (tt.qual) and status reports (tt.status) to directory &lt;dir&gt;</dd> 
<dt><b>-p</b></dt> 
<dd>Output .phd.1 file(s), in the current directory</dd> 
<dt><b>-pd</b> &lt;dir&gt;</dt> 
<dd>Output .phd.1 file(s), in the specified directory</dd> 
<dt><b>-q</b></dt> 
<dd>Output .qual file(s), in the current directory</dd> 
<dt><b>-qa</b> &lt;file&gt;</dt> 
<dd>Append .qual file(s) to &lt;file&gt;</dd> 
<dt><b>-qd</b> &lt;dir&gt;</dt> 
<dd>Output .qual file(s), in the specified directory</dd> 
<dt><b>-s</b></dt> 
<dd>Output .seq file(s) in FASTA format, in the current directory</dd> 
<dt><b>-sa</b> &lt;file&gt;</dt> 
<dd>Append .seq file(s) in FASTA format to &lt;file&gt;</dd> 
<dt><b>-sd</b> &lt;dir&gt;</dt> 
<dd>Output .seq file(s) in FASTA format, in the specified directory</dd> 
<dt><b>-qr</b> &lt;file&gt;</dt> 
<dd>Output a quality report that gives data for a histogram on the number of reads with quality values &gt;= 20, to the specified file</dd> 
<dt><b>-if</b> &lt;file&gt;</dt> 
<dd>Read the input sample filenames from the specified file</dd> 
<dt><b>-id</b> &lt;dir&gt;</dt> 
<dd>Read the input sample files from specified directory</dd> 
<dt><b>-tab</b></dt> 
<dd>Call heterozygotes or mixed bases and output .tab file(s) in the current directory</dd> 
<dt><b>-tabd</b> &lt;dir&gt;</dt> 
<dd>Call mixed bases and output .tab file(s), in the specified directory</dd> 
<dt><b>-tal</b></dt> 
<dd>Output .tal file(s),in the current directory</dd> 
<dt><b>-tald</b> &lt;dir&gt;</dt> 
<dd>Output .tal file(s),in the specified directory</dd> 
<dt><b>-hpr</b></dt> 
<dd>Output a homopolymer runs file in current directory</dd> 
<dt><b>-hprd</b> &lt;dir&gt;</dt> 
<dd>Output a homopolymer runs file(s),in the specified directory</dd> 
<dt><b>-d</b></dt> 
<dd>Output .poly file(s),in the current directory</dd> 
<dt><b>-dd</b></dt> 
<dd>&lt;dir&gt; Output .poly file(s),in the specified directory</dd> 
<dt><b>-ipd</b> &lt;dir&gt;</dt> 
<dd>Input the original bases and peak locations from a .phd file in the specified directory.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>

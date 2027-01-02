---
title: "rundoris(1)"
name: "rundoris"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rundoris/"
description: "run – Utility for running the Delft InSAR processor."
---

<p>run – Utility for running the Delft InSAR processor.</p> <h2>SYNOPSIS</h2>
<pre><code>run -s/-e/-v step -ql [-f inputfile -r file-id -d]
run -g [-M master -S slave -B baseline -R remark -A author]
run -h</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>run</b> command.</p>
<p>This script is convenient for running the Doris InSAR software. It generates template input files, and serves as a shell. It allows you to edit the generated input, and to run Doris. Of course the results can also be viewed. <br/> The environment variables PAGER and EDITOR are used (if set) for viewing and editing. In your current setup, the programs &quot;less&quot; and &quot;vim&quot; are used respectively. The executable: &quot;doris&quot; is used (run -s step).</p> <h2>GENERATING OPTIONS</h2>
<dl> 
<dt><b>-g</b></dt> 
<dd>Generate directories, template input files. <br/> Use -M -S -A -B -R to specify comments in template input files. <br/> It makes the following directories: <br/> for the input files: &quot;Inputfiles/&quot; <br/> for the redirected stdout: &quot;Outinfo/&quot; <br/> for data output: &quot;Outdata/&quot; <br/> Either the program: <br/> &quot;doris&quot; (default in your path), <br/> &quot;doris.debug&quot; (-d option), or <br/> &quot;./processor&quot; (if it exists). <br/> is called.</dd> 
<dt><b>-M master</b></dt> 
<dd>Only in combination with -g option. <br/> Specify name for master image (e.g., orbit number). <br/> This variable is used to name the output data files and as a comment at the top of the input files. <br/> The M_RESFILE is assigned to 'master'.res <br/> The I_RESFILE is assigned to 'master_slave'.res</dd> 
<dt><b>-S slave</b></dt> 
<dd>Only in combination with -g option. <br/> Specify name for slave image (e.g., orbit number). <br/> This variable is used to name the output data files and as a comment at the top of the input files. <br/> The S_RESFILE is assigned to 'slave'.res <br/> The I_RESFILE is assigned to 'master_slave'.res</dd> 
<dt><b>-A author</b></dt> 
<dd>Only in combination with -g option. <br/> Specify name of author/ person who is processing. <br/> Used only as a comment at the top of the input files.</dd> 
<dt><b>-B baseline</b></dt> 
<dd>Only in combination with -g option. <br/> Specify baseline (e.g., 100). <br/> Used only as a comment at the top of the input files.</dd> 
<dt><b>-R remarks</b></dt> 
<dd>Only in combination with -g option. <br/> Specify any remarks on the processing. <br/> Used only as a comment at the top of the input files.</dd>
</dl> <h2>PROCESSING OPTIONS</h2>
<dl> 
<dt><b>-e step</b></dt> 
<dd>Edit the inputfiles. then exit (no processing).</dd> 
<dt><b>-ql</b></dt> 
<dd>Quicklook processing. (Edit input: run -e1; run -e2; run -e9). <br/> If run -s1 has not been done yet, it perform it. <br/> If run -s2 has not been done yet, it perform it. <br/> Then it copies the to master_QL.res and to slave_QL.res <br/> Finally it runs doris with options in run -e9 (all steps for interferogram).</dd> 
<dt><b>-s step</b></dt> 
<dd>Process the input file for this step. <br/> 1: initial steps for master (readfiles, crop, porbits) <br/> 2: initial steps for slave (readfiles, crop, porbits) <br/> 3: coregistration (coarse, fine) <br/> 4: compute coregistration parameters and perform resampling <br/> 5: interferometric product generation and reference phase <br/> 6: phase filtering (and phase unwrapping) <br/> 7: slant to height conversion and geocoding <br/> 8: n/a <br/> 9: quicklook processing. <br/> The &quot;quicklook processing&quot; step first performs a run -s1 and a run -s2 to read master and slave. Make sure that you have edited the input files with run -e1 and run -e2. Then, all steps to quickly create an interferogram are performed. You can edit that with run -e9, but there should be no need for that.</dd> 
<dt><b>-v step</b></dt> 
<dd>View output file of step.</dd> 
<dt><b>-r file-ID</b></dt> 
<dd>View/edit result output file. <br/> 1: &quot;&quot; (master result file) <br/> 2: &quot;&quot; (slave result file) <br/> 3: &quot;&quot; (interferogram result file) <br/> 4: &quot;doris.log&quot; (logfile)</dd>
</dl> <h2>FURTHER OPTIONS</h2>
<dl> 
<dt><b>-f infile</b></dt> 
<dd>Specify an input file to process. Useage of this option is discouraged, use option -s step. (or use command line syntax if you like that better.)</dd> 
<dt><b>-d</b></dt> 
<dd>Use debugger version: doris.debug <br/> instead of regular: doris <br/> These executables have to be in your path. This option can be used if normal processing goes wrong. The redirected stdout can get very large (2GB) with this option.</dd> 
<dt><b>-h</b></dt> 
<dd>Show summary of options.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Normally, the processing starts by generating input files: run -g <br/> Then, check/edit the input for the first step: run -e1 <br/> Next the executable doris is called by: run -s1 <br/> The output can be viewed with: run -v1 <br/> for the stdout and with: run -r[1/2/3/4] <br/> The processing continues with the next step: run -e2 etc.</p>
<p>To generate the input files for master 21066, slave 01393, with a baseline of about 100m for testing purposes: <br/> run -g -M 21066 -S 01393 -R &quot;Testing generate option&quot; -B 100</p>
<p>To edit the input file for step one: <br/> run -e 1</p>
<p>To run first step, and put output file (redirected stout) in dir: <br/> run -s 1</p>
<p>To view the output file for step one: <br/> run -v 1</p>
<p>To run an input file named inputA in the current directory (discouraged with -f): <br/> run -f inputA <br/> doris inputA &gt; outputA</p> <h2>SEE ALSO</h2>
<p><b>doris</b>(1), <b>helpdoris</b>(1), <b>plotoffsets</b>(1), <b>plotcpm</b>(1). <br/> The <i>DORIS User Manual</i>, available in /usr/share/doc/doris-doc.</p> <h2>KNOWN BUGS</h2>
<p>It is not possible to edit more then one file with the -e option.</p> <h2>AUTHOR</h2>
<p>run is written by Bert Kampes, Delft University, (c)1999-2003, b.m.kampes@lr.tudelft.nl.</p>
<p>This manual page was written by Antonio Valentino &lt;antonio.valentino@tiscali.it&gt;, for the Debian project (and may be used by others).</p>

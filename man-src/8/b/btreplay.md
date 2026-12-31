---
title: "btreplay(8)"
name: "btreplay"
section: "8"
letter: "b"
url: "/docs/linux/man/8-btreplay/"
description: "btreplay – recreate IO loads recorded by blktrace"
---

<p>btreplay – recreate IO loads recorded by blktrace</p>

 <h2>SYNOPSIS</h2>
<pre><code>btreplay [ options ] &lt;dev...&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>btrecord</i> and <i>btreplay</i> tools provide the ability to record and replay IOs captured by the <i>blktrace</i> utility. Attempts are made to maintain ordering, CPU mappings and time-separation of IOs.</p>

<p>The <i>blktrace</i> utility provides the ability to collect detailed traces from the kernel for each IO processed by the block IO layer. The traces provide a complete timeline for each IO processed, including detailed information concerning when an IO was first received by the block IO layer — indicating the device, CPU number, time stamp, IO direction, sector number and IO size (number of sectors). Using this information, one is able to <b>replay</b> the IO again on the same machine or another set up entirely.</p>

<p>The basic operating work-flow to replay IOs would be something like:</p>

<ul> <li> <br/> Run <i>blktrace</i> to collect traces. Here you specify the <br/> device or devices that you wish to trace and later replay IOs upon. Note: <br/> the only traces you are interested in are <b>QUEUE</b> requests — <br/> thus, to save system resources (including storage for traces), one could <br/> specify the <i>-a queue</i> command line option to <i>blktrace</i>.  </li> <li> <br/> While <i>blktrace</i> is running, you run the workload that you <br/> are interested in.  </li> <li> <br/> When the work load has completed, you stop the <i>blktrace</i> <br/> utility (thus saving all traces over the complete workload).  </li> <li> <br/> You extract the pertinent IO information from the traces saved by <br/> <i>blktrace</i> using the <i>btrecord</i> utility. This will parse <br/> each trace file created by <i>blktrace</i>, and crafty IO descriptions <br/> to be used in the next phase of the workload processing.  </li> <li> <br/> Once <i>btrecord</i> has successfully created a series of data <br/> files to be processed, you can run the <i>btreplay</i> utility which <br/> attempts to generate the same IOs seen during the sample workload phase.   </li>
</ul> <h2>OPTIONS</h2>
<p>-c &lt;<i>num</i>&gt; <br/> --cpus=&lt;<i>num</i>&gt;</p>
<p>Set number of CPUs to use.</p>
<p>-d &lt;<i>dir</i>&gt; <br/> --input-directory=&lt;<i>dir</i>&gt;</p>
<p>Set input directory. This option requires a single parameter providing the directory name for where input files are to be found. The default directory is the current directory (<i>.</i>).</p>
<p>-F <br/> --find-records</p>
<p>Find record files automatically This option instructs <i>btreplay</i> to go find all the record files in the directory specified (either via the <i>-d</i> option, or in the default directory (<i>.</i>).</p>
<p>-h <br/> --help</p>
<p>Show help and exit.</p>
<p>-i &lt;<i>basename</i>&gt; <br/> --input-base=&lt;<i>basename</i>&gt;</p>
<p>Set base name for input files. Each input file has 3 fields:</p><dl> 
<dt>1.</dt> 
<dd>Device identifier (taken directly from the device name of the <br/> <i>blktrace</i> output file).</dd> 
<dt>2.</dt> 
<dd><i>btrecord</i> base name — by default ``replay''.</dd> 
<dt>3.</dt> 
<dd>The CPU number (again, taken directly from the <br/> <i>blktrace</i> output file name).</dd>
</dl>
<p>This option requires a single parameter that will override the default name (replay), and replace it with the specified value.</p> <p>-I &lt;<i>num</i>&gt; <br/> --iterations=&lt;<i>num</i>&gt;</p>
<p>Set number of iterations to run. This option requires a single parameter which specifies the number of times to run through the input files. The default value is 1</p>
<p>-M &lt;<i>filename</i>&gt; <br/> --map-devs=&lt;<i>filename</i>&gt;</p>
<p>Specify device mappings. This option requires a single parameter which specifies the name of a file contain device mappings. The file must be very simply managed, with just two pieces of data per line:</p>
<ul> <li> <br/> The device name on the recorded system (with the '<i>/dev/</i>' <br/> removed). Example: <i>/dev/sda</i> would just be <i>sda</i>.  </li> <li> <br/> The device name on the replay system to use (again, without the <br/> '<i>/dev/</i>' path prepended).  </li>
</ul>
<p>An example file for when one would map devices <i>/dev/sda</i> and <i>/dev/sdb</i> on the recorded system to <i>dev/sdg</i> and <i>sdh</i> on the replay system would be:</p>

<dl> 
 
<dd> <pre>sda sdg
sdb sdh</pre>  </dd>
</dl>
<p>The only entries in the file that are allowed are these two element lines — we do not (yet?) support the notion of blank lines, or comment lines, or the like.</p>

<p>The utility allows for multiple <i>-M</i> options to be supplied on the command line.</p> <p>-N <br/> --no-stalls</p>
<p>Disable pre-bunch stalls. When specified on the command line, all pre-bunch stall indicators will be ignored. IOs will be replayed without inter-bunch delays.</p>
<p>-x &lt;<i>factor</i>&gt; <br/> --acc-factor=&lt;<i>factor</i>&gt;</p>
<p>Specify acceleration factor. Default value is 1 (no acceleration).</p>
<p>-v <br/> --verbose</p>
<p>Enable verbose output. When specified on the command line, this option instructs <i>btreplay</i> to store information concerning each <b>stall</b> and IO operation performed by <i>btreplay</i>. The name of each file so created will be the input file name used with an extension of <i>.rep</i> appended onto it. Thus, an input file of the name <i>sdab.replay.3</i> would generate a verbose output file with the name <i>sdab.replay.3.rep</i> in the directory specified for input files.</p><p>In addition, <i>btreplay</i> will also output to <i>stderr</i> the names of the input files being processed.</p> <p>-V <br/> --version</p>
<p>Show version number and exit.</p>
<p>-W <br/> --write-enable</p>
<p>Enable writing during replay. As a precautionary measure, by default <i>btreplay</i> will not process <b>write</b> requests. In order to enable <i>btreplay</i> to actually <b>write</b> to devices one must explicitly specify the <i>-W</i> option.</p>

 <h2>AUTHORS</h2>
<p><i>btreplay</i> was written by Alan D. Brunelle. This man page was created from the <i>btreplay</i> documentation by Bas Zoetekouw.</p>

 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;linux-btrace@vger.kernel.org&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2007 Alan D. Brunelle, Alan D. Brunelle and Nathan Scott. <br/> This is free software. You may redistribute copies of it under the terms of the GNU General Public License &lt;http://www.gnu.org/licenses/gpl.html&gt;. There is NO WARRANTY, to the extent permitted by law. <br/> This manual page was created for Debian by Bas Zoetekouw. It was derived from the documentation provided by the authors and it may be used, distributed and modified under the terms of the GNU General Public License, version 2. <br/> On Debian systems, the text of the GNU General Public License can be found in /usr/share/common-licenses/GPL-2.</p>
 <h2>SEE ALSO</h2>
<p>The full documentation for btreplay can be found in /usr/share/doc/blktrace on Debian systems. <br/> blktrace (8), blkparse (1), btrecord (8)</p>

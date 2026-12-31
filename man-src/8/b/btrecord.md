---
title: "btrecord(8)"
name: "btrecord"
section: "8"
letter: "b"
url: "/docs/linux/man/8-btrecord/"
description: "btrecord – recreate IO loads recorded by blktrace"
---

<p>btrecord – recreate IO loads recorded by blktrace</p>

 <h2>SYNOPSIS</h2>
<p>Usage:</p><p>btrecord [ options ] &lt;dev...&gt;</p><h2>DESCRIPTION</h2>
<p>The <i>btrecord</i> and <i>btreplay</i> tools provide the ability to record and replay IOs captured by the <i>blktrace</i> utility. Attempts are made to maintain ordering, CPU mappings and time-separation of IOs.</p>

<p>The <i>blktrace</i> utility provides the ability to collect detailed traces from the kernel for each IO processed by the block IO layer. The traces provide a complete timeline for each IO processed, including detailed information concerning when an IO was first received by the block IO layer — indicating the device, CPU number, time stamp, IO direction, sector number and IO size (number of sectors). Using this information, one is able to <b>replay</b> the IO again on the same machine or another set up entirely.</p>

<p>The basic operating work-flow to replay IOs would be something like:</p>

<ul> <li> <br/> Run <i>blktrace</i> to collect traces. Here you specify the <br/> device or devices that you wish to trace and later replay IOs upon. Note: <br/> the only traces you are interested in are <b>QUEUE</b> requests — <br/> thus, to save system resources (including storage for traces), one could <br/> specify the <i>-a queue</i> command line option to <i>blktrace</i>.  </li> <li> <br/> While <i>blktrace</i> is running, you run the workload that you <br/> are interested in.  </li> <li> <br/> When the work load has completed, you stop the <i>blktrace</i> <br/> utility (thus saving all traces over the complete workload).  </li> <li> <br/> You extract the pertinent IO information from the traces saved by <br/> <i>blktrace</i> using the <i>btrecord</i> utility. This will parse <br/> each trace file created by <i>blktrace</i>, and crafty IO descriptions <br/> to be used in the next phase of the workload processing.  </li> <li> <br/> Once <i>btrecord</i> has successfully created a series of data <br/> files to be processed, you can run the <i>btreplay</i> utility which <br/> attempts to generate the same IOs seen during the sample workload phase.   </li>
</ul> <h2>OPTIONS</h2>
<p>-d &lt;<i>dir</i>&gt; <br/> --input-directory=&lt;<i>dir</i>&gt;</p>
<p>Set input directory. This option requires a single parameter providing the directory name for where input files are to be found. The default directory is the current directory (<i>.</i>).</p>
<p>-D &lt;<i>dir</i>&gt; <br/> --output-directory=&lt;<i>dir</i>&gt;</p>
<p>Set output directory. This option requires a single parameter providing the directory name for where output files are to be found. The default directory is the current directory (<i>.</i>).</p>
<p>-F <br/> --find-traces</p>
<p>Find trace files automatically This option instructs <i>btreplay</i> to go find all the trace files in the directory specified (either via the <i>-d</i> option, or in the default directory (<i>.</i>).</p>
<p>-h <br/> --help</p>
<p>Show help and exit.</p>
<p>-V <br/> --version</p>
<p>Show version number and exit.</p>
<p>-m &lt;<i>nanoseconds</i>&gt; <br/> --max-bunch-time=&lt;<i>nanoseconds</i>&gt;</p>
<p>The <i>-m</i> option requires a single parameter which specifies an amount of time (in nanoseconds) to include in any one bunch of IOs that are to be processed. The smaller the value, the smaller the number of IOs processed at one time — perhaps yielding in more realistic replay. However, after a certain point the amount of overhead per bunch may result in additional real replay time, thus yielding less accurate replay times.</p><p>The default value is 10,000,000 nanoseconds (10 milliseconds).</p> <p>-M &lt;<i>num</i>&gt; <br/> --max-pkts=&lt;<i>num</i>&gt;</p>
<p>Set maximum number of packets per bunch. The <i>-M</i> option requires a single parameter which specifies the maximum number of IOs to store in a single bunch. As with the <i>-m</i> option, smaller values may or may not yield more accurate replay times.</p><p>The default value is 8, with a maximum value of up to 512 being supported.</p> <p>-o &lt;<i>basename</i>&gt; <br/> --output-base=&lt;<i>basename</i>&gt;</p>
<p>Set base name for output files. Each output file has 3 fields:</p><dl> 
<dt>1.</dt> 
<dd>Device identifier (taken directly from the device name of the <br/> <i>blktrace</i> output file).</dd> 
<dt>2.</dt> 
<dd><i>btrecord</i> base name — by default ``replay''.</dd> 
<dt>3.</dt> 
<dd>The CPU number (again, taken directly from the <br/> <i>blktrace</i> output file name).</dd>
</dl>
<p>This option requires a single parameter that will override the default name (replay), and replace it with the specified value.</p> <p>-v <br/> --verbose</p>
<p>Enable verbose output. This option will output some simple statistics at the end of a successful run. Example output is:</p><pre>sdab:0: 580661 pkts (tot), 126030 pkts (replay), 89809 bunches, 1.4 pkts/bunch
sdab:1: 2559775 pkts (tot), 430172 pkts (replay), 293029 bunches, 1.5 pkts/bunch
sdab:2: 653559 pkts (tot), 136522 pkts (replay), 102288 bunches, 1.3 pkts/bunch
sdab:3: 474773 pkts (tot), 117849 pkts (replay), 69572 bunches, 1.7 pkts/bunch</pre>
<p>The meaning of the columns is:</p>
<dl> 
<dt>1.</dt> 
<dd>The first field contains the device name and CPU identifier. Thus: <br/> <i>sdab:0:</i> means the device <i>sdab</i> and traces on CPU 0.</dd> 
<dt>2.</dt> 
<dd>The second field contains the total number of packets processed for each <br/> device file.</dd> 
<dt>3.</dt> 
<dd>The next field shows the number of packets eligible for replay.</dd> 
<dt>4.</dt> 
<dd>The fourth field contains the total number of IO bunches.</dd> 
<dt>5.</dt> 
<dd>The last field shows the average number of IOs per bunch recorded.</dd>
</dl> 
 <h2>AUTHORS</h2>
<p><i>btrecord</i> was written by Alan D. Brunelle. This man page was created from the <i>btreplay</i> documentation by Bas Zoetekouw.</p>

 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;linux-btrace@vger.kernel.org&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2007 Alan D. Brunelle, Alan D. Brunelle and Nathan Scott. <br/> This is free software. You may redistribute copies of it under the terms of the GNU General Public License &lt;http://www.gnu.org/licenses/gpl.html&gt;. There is NO WARRANTY, to the extent permitted by law. <br/> This manual page was created for Debian by Bas Zoetekouw. It was derived from the documentation provided by the authors and it may be used, distributed and modified under the terms of the GNU General Public License, version 2. <br/> On Debian systems, the text of the GNU General Public License can be found in /usr/share/common-licenses/GPL-2.</p>
 <h2>SEE ALSO</h2>
<p>The full documentation for btreplay can be found in /usr/share/doc/blktrace on Debian systems. <br/> blktrace (8), blkparse (1), btreplay (8)</p>

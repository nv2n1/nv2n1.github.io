---
title: "genwqe_mt_perf(1)"
name: "genwqe_mt_perf"
section: "1"
letter: "g"
url: "/docs/linux/man/1-genwqe_mt_perf/"
description: "genwqe_mt_perf – IBM Hardware Accelerator Tool."
---

<p>genwqe_mt_perf – IBM Hardware Accelerator Tool.</p> <h2>DESCRIPTION</h2> <h3>Usage of :</h3>
<dl> 
 
<dd>[-A] &lt;accelerator&gt; use either GENWQE for the PCIe and CAPI for</dd> 
 
<dd>CAPI based solution available only on System p Use SW to use software compress/decompression</dd> 
 
<dd>[-C] &lt;card&gt; set the compression card to use (0, 1, ... ).</dd> 
 
<dd>RED (or <b>-1</b>) drive work to all available cards.</dd> 
 
<dd>[-P] Use polling to detect work-request completion/only CAPI. [-t] &lt;test_data.bin&gt; [-l] Enable system load logging</dd> 
 
<dd>sadc - System activity data collector and gnuplot must be installed</dd> 
 
<dd>[-M] &lt;threads&gt; Maximum number of threads to be used. [-v] Print status and informational output. [-V] Print program version (https://github.com/ibm-genwqe/genwqe-user) [-h] Print this help message.</dd>
</dl>
<p>Input data is to be placed in <i>/tmp/test_data.bin</i>. If it does not exist, the script will generate random example data. Using random data will cause performance to suffer, since it will not compress nicely. So using something more realistic is certainly a good idea.</p>
<p>Note that the path needs to be setup to find the zlib_mt_perf tool.</p> <h3>E.g. run as follows:</h3>
<dl> 
 
<dd>Use GenWQE accelerator card 0:</dd> 
 
<dd>PATH=tools:$PATH tools/zlib_mt_perf.sh <b>-A</b> GENWQE <b>-C0</b></dd> 
 
<dd>Use CAPI accelerator card 0:</dd> 
 
<dd>PATH=tools:$PATH tools/zlib_mt_perf.sh <b>-A</b> CAPI <b>-C0</b></dd> 
 
<dd>Use software zlib:</dd> 
 
<dd>PATH=tools:$PATH tools/zlib_mt_perf.sh <b>-A</b> SW</dd>
</dl>

---
title: "readprofile(8)"
name: "readprofile"
section: "8"
letter: "r"
url: "/docs/linux/man/8-readprofile/"
description: "readprofile – read kernel profiling information"
---

<p>readprofile – read kernel profiling information</p> <h2>SYNOPSIS</h2>
<pre><code>readprofile [options]</code></pre><h2>VERSION</h2>
<p>This manpage documents version 2.0 of the program.</p> <h2>DESCRIPTION</h2>
<p>The <b>readprofile</b> command uses the <i>/proc/profile</i> information to print ascii data on standard output. The output is organized in three columns: the first is the number of clock ticks, the second is the name of the C function in the kernel where those many ticks occurred, and the third is the normalized `load' of the procedure, calculated as a ratio between the number of ticks and the length of the procedure. The output is filled with blanks to ease readability.</p>
<p>This utility is a diagnostic tool and is not designed or intended for use in security-sensitive contexts (e.g., setuid, setgid, sudo, or similar privilege-elevation scenarios). It is installed without any special permissions.</p> <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--all</b></p>
<p>Print all symbols in the mapfile. By default the procedures with reported ticks are not printed.</p>
<p><b>-b</b>, <b>--histbin</b></p>
<p>Print individual histogram-bin counts.</p>
<p><b>-i</b>, <b>--info</b></p>
<p>Info. This makes <b>readprofile</b> only print the profiling step used by the kernel. The profiling step is the resolution of the profiling buffer, and is chosen during kernel configuration (through <b>make config</b>), or in the kernel’s command line. If the <b>-t</b> (terse) switch is used together with <b>-i</b> only the decimal number is printed.</p>
<p><b>-m</b>, <b>--mapfile</b> <i>mapfile</i></p>
<p>Specify a mapfile, which by default is <i>/boot/System.map</i>. You should specify the map file on cmdline if your current kernel isn’t the last one you compiled, or if you keep System.map elsewhere. If the name of the map file ends with <i>.gz</i> it is decompressed on the fly.</p>
<p><b>-n</b>, <b>--no-auto</b></p>
<p>Disable automatic byte order detection.</p>
<p><b>-M</b>, <b>--multiplier</b> <i>multiplier</i></p>
<p>On some architectures it is possible to alter the frequency at which the kernel delivers profiling interrupts to each CPU. This option allows you to set the frequency, as a multiplier of the system clock frequency, HZ. Linux 2.6.16 dropped multiplier support for most systems. This option also resets the profiling buffer, and requires superuser privileges.</p>
<p><b>-p</b>, <b>--profile</b> <i>pro-file</i></p>
<p>Specify a different profiling buffer, which by default is <i>/proc/profile</i>. Using a different pro-file is useful if you want to `freeze' the kernel profiling at some time and read it later. The <i>/proc/profile</i> file can be copied using <b><a href="/docs/linux/man/1-cat/">cat</a></b>(1) or <b><a href="/docs/linux/man/1-cp/">cp</a></b>(1). There is no more support for compressed profile buffers, like in <b>readprofile-1.1</b>, because the program needs to know the size of the buffer in advance.</p>
<p><b>-r</b>, <b>--reset</b></p>
<p>Reset the profiling buffer. This can only be invoked by root, because <i>/proc/profile</i> is readable by everybody but writable only by the superuser.</p>
<p><b>-s, --counters</b></p>
<p>Print individual counters within functions.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Verbose. The output is organized in four columns and filled with blanks. The first column is the RAM address of a kernel function, the second is the name of the function, the third is the number of clock ticks and the last is the normalized load.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>FILES</h2>
<p><i>/proc/profile</i></p>
<p>A binary snapshot of the profiling buffer.</p>
<p><i>/usr/src/linux/System.map</i></p>
<p>The symbol table for the kernel.</p>
<p><i>/usr/src/linux/*</i></p>
<p>The program being profiled :-)</p> <h2>BUGS</h2>
<p><b>readprofile</b> only works with a 1.3.x or newer kernel, because <i>/proc/profile</i> changed in the step from 1.2 to 1.3.</p>
<p>This program only works with ELF kernels. The change for a.out kernels is trivial, and left as an exercise to the a.out user.</p>
<p>To enable profiling, the kernel must be rebooted, because no profiling module is available, and it wouldn’t be easy to build. To enable profiling, you can specify <b>profile</b>=<i>2</i> (or another number) on the kernel commandline. The number you specify is the two-exponent used as profiling step.</p>
<p>Profiling is disabled when interrupts are inhibited. This means that many profiling ticks happen when interrupts are re-enabled. Watch out for misleading information.</p> <h2>EXAMPLE</h2>
<p>Browse the profiling buffer ordering by clock ticks:</p>
 <pre>   readprofile | sort -nr | less</pre> <p>Print the 20 most loaded procedures:</p>
 <pre>   readprofile | sort -nr +2 | head -20</pre> <p>Print only filesystem profile:</p>
 <pre>   readprofile | grep _ext2</pre> <p>Look at all the kernel information, with ram addresses:</p>
 <pre>   readprofile -av | less</pre> <p>Browse a 'frozen' profile buffer for a non current kernel:</p>
 <pre>   readprofile -p ~/profile.freeze -m /zImage.map.gz</pre> <p>Request profiling at 2kHz per CPU, and reset the profiling buffer:</p>
 <pre>   readprofile -M 20</pre> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>readprofile</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>

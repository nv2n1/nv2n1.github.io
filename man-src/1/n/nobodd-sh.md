---
title: "nobodd-sh(1)"
name: "nobodd-sh"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nobodd-sh/"
description: "nobodd-sh – nobodd-sh - run shell-like commands against files within images"
---

<p>nobodd-sh – nobodd-sh - run shell-like commands against files within images</p>
<p>Run shell-like commands against the file-system and/or FAT partitions within file-system image. This is intended for use in scripting the preparation of images for use with the nobodd-tftpd server.</p> <h2>SYNOPSIS</h2>
<pre><code>usage: nobodd-sh [-h] [--version] [-v] [-q]
                 {help,cat,rm,rmdir,mkdir,touch,ls,cp,mv} ...</code></pre><h2>OPTIONS</h2> <dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>Show program's version number and exit</dd>
</dl><dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Print more output</dd>
</dl><dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Print no output</dd>
</dl><h2>SUB-COMMANDS</h2>
<p>The first mandatory passed to <b>nobodd-sh</b> is the sub-command to run. These are all named after the standard POSIX shell utilities they emulate, and all implement a similar (but much more limited) set of options. Notably, filenames passed to these utilities will be treated rather differently to their common shell counterparts:</p> <h3>help</h3>
<p>With no arguments, displays a list of nobodd-sh help commands. If a command name is given, displays the description and options for the named command.</p> 
<pre>usage: nobodd-sh help [-h] [command]
</pre>
<dl> 
<dt><b>command</b></dt> 
<dd>The command to display help for; valid commands are shown in the following sections</dd>
</dl><dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><h3>cat</h3>
<p>Concatenate content from the given files, writing it to stdout by default. If &quot;-&quot; is given as a filename, or if no filenames are specified, <i>stdin</i> is read. In order to permit output to a file within an image, <b>-o</b> is provided to specify an output other than stdout.</p> 
<pre>usage: nobodd-sh cat [-h] [-o filename] [filenames ...]
</pre>
<dl> 
<dt><b>filenames</b></dt> 
<dd>The input files</dd>
</dl><dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>-o filename, --output filename</b></dt> 
<dd>The output file (default: stdout)</dd>
</dl><h3>cp</h3>
<p>Copy the specified file over the target file, if only one source is given, or copy the specified files and directories into the target directory, if the target is a directory.</p> 
<pre>usage: nobodd-sh cp [-h] filenames [filenames ...] dest
</pre>
<dl> 
<dt><b>filenames</b></dt> 
<dd>The files or directories to copy</dd>
</dl><dl> 
<dt><b>dest</b></dt> 
<dd>The directory to copy into or the file to replace</dd>
</dl><dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><h3>ls</h3>
<p>List information about the files, or the contents of the directories given. Entries will be sorted alphabetically, unless another ordering is explicitly specified. By default, hidden files (beginning with &quot;.&quot;) are excluded from the output, unless <b>-a</b> is provided.</p> 
<pre>usage: nobodd-sh ls [-h] [-a] [-l] [--sort SORT] [-U] [-S] [-t] [-X]
                    filenames [filenames ...]
</pre>
<dl> 
<dt><b>filenames</b></dt> 
<dd>The files or directories to list</dd>
</dl><dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>-a, --all</b></dt> 
<dd>Do not ignore entries beginning with .</dd>
</dl><dl> 
<dt><b>-l</b></dt> 
<dd>Show details beside listed entries</dd>
</dl><dl> 
<dt><b>--sort SORT</b></dt> 
<dd>Sort on &quot;name&quot; (the default), &quot;size&quot;, &quot;time&quot;, or &quot;none&quot; to disable sorting</dd>
</dl><dl> 
<dt><b>-U</b></dt> 
<dd>Disable sorting</dd>
</dl><dl> 
<dt><b>-S</b></dt> 
<dd>Sort by file size (largest first)</dd>
</dl><dl> 
<dt><b>-t</b></dt> 
<dd>Sort by modification time (newest first)</dd>
</dl><dl> 
<dt><b>-X</b></dt> 
<dd>Sort by entry extension</dd>
</dl><h3>mkdir</h3>
<p>Creates the directories specified, which must not exist either as directories or regular files.</p> 
<pre>usage: nobodd-sh mkdir [-h] [-p] filenames [filenames ...]
</pre>
<dl> 
<dt><b>filenames</b></dt> 
<dd>The directories to create</dd>
</dl><dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>-p, --parents</b></dt> 
<dd>Create parent directories as required</dd>
</dl><h3>mv</h3>
<p>Move the specified file over the target file, if only one source is given, or move the specified files and directories into the target directory, if the target is a directory.</p> 
<pre>usage: nobodd-sh mv [-h] filenames [filenames ...] dest
</pre>
<dl> 
<dt><b>filenames</b></dt> 
<dd>The files or directories to copy</dd>
</dl><dl> 
<dt><b>dest</b></dt> 
<dd>The directory to move into or the file to replace</dd>
</dl><dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><p><b>Warning:</b></p> <p>Unlike regular <b>mv</b> there is no guarantee of atomic operation, particularly with respect to files within images.</p><h3>rm</h3>
<p>Removes the files specified. If <b>-r</b> is given, will recursively remove directories and their contents as well.</p> 
<pre>usage: nobodd-sh rm [-h] [-r] [-f] filenames [filenames ...]
</pre>
<dl> 
<dt><b>filenames</b></dt> 
<dd>The files or directories to remove</dd>
</dl><dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>-r, -R, --recursive</b></dt> 
<dd>Remove directories and their contents recursively</dd>
</dl><dl> 
<dt><b>-f, --force</b></dt> 
<dd>Do not error on non-existent arguments and never prompt</dd>
</dl><h3>rmdir</h3>
<p>Removes the directories specified, which must be empty.</p> 
<pre>usage: nobodd-sh rmdir [-h] filenames [filenames ...]
</pre>
<dl> 
<dt><b>filenames</b></dt> 
<dd>The directories to remove</dd>
</dl><dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><h3>touch</h3>
<p>Update last modified timestamps, creating any files that do not already exist.</p> 
<pre>usage: nobodd-sh touch [-h] filenames [filenames ...]
</pre>
<dl> 
<dt><b>filenames</b></dt> 
<dd>The files to create or modify the timestamps of</dd>
</dl><dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><h2>USAGE</h2>
<p>Filenames will be parsed as regular filenames unless they contain &quot;:/&quot; or &quot;:<i>N</i>/&quot; where <i>N</i> is a partition number. If so, the portion before &quot;:&quot; is treated as an image file, the <i>N</i> (if specified) as the partition within that image (the first auto-detected FAT partition is used if <i>N</i> is not specified), and the portion from &quot;/&quot; onwards as an absolute path within that partition. As such the application may be used to copy (or move) files to / from / within FAT file-systems within images.</p>
<p>For example:</p> <ul> <li><b>foo.txt</b> will be interpreted as an ordinary file in the file-system</li> <li><b>foo.img:/foo.txt</b> will be interpreted as the file <b>foo.txt</b> in the root of the first FAT partition found within the disk image <b>foo.img</b></li> <li><b>foo.img:10/foo.txt</b> will be interpreted as the file <b>foo.txt</b> in the root of the 10th partition found in the disk image <b>foo.img</b></li>
</ul><p>Please be aware that nobodd-sh does <i>not</i> perform file-locking [1]. Therefore it is <i>possible</i>, but definitely not advisable, to open the same partition in the same image in two parallel nobodd-sh processes. This is extremely likely to lead to corruption of the FAT file-system if both processes are writing to the partition. Even if one process is read-only and the other read-write, this is still not safe, as the reading process may read the wrong data, depending on what the writing process does.</p> <h2>EXAMPLES</h2>
<p>Query the current kernel command line in an image.</p> 
<pre>$ nobodd-sh cat ~/images/ubuntu-26.04.img:1/current/cmdline.txt
console=serial0,115200 multipath=off dwc_otg.lpm_enable=0 console=tty1 root=LABEL=writable rootfstype=ext4 panic=10 rootwait fixrtc
</pre>
<p>Copy the kernel command line to the local file-system, editing it with sed, and moving it back into the image:</p> 
<pre>$ nobodd-sh cp ~/images/ubuntu-26.04.img:1/current/cmdline.txt ./
$ sed -i -e 's/panic=10/panic=5/' cmdline.txt
$ nobodd-sh mv cmdline.txt ~/images/ubuntu-26.04.img:1/current/
</pre>
<p>Doing the same with the <b>cat -o</b> option with a pipe from sed:</p> 
<pre>$ nobodd-sh cp ~/images/ubuntu-26.04.img:1/current/cmdline.txt ./
$ sed -i -e 's/panic=10/panic=5/' cmdline.txt | \
  nobodd-sh cat -o ~/images/ubuntu-26.04.img:1/current/cmdline.txt
</pre>
<p>Checking the content of the current bootloader assets in the image:</p> 
<pre>$ nobodd-sh ls -l ~/images/ubuntu-26.04.img:/current/
-r--r--r--  1 root root    32503 Oct 23 13:41 bcm2710-rpi-2-b.dtb
-r--r--r--  1 root root    35330 Oct 23 13:41 bcm2710-rpi-3-b-plus.dtb
-r--r--r--  1 root root    34695 Oct 23 13:41 bcm2710-rpi-3-b.dtb
-r--r--r--  1 root root    33684 Oct 23 13:41 bcm2710-rpi-cm0.dtb
-r--r--r--  1 root root    32266 Oct 23 13:41 bcm2710-rpi-cm3.dtb
-r--r--r--  1 root root    33672 Oct 23 13:41 bcm2710-rpi-zero-2-w.dtb
-r--r--r--  1 root root    33672 Oct 23 13:41 bcm2710-rpi-zero-2.dtb
-r--r--r--  1 root root    56289 Oct 23 13:41 bcm2711-rpi-4-b.dtb
-r--r--r--  1 root root    56293 Oct 23 13:41 bcm2711-rpi-400.dtb
-r--r--r--  1 root root    39913 Oct 23 13:41 bcm2711-rpi-cm4-io.dtb
-r--r--r--  1 root root    56810 Oct 23 13:41 bcm2711-rpi-cm4.dtb
-r--r--r--  1 root root    53510 Oct 23 13:41 bcm2711-rpi-cm4s.dtb
-r--r--r--  1 root root    78638 Oct 23 13:41 bcm2712-d-rpi-5-b.dtb
-r--r--r--  1 root root    78642 Oct 23 13:41 bcm2712-rpi-5-b.dtb
-r--r--r--  1 root root    78598 Oct 23 13:41 bcm2712-rpi-500.dtb
-r--r--r--  1 root root    79591 Oct 23 13:41 bcm2712-rpi-cm5-cm4io.dtb
-r--r--r--  1 root root    79657 Oct 23 13:41 bcm2712-rpi-cm5-cm5io.dtb
-r--r--r--  1 root root    79632 Oct 23 13:41 bcm2712-rpi-cm5l-cm4io.dtb
-r--r--r--  1 root root    79698 Oct 23 13:41 bcm2712-rpi-cm5l-cm5io.dtb
-r--r--r--  1 root root    78646 Oct 23 13:41 bcm2712d0-rpi-5-b.dtb
-r--r--r--  1 root root      132 Oct 23 13:41 cmdline.txt
-r--r--r--  1 root root 78601311 Oct 23 13:41 initrd.img
dr-xr-xr-x  2 root root        0 Jan  1  1970 overlays
-r--r--r--  1 root root        5 Oct 23 13:41 state
-r--r--r--  1 root root 13783000 Oct 23 13:41 vmlinuz
</pre>
<h2>SEE ALSO</h2>
<p><b>nobodd-prep(1) &lt;https://manpages.ubuntu.com/manpages/noble/en/man1/nobodd-prep.1.html&gt;</b>, <b>nobodd-tftpd(1) &lt;https://manpages.ubuntu.com/manpages/noble/en/man1/nobodd-tftpd.1.html&gt;</b>, <b><a href="/docs/linux/man/1-nbd-server/">nbd-server</a>(1) &lt;https://manpages.ubuntu.com/manpages/noble/en/man1/nbd-server.1.html&gt;</b></p> <h2>BUGS</h2>
<p>Please report bugs at: &lt;https://github.com/waveform80/nobodd/issues&gt;</p>
<dl> 
<dt>[1]</dt> 
<dd>For all the reasons that one should generally avoid file-locking on Linux; see On the Brokenness of File Locking &lt;https://0pointer.de/blog/projects/locking.html&gt; for more</dd>
</dl> <h2>Author</h2>
<p>Dave Jones</p> <h2>Copyright</h2>
<p>2023-2026 Dave Jones</p>

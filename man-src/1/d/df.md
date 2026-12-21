---

title: "df(1)"
name: "df"
section: "1"
letter: "d"
url: "/docs/linux/man/1-df/"
description: "df – report file system space usage"
---

<p>df – report file system space usage</p> <h2>SYNOPSIS</h2>
<pre><code>df [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents the GNU version of <b>df</b>. <b>df</b> displays the amount of space available on the file system containing each file name argument. If no file name is given, the space available on all currently mounted file systems is shown. Space is shown in 1K blocks by default, unless the environment variable POSIXLY_CORRECT is set, in which case 512-byte blocks are used.</p>
<p>If an argument is the absolute file name of a device node containing a mounted file system, <b>df</b> shows the space available on that file system rather than on the file system containing the device node. This version of <b>df</b> cannot show the space available on unmounted file systems, because on most kinds of systems doing so requires non-portable intimate knowledge of file system structures.</p> <h2>OPTIONS</h2>
<p>Show information about the file system on which each FILE resides, or all file systems by default.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-a, --all</b></dt> 
<dd>include pseudo, duplicate, inaccessible file systems</dd> 
<dt><b>-B, --block-size=SIZE</b></dt> 
<dd>scale sizes by SIZE before printing them; see SIZE format below; E.g., '-BM' prints sizes in units of 1,048,576 bytes</dd> 
<dt><b>-h, --human-readable</b></dt> 
<dd>print sizes in powers of 1024 (e.g., 1023M)</dd> 
<dt><b>-H, --si</b></dt> 
<dd>print sizes in powers of 1000 (e.g., 1.1G)</dd> 
<dt><b>-i, --inodes</b></dt> 
<dd>list inode information instead of block usage</dd> 
<dt><b>-k</b></dt> 
<dd>like <b>--block-size</b>=<i>1K</i></dd> 
<dt><b>-l, --local</b></dt> 
<dd>limit listing to local file systems</dd> 
<dt><b>--no-sync</b></dt> 
<dd>do not invoke sync before getting usage info (default)</dd> 
<dt><b>--output[=FIELD_LIST]</b></dt> 
<dd>use the output format defined by FIELD_LIST, or print all fields if FIELD_LIST is omitted</dd> 
<dt><b>-P, --portability</b></dt> 
<dd>use the POSIX output format</dd> 
<dt><b>--sync</b></dt> 
<dd>invoke sync before getting usage info</dd> 
<dt><b>--total</b></dt> 
<dd>elide all entries insignificant to available space, and produce a grand total</dd> 
<dt><b>-t, --type=TYPE</b></dt> 
<dd>limit listing to file systems of type TYPE</dd> 
<dt><b>-T, --print-type</b></dt> 
<dd>print file system type</dd> 
<dt><b>-x, --exclude-type=TYPE</b></dt> 
<dd>limit listing to file systems not of type TYPE</dd> 
<dt><b>-v</b></dt> 
<dd>(ignored)</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>Display values are in units of the first available SIZE from <b>--block-size</b>, and the DF_BLOCK_SIZE, BLOCK_SIZE and BLOCKSIZE environment variables. Otherwise, units default to 1024 bytes (or 512 if POSIXLY_CORRECT is set).</p>
<p>The SIZE argument is an integer and optional unit (example: 10K is 10*1024). Units are K,M,G,T,P,E,Z,Y,R,Q (powers of 1024) or KB,MB,... (powers of 1000). Binary prefixes can be used, too: KiB=K, MiB=M, and so on.</p>
<p>FIELD_LIST is a comma-separated list of columns to be included. Valid field names are: 'source', 'fstype', 'itotal', 'iused', 'iavail', 'ipcent', 'size', 'used', 'avail', 'pcent', 'file' and 'target' (see info page).</p> <h2>AUTHOR</h2>
<p>Written by Torbjorn Granlund, David MacKenzie, and Paul Eggert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/df&gt; <br/> or available locally via: info '(coreutils) df invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>

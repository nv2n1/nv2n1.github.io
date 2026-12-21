---

title: "dd(1)"
name: "dd"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dd/"
description: "dd – convert and copy a file"
---

<p>dd – convert and copy a file</p> <h2>SYNOPSIS</h2>
<pre><code>dd [OPERAND]...
  
  dd OPTION</code></pre><h2>DESCRIPTION</h2>
<p>Copy a file, converting and formatting according to the operands.</p>
<dl> 
<dt><b>bs=BYTES</b></dt> 
<dd>read and write up to BYTES bytes at a time (default: 512); overrides ibs and obs</dd> 
<dt><b>cbs=BYTES</b></dt> 
<dd>convert BYTES bytes at a time</dd> 
<dt><b>conv=CONVS</b></dt> 
<dd>convert the file as per the comma separated symbol list</dd> 
<dt><b>count=N</b></dt> 
<dd>copy only N input blocks</dd> 
<dt><b>ibs=BYTES</b></dt> 
<dd>read up to BYTES bytes at a time (default: 512)</dd> 
<dt><b>if=FILE</b></dt> 
<dd>read from FILE instead of standard input</dd> 
<dt><b>iflag=FLAGS</b></dt> 
<dd>read as per the comma separated symbol list</dd> 
<dt><b>obs=BYTES</b></dt> 
<dd>write BYTES bytes at a time (default: 512)</dd> 
<dt><b>of=FILE</b></dt> 
<dd>write to FILE instead of standard output</dd> 
<dt><b>oflag=FLAGS</b></dt> 
<dd>write as per the comma separated symbol list</dd> 
<dt><b>seek=N</b></dt> 
<dd>(or oseek=N) skip N obs sized output blocks</dd> 
<dt><b>skip=N</b></dt> 
<dd>(or iseek=N) skip N ibs sized input blocks</dd> 
<dt><b>status=LEVEL</b></dt> 
<dd>The LEVEL of information to print to standard error; 'none' suppresses everything but error messages, 'noxfer' suppresses the final transfer statistics, 'progress' shows periodic transfer statistics</dd>
</dl>
<p>N and BYTES may be followed by the following multiplicative suffixes: c=1, w=2, b=512, kB=1000, K=1024, MB=1000*1000, M=1024*1024, xM=M, GB=1000*1000*1000, G=1024*1024*1024, and so on for T, P, E, Z, Y, R, Q. Binary prefixes can be used, too: KiB=K, MiB=M, and so on. If N ends in 'B', it counts bytes not blocks.</p>
<p>Each CONV symbol may be:</p>
<dl> 
<dt>ascii</dt> 
<dd>from EBCDIC to ASCII</dd> 
<dt>ebcdic</dt> 
<dd>from ASCII to EBCDIC</dd> 
<dt>ibm</dt> 
<dd>from ASCII to alternate EBCDIC</dd> 
<dt>block</dt> 
<dd>pad newline-terminated records with spaces to cbs-size</dd> 
<dt>unblock</dt> 
<dd>replace trailing spaces in cbs-size records with newline</dd> 
<dt>lcase</dt> 
<dd>change upper case to lower case</dd> 
<dt>ucase</dt> 
<dd>change lower case to upper case</dd> 
<dt>sparse</dt> 
<dd>try to seek rather than write all-NUL output blocks</dd> 
<dt>swab</dt> 
<dd>swap every pair of input bytes</dd> 
<dt>sync</dt> 
<dd>pad every input block with NULs to ibs-size; when used with block or unblock, pad with spaces rather than NULs</dd> 
<dt>excl</dt> 
<dd>fail if the output file already exists</dd> 
<dt>nocreat</dt> 
<dd>do not create the output file</dd> 
<dt>notrunc</dt> 
<dd>do not truncate the output file</dd> 
<dt>noerror</dt> 
<dd>continue after read errors</dd> 
<dt>fdatasync</dt> 
<dd>physically write output file data before finishing</dd> 
<dt>fsync</dt> 
<dd>likewise, but also write metadata</dd>
</dl>
<p>Each FLAG symbol may be:</p>
<dl> 
<dt>append</dt> 
<dd>append mode (makes sense only for output; conv=notrunc suggested)</dd> 
<dt>direct</dt> 
<dd>use direct I/O for data</dd> 
<dt>directory</dt> 
<dd>fail unless a directory</dd> 
<dt>dsync</dt> 
<dd>use synchronized I/O for data</dd> 
<dt>sync</dt> 
<dd>likewise, but also for metadata</dd> 
<dt>fullblock</dt> 
<dd>accumulate full blocks of input (iflag only)</dd> 
<dt>nonblock</dt> 
<dd>use non-blocking I/O</dd> 
<dt>noatime</dt> 
<dd>do not update access time</dd> 
<dt>nocache</dt> 
<dd>Request to drop cache. See also oflag=sync</dd> 
<dt>noctty</dt> 
<dd>do not assign controlling terminal from file</dd> 
<dt>nofollow</dt> 
<dd>do not follow symlinks</dd>
</dl>
<p>Sending a USR1 signal to a running 'dd' process makes it print I/O statistics to standard error and then resume copying.</p>
<p>Options are:</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Paul Rubin, David MacKenzie, and Stuart Kemp.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/dd&gt; <br/> or available locally via: info '(coreutils) dd invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>

---

title: "shtool-rotate(1)"
name: "shtool-rotate"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shtool-rotate/"
description: "shtool-rotate – GNU shtool log file rotation"
---

<p>shtool-rotate – GNU shtool log file rotation</p> <h2>SYNOPSIS</h2>
<pre><code>shtool rotate [-v|--verbose] [-t|--trace] [-f|--force] [-n|--num-files count] [-s|--size size] [-c|--copy] [-r|--remove] [-a|--archive-dir dir] [-z|--compress [tool:]level] [-b|--background] [-d|--delay] [-p|--pad len] [-m|--mode mode] [-o|--owner owner] [-g|--group group] [-M|--migrate cmd] [-P|--prolog cmd] [-E|--epilog cmd] file [file ...]</code></pre><h2>DESCRIPTION</h2>
<p>This command rotates a logfile <i>file</i> by subsequently creating up to <i>count</i> (optionally compressed) archive files of it. Archive files are named &quot;<i>file</i>.<i>number</i>[<i>compress-suffix]</i>&quot; where <i>number</i> is the version number, 0 being the newest and &quot;<i>count</i>-1&quot; the oldest.</p>
<p>A rotation step consists of the following steps</p>
<p>1. remove last archive file 2. shift archive file numbers 3. create archive file 0 from <i>file</i> 4. truncate/recreate <i>file</i></p> <h2>OPTIONS</h2>
<p>The following command line options are available.</p>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Display some processing information.</dd> 
<dt><b>-t</b>, <b>--trace</b></dt> 
<dd>Enable the output of the essential shell commands which are executed.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Force silent creation of archive directory if it does not exists. Also skip missing intermediate logfiles in the rotation step. Default is to exit with error in both cases. FIXME</dd> 
<dt><b>-n</b>, <b>--num-files</b> <i>count</i></dt> 
<dd>Create <i>count</i> archive files. Default is 10.</dd> 
<dt><b>-s</b>, <b>--size</b> <i>size</i></dt> 
<dd>Only rotate if logfile exceeds <i>size</i>. The argument <i>size</i> can be specified also with the trailing units &quot;K&quot; (kilo), &quot;M&quot; (mega) or &quot;G&quot; (giga). The &quot;prolog&quot; and &quot;epilog&quot; are only executed if rotation actually takes place.</dd> 
<dt><b>-c</b>, <b>--copy</b></dt> 
<dd>Copy <i>file</i> to archive then truncate original. The default is to move <i>file</i> to archive. <p>Unless an application reopens its logfile it will continue to write to the same file. In the default move case the application will write to the archive which it had previously opened as <i>file</i>. In the copy case the application will write to the original <i>file</i>. The drawback of the copy approach is that logfile entries are lost when they are written to <i>file</i> between the execution of the copy and the truncation operation. The drawback of the move approach is that the application needs to detect the move or must be triggered to reopen its log (i.e. through epilog).</p> </dd> 
<dt><b>-r</b>, <b>--remove</b></dt> 
<dd>Removes <i>file</i> after rotation instead of providing a new empty file.</dd> 
<dt><b>-a</b>, <b>--archive-dir</b> <i>dir</i></dt> 
<dd>Specify the archive directory. Default is to create archives in the same directory as <i>file</i> is located.</dd> 
<dt><b>-z</b>, <b>--compress</b> [<i>tool</i>:]<i>level</i></dt> 
<dd>Enables compression of archive files with compression level <i>level</i> By default, the tools <b><a href="/docs/linux/man/1-bzip2/">bzip2</a></b>(1), <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1) and <b><a href="/docs/linux/man/1-compress/">compress</a></b>(1) are searched for in $PATH, but one also can override this by prefixing the compression level with one of the three particular tool names.</dd> 
<dt><b>-b</b>, <b>--background</b></dt> 
<dd>Enable background compression.</dd> 
<dt><b>-d</b>, <b>--delay</b></dt> 
<dd>Delays the compression of archive file number 0. This is useful if ``<b>-c</b>'' is not used, because an application might continue to write to archive file 0 through an already open file handle.</dd> 
<dt><b>-p</b>, <b>--pad</b> <i>len</i></dt> 
<dd>Enables padding with leading zeros in the <i>number</i> part of the filename &quot;<i>file</i>.<i>number</i><i>compress-suffix</i>&quot;. The default padding <i>len</i> is 1. This is interesting if more than 10 archive files are used, because it leads to still sorted directory listings.</dd> 
<dt><b>-m</b>, <b>--mode</b> <i>mode</i></dt> 
<dd>The file mode applied to the created files, see <b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1). Setting mode to &quot;-&quot; skips this step and leaves the operating system default which is usually based on <b><a href="/docs/linux/man/1-umask/">umask</a></b>(1). Some file modes require superuser privileges to be set. Default is 0755.</dd> 
<dt><b>-o</b>, <b>--owner</b> <i>owner</i></dt> 
<dd>The file owner name or id applied to the created files, see <b><a href="/docs/linux/man/1-chown/">chown</a></b>(1). This option requires superuser privileges to execute. Default is to skip this step and leave the operating system default which is usually based on the executing uid or the parent setuid directory.</dd> 
<dt><b>-g</b>, <b>--group</b> <i>group</i></dt> 
<dd>The file group name or id applied to the created files, see <b><a href="/docs/linux/man/1-chgrp/">chgrp</a></b>(1). This option requires superuser privileges to execute to the fullest extend, otherwise the choice of <i>group</i> is limited on most operating systems. Default is to skip this step and leave the operating system default which is usually based on the executing gid or the parent setgid directory.</dd> 
<dt><b>-M</b>, <b>--migrate</b> <i>cmd</i></dt> 
<dd>Execute a &quot;migration&quot; command just before the archive file number <i>count</i>-1 is removed from the filesystem. The specified <i>cmd</i> receives the archive filename as command line argument.</dd> 
<dt><b>-P</b>, <b>--prolog</b> <i>cmd</i></dt> 
<dd>Execute a &quot;prolog&quot; command before the rotation step. Useful in conjunction with <b>-s</b>.</dd> 
<dt><b>-E</b>, <b>--epilog</b> <i>cmd</i></dt> 
<dd>Execute a &quot;epilog&quot; command after the rotation step. Useful in conjunction with <b>-s</b>.</dd>
</dl> <h2>EXAMPLE</h2>
<pre> #   shell script
 shtool rotate -n10 -s1M -zbzip2:9 -d -r /var/log/ap.access.log
 shtool rotate -n5 -s128K -zbzip2:9 -d -r /var/log/ap.error.log
 apachectl graceful
</pre> <h2>HISTORY</h2>
<p>The <b>GNU shtool</b> <b>rotate</b> command was originally written by Ralf S. Engelschall &lt;rse@engelschall.com&gt; in 2001 for <b>GNU shtool</b>. Its development was prompted by the need to have a flexible logfile rotation facility in the <b>OpenPKG</b> project.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-shtool/">shtool</a></b>(1), BSD <b>newsyslog</b>(8).</p>

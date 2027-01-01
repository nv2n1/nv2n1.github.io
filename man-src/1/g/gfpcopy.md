---
title: "gfpcopy(1)"
name: "gfpcopy"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfpcopy/"
description: "gfpcopy – copy Gfarm files in parallel"
---

<p>gfpcopy – copy Gfarm files in parallel</p> <h2>SYNOPSIS</h2>
<pre><code>gfpcopy [-nqvdpPU] [-X regexp] [-S source-domainname] [-h source-hostfile] [-D destination-domainname] [-H destination-hostfile] [-j num-of-processes] [-J num-of-processes] [-M limit-byte] [-z minimum-byte] [-Z maximum-byte] [-w way-of-scheduling] [-W kilobytes-for-threshold] [-s KB/s-to-simulate] [-F num-for-readahead] [-b bufsize] [-f] [-e] [-k] source-path destination-path</code></pre><h2>DESCRIPTION</h2>
<p><b>gfpcopy</b> copies files in parallel.</p>
<p>When the <i>source-path</i> is a directory, files under the directory will be copied recursively.</p>
<p>When the <i>destination-path</i> does not exist, the directory is created. When the <i>destination-path</i> exists, a directory of the same name as the <i>source-path</i> is created under the <i>destination-path</i>.</p>
<p>A set of source/destination hosts can be specified by a domain name and/or a hostlist file. When both a domain name and a hostlist file are specified, a set of hosts is determined by both conditions. When a set of source hosts is specified, only files stored on the source hosts are copied.</p>
<p><b>gfpcopy</b> also retrieves the directory entries in parallel.</p> <h2>SOURCE PATH</h2>
<p><i>source-path</i> must be one of the following formats. Files on HPSS cannot be copied.</p>
<p><i>path-name</i></p>
<p>is a relative path or an absolute path of a local file system. When the path is a mount point on gfarm2fs, files are copied without passing through the gfarm2fs.</p>
<p><i>gfarm:...</i></p>
<p>is a Gfarm URL.</p>
<p><i>file:...</i></p>
<p>is an URL of a local file system.</p> <h2>DESTINATION PATH</h2>
<p><i>destination-path</i> must be one of the following formats.</p>
<p><i>path-name</i></p>
<p>is a relative path or an absolute path of a local file system. When the path is a mount point on gfarm2fs, files are copied without passing through the gfarm2fs.</p>
<p><i>gfarm:...</i></p>
<p>is a Gfarm URL of a directory.</p>
<p><i>file:...</i></p>
<p>is an URL of a directory on a local file system.</p>
<p><i>hpss:...</i></p>
<p>is an URL of a directory on HPSS. If the same directory as the <i>source-path</i> exists under this directory, the <i>source-path</i> cannot be copied. The differential copy is not supported for HPSS. Relative path such as &quot;hpss:&quot;. and &quot;hpss:dir&quot; can be specified.</p> <h2>GFPCOPY OPTIONS</h2>
<p>These are options only for <b>gfpcopy</b>.</p>
<p><b>-b</b> <i>bufsize</i></p>
<p>Specifies the buffer size in bytes to copy.</p><p>The default value is 64 KiB (64 * 1024).</p> <p><b>-f</b></p>
<p>With the -f option, existing files will be overwritten when the size is different or the modification time (mtime) is different from the source file.</p><p>Without the -f option, existing files will be overwritten when they are older than the corresponding source files in the modification time.</p> <p><b>-e</b></p>
<p>Skips existing files in order to execute gfpcopy simultaneously.</p>
<p><b>-k</b></p>
<p>Does not copy symbolic links.</p> <h2>COMMON OPTIONS</h2>
<p>The following options are common options for <b>gfprep</b> and <b>gfpcopy</b>.</p>
<p><b>-X</b> <i>regexp</i></p>
<p>Skips files matched by the pattern of <i>regexp</i>. When multiple patterns need to be specified, specify -X options multiple times.</p>
<p><b>-S</b> <i>source-domainname</i></p>
<p>Creates file replicas or copies files only stored on the hosts in the specified domain name.</p>
<p><b>-h</b> <i>source-hostfile</i></p>
<p>Creates file replicas or copies files only stored on the hosts listed in the specified hostfile. The <i>source-hostfile</i> consists of a file system node name on each line.</p><p>If ``-'' is specified, standard input is used to read the host list.</p> <p><b>-L</b></p>
<p>Creates file replicas or copies files from the hosts specified by the -S or -h option.</p>
<p><b>-D</b> <i>destination-domainname</i></p>
<p>Specifies the domain name for destination.</p><p>If neither this nor the <b>-H</b> option is specified, replicas may be copied to any available host.</p> <p><b>-H</b> <i>destination-hostfile</i></p>
<p>Specifies a file which describes hostnames for destination. The <i>destination-hostfile</i> consists of a file system node name on each line.</p><p>If ``-'' is specified, standard input is used to read the host list.</p> <p><b>-j</b> <i>num-of-processes</i></p>
<p>Specifies the maximum number of processes to create file replicas (or copy files) simultaneously.</p><p>The default value is the parameter of client_parallel_copy in gfarm2.conf. (see man gfarm2.conf)</p>
<p>The maximum number of process per file system node for source or destination is the number of CPUs (see man <b>gfhost</b>).</p> <p><b>-J</b> <i>num-of-processes</i></p>
<p>Specifies the number of processes to retrieve directory entries in parallel.</p><p>The default value is 8.</p> <p><b>-M</b> <i>total-byte</i></p>
<p>Specifies the total file size in bytes to replicate or copy. This option is useful to increase the available capacity by moving the specified bytes of files.</p><p>The default value is unlimited.</p> <p><b>-z</b> <i>minimum-byte</i></p>
<p>Specifies the minimum file size in bytes to replicate or copy. This option is useful not to replicate or copy small files.</p><p>The default value is unlimited.</p> <p><b>-Z</b> <i>maximum-byte</i></p>
<p>Specifies the maximum file size in bytes to replicate or copy. This option is useful not to replicate or copy large files.</p><p>The default value is unlimited.</p> <p><b>-w</b> <i>way-of-scheduling</i></p>
<p>Specifies a scheduling method. ``noplan'' replicates/copies while finding files. ``greedy'' schedules greedily the order of replication/copy beforehand.</p><p>The default behavior is ``noplan''.</p>
<p>``greedy'' scheduling cannot use with the -N option and -m option.</p> <p><b>-W</b> <i>kibibytes</i></p>
<p>Specifies a threshold size/cost(KiB) to flat costs of Connections. A Connection means a scheduling information to assign files per a child-process</p><p>This option is effective with -w greedy.</p>
<p>The default value is 50*1024 KiB (50 MiB).</p> <p><b>-I</b> <i>sec-to-update</i></p>
<p>Specifies the interval in seconds to collect load average and available capacity.</p><p>Default is 300 seconds.</p> <p><b>-B</b></p>
<p>Gfarm 2.6.16 or later does not select high loaded file system nodes. This option disables this feature.</p><p>High loaded node is defined by having more CPU load than schedule_busy_load_thresh * number of CPUs. For details of schedule_busy_load_thresh, refer to a manual page of gfarm2.conf.</p> <p><b>-U</b></p>
<p>Disables checking the available disk space of the selected node every time.</p>
<p><b>-F</b> <i>num-of-dirents</i></p>
<p>Specifies the number of readahead entries to retrieve the directory entries.</p><p>The default value is 10000.</p> <p><b>-s</b> <i>kilobytes-per-second</i></p>
<p>Specifies a throughput(KB/s) to simulate the replication/copy, and does nothing (gets file information only).</p>
<p><b>-n</b></p>
<p>Does nothing.</p>
<p><b>-p</b></p>
<p>Reports the total performance information.</p>
<p><b>-P</b></p>
<p>Reports the performance information for each file and all files.</p>
<p><b>-q</b></p>
<p>Suppresses non-error messages.</p>
<p><b>-v</b></p>
<p>Displays verbose output.</p>
<p><b>-d</b></p>
<p>Displays debug output.</p>
<p><b>-?</b></p>
<p>Displays a list of command options.</p> <h2>EXAMPLES</h2>
<p>To copy files under the directory recursively.</p>
 <pre>$ gfpcopy gfarm:///dir file:///tmp/dir</pre>  <pre>$ gfpcopy file:///tmp/dir gfarm:///dir</pre>  <pre>$ gfpcopy gfarm:///dir1 gfarm:///dir2</pre>  <pre>$ gfpcopy gfarm:///dir hpss:///tmp/dir</pre>  <pre>$ cd /mnt/gfarm2fs
$ gfpcopy dir /tmp/dir</pre> <p>To copy a file.</p>
 <pre>$ gfpcopy gfarm:///dir/file file:///dir</pre>  <pre>$ cd /mnt/gfarm2fs
$ gfpcopy file /tmp/dir</pre> <h2>NOTES</h2>
<p>To retrieve the directory entries efficiently, it is better to execute <b>gfpcopy</b> command near the metadata server. When you need to execute <b>gfpcopy</b> command far from the metadata server, increase the parallelism by the -j and -J options.</p> <h2>SEE ALSO</h2>
<p><b>gfprep</b>(1), <b>gfreg</b>(1), <b>gfexport</b>(1), <b>gfarm2.conf</b>(5)</p>

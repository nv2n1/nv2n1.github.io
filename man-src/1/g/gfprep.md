---
title: "gfprep(1)"
name: "gfprep"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfprep/"
description: "gfprep – replicate Gfarm files in parallel"
---

<p>gfprep – replicate Gfarm files in parallel</p> <h2>SYNOPSIS</h2>
<pre><code>gfprep [-nqvdpPBU] [-mx] [-X regexp] [-S source-domainname] [-h source-hostfile] [-D destination-domainname] [-H destination-hostfile] [-j num-of-processes] [-J num-of-processes] [-M total-byte] [-z minimum-byte] [-Z maximum-byte] [-w way-of-scheduling] [-W kilobytes-for-threshold] [-s KB/s-to-simulate] [-F num-for-readahead] [-I sec-to-update] [-N num-of-replicas] path</code></pre><h2>DESCRIPTION</h2>
<p><b>gfprep</b> creates replicas of Gfarm files in parallel.</p>
<p>When the <i>path</i> specifies a directory, files under the directory will be replicated recursively.</p>
<p><i>Path</i> can be specified by a Gfarm URL or a path on a mount point of gfarm2fs.</p>
<p>A set of source/destination hosts can be specified by a domain name and/or a hostlist file. When both a domain name and a hostlist file are specified, a set of hosts is determined by both conditions. When a set of source hosts is specified, only files stored on the source hosts are replicated.</p>
<p>Less busy file system nodes will be selected for source or destination. The maximum number of parallel replications/copies per host is the number of CPUs. Please see the manual page of <b>gfhost</b> for information about the number of CPUs.</p>
<p><b>gfprep</b> also retrieves the directory entries in parallel.</p> <h2>GFPREP OPTIONS</h2>
<p>These are options only for <b>gfprep</b>.</p>
<p><b>-N</b> <i>num-of-replicas</i></p>
<p>Specifies the required number of file replicas. If there are a sufficient number of replicas in the destination hosts, neither any copying nor any removal will be done.</p><p>If this option is not specified, -N 1 is assumed.</p> <p><b>-x</b></p>
<p>Removes extra file replicas when a set of destination nodes has more file replicas than specified by the -N option.</p>
<p><b>-m</b></p>
<p>Migrates file replicas from a set of source nodes to destination nodes. When specifying twice like -mm, it leaves the source file replica.</p><p>This option requires at least one of -S, -h, -D, and -H options.</p>
<p>This option and the -N option are mutually exclusive.</p> <h2>COMMON OPTIONS</h2>
<p>There are several common options with <b>gfprep</b>. (see man <b>gfpcopy</b>)</p> <h2>EXAMPLES</h2>
<p>To replicate files under the directory recursively.</p>
 <pre>$ gfprep -N 3 gfarm:///dir</pre>  <pre>$ cd /mnt/gfarm2fs
$ gfprep -N 3 dir</pre> <p>To replicate a file or remove surplus replicas of the file.</p>
 <pre>$ gfprep -N 3 -x gfarm:///dir/file</pre> <p>To migrate replicas from gfsd1.example.com to other nodes.</p>
 <pre>$ gfprep -m -S gfsd1.example.com gfarm:///</pre> <h2>NOTES</h2>
<p>When the -L or -m option is not specified, a source node is not always selected within a set of specified source file system nodes.</p>
<p>It is better to execute <b>gfprep</b> command near the metadata server. When you need to execute <b>gfprep</b> command far from the metadata server, increase the parallelism by the -j and -J options.</p> <h2>SEE ALSO</h2>
<p><b>gfrep</b>(1), <b>gfpcopy</b>(1), <b>gfhost</b>(1), <b>gfarm2.conf</b>(5)</p>

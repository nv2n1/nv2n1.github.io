---
title: "gfrep(1)"
name: "gfrep"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfrep/"
description: "gfrep – replicate Gfarm files"
---

<p>gfrep – replicate Gfarm files</p> <h2>SYNOPSIS</h2>
<pre><code>gfrep [-mnqvx] [-S source-domainname] [-D destination-domainname] [-h source-hostfile] [-H destination-hostfile] [-N num-of-replicas] [-j num-of-threads] path...</code></pre><h2>DESCRIPTION</h2>
<p><b>gfrep</b> creates specified number of replicas of Gfarm files specified by the <i>path</i> to specified set of destination hosts. When set of source hosts are specified, only files stored on the set of source hosts are replicated. A set of hosts can be specified by a domain name and/or a host file. When both a domain name and a host file are specified, a set of hosts is determined by both conditions.</p>
<p>If the <i>path</i> parameter is a directory, files under the directory will be copied recursively.</p> <h2>OPTIONS</h2>
<p><b>-S</b> <i>source-domainname</i></p>
<p>Specifies the domain name of source filesystem nodes from which replicas will be copied.</p>
<p><b>-D</b> <i>destination-domainname</i></p>
<p>Specifies the domain name of destination filesystem nodes to which replicas will be copied.</p><p>If neither this nor the <b>-H</b> option is specified, replicas may be copied to any available host.</p> <p><b>-h</b> <i>source-hostfile</i></p>
<p>Specifies a file which describes hostnames of source filesystem nodes from which the replica will be made. The <i>source-hostfile</i> consists of a filesystem node name on each line.</p><p>if ``-'' is specified, standard input is used to read the host list.</p> <p><b>-H</b> <i>destination-hostfile</i></p>
<p>Specifies a file which describes hostnames of destination filesystem nodes on which the replica will be made. The <i>destination-hostfile</i> consists of a filesystem node name on each line.</p><p>if ``-'' is specified, standard input is used to read the host list.</p> <p><b>-N</b> <i>num-of-replicas</i></p>
<p>Specifies the required number of file replicas, counting already existing ones. If there are a sufficient number of replicas in the destination hosts, neither any copying nor any removal will be done.</p><p>If this option is not specified, <b>-N 1</b> is assumed.</p> <p><b>-j</b> <i>num-of-threads</i></p>
<p>Specifies the number of threads to create file replicas simultaneously. This option is only available when compiled by an OpenMP C compiler. By default, it will be the smallest among the number of total files, the number of source hosts, and the number of destination hosts.</p>
<p><b>-m</b></p>
<p>Lets gfrep command do a migrate/move, instead of doing replication.</p>
<p><b>-x</b></p>
<p>Removes file replicas when a set of destination nodes has more file replicas than specified.</p>
<p><b>-n</b></p>
<p>Displays files to be replicated, but does nothing.</p>
<p><b>-q</b></p>
<p>Suppresses non-error messages.</p>
<p><b>-v</b></p>
<p>Displays verbose output.</p>
<p><b>-?</b></p>
<p>Displays a list of command options.</p> <h2>BUGS</h2>
<p>A source host is not always selected within a set of source hosts.</p>

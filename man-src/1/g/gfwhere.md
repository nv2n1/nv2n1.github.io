---
title: "gfwhere(1)"
name: "gfwhere"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfwhere/"
description: "gfwhere – print replica locations"
---

<p>gfwhere – print replica locations</p> <h2>SYNOPSIS</h2>
<pre><code>gfwhere [options] path...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gfwhere</b> command prints hostnames of filesystem nodes which hold replicas of the specified files.</p> <h2>OPTIONS</h2>
<p><b>-a</b></p>
<p>Displays information of all replicas. This is similar to specifying the <b>-dio</b> options.</p>
<p><b>-d</b></p>
<p>Displays replicas on filesystem nodes which are currently down as well.</p>
<p><b>-F</b></p>
<p>Displays the following indicators just after each hostname. If the replica has been logically removed, but may still remain phisically, &quot;;&quot; and the replica's generation number are displayed. If the replica is incomplete because it's in the midst of replication, &quot;?&quot; is displayed. If the host is currently down, &quot;-&quot; is displayed.</p>
<p><b>-h</b> <i>host</i></p>
<p>Only displays files stored on the specified host. When the -h option is specified multiple times, it displays files stored on all specified hosts. When the host A and host B are specified, it displays files stored on both host A and host B. The -h option can be specified up to three times.</p>
<p><b>-i</b></p>
<p>Displays incomplete replicas which are in the midst of replication.</p>
<p><b>-l</b></p>
<p>Displays in long format as follows.</p><p>This displays one hostname in each line.</p>
<p>If <b>-o</b> option or <b>-a</b> option is specified, this displays the generation number of the replica after the hostname.</p>
<p>If <b>-d</b> option or <b>-a</b> option is specified, this displays an indicator which shows whether this host is down (d) or up (-) at next column.</p>
<p>If <b>-i</b> option or <b>-a</b> option is specified, this displays an indicator which shows whether this replica is incomplete (i) or not (-) at next column. In the former case, this replica is in the midst of replication.</p>
<p>If <b>-o</b> option or <b>-a</b> option is specified, this displays an indicator which shows whether this replica is obsolete (o) or not (-) at next column. In the former case, this replica has been logicall removed.</p> <p><b>-m</b> <i>N</i></p>
<p>Only displays files having less than or equal to N replicas and having greater than 0 bytes.</p>
<p><b>-o</b></p>
<p>Displays obsolete replicas which has been logically removed, but may still remain phisically.</p>
<p><b>-r, -R</b></p>
<p>Displays subdirectories recursively.</p>
<p><b>-?</b></p>
<p>Displays a list of command options.</p>

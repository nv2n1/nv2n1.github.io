---
title: "rtstat(8)"
name: "rtstat"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rtstat/"
description: "lnstat – unified Linux network statistics"
---

<p>lnstat – unified Linux network statistics</p> <h2>SYNOPSIS</h2>
<pre><code>lnstat [options]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>lnstat</b> command.</p>
<p><b>lnstat</b> is a generalized and more feature-complete replacement for the old rtstat program. It is commonly used to periodically print a selection of statistical values exported by the kernel. In addition to routing cache statistics, it supports any kind of statistics the Linux kernel exports via a file in /proc/net/stat/.</p>
<p>Each file in /proc/net/stat/ contains a header line listing the column names. These names are used by <b>lnstat</b> as keys for selecting which statistics to print. For every CPU present in the system, a line follows which lists the actual values for each column of the file. <b>lnstat</b> sums these values up (which in fact are counters) before printing them. After each interval, only the difference to the last value is printed.</p>
<p>Files and columns may be selected by using the <b>-f</b> and <b>-k</b> parameters. By default, all columns of all files are printed.</p> <h2>OPTIONS</h2>
<p>lnstat supports the following options.</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Show version of program.</dd> 
<dt><b>-c, --count &lt;count&gt;</b></dt> 
<dd>Print &lt;count&gt; number of intervals.</dd> 
<dt><b>-d, --dump</b></dt> 
<dd>Dump list of available files/keys.</dd> 
<dt><b>-f, --file &lt;file&gt;</b></dt> 
<dd>Statistics file to use, may be specified multiple times. By default all files in /proc/net/stat are scanned.</dd> 
<dt><b>-i, --interval &lt;intv&gt;</b></dt> 
<dd>Set interval to 'intv' seconds.</dd> 
<dt><b>-j, --json</b></dt> 
<dd>Display results in JSON format.</dd> 
<dt><b>-k, --keys k,k,k,...</b></dt> 
<dd>Display only keys specified. Each key <b>k</b> is of the form <b>[file:]key</b>. If <b>&lt;file&gt;</b> is given, the search for the given key is limited to that file. Otherwise the first file containing the searched key is used.</dd> 
<dt><b>-s, --subject [0-2]</b></dt> 
<dd>Specify display of subject/header. '0' means no header at all, '1' prints a header only at start of the program and '2' prints a header every 20 lines.</dd> 
<dt><b>-w, --width n,n,n,...</b></dt> 
<dd>Width for each field.</dd>
</dl> <h2>USAGE EXAMPLES</h2>
<dl> 
<dt><b># lnstat -d</b></dt> 
<dd>Get a list of supported statistics files.</dd> 
<dt><b># lnstat -k arp_cache:entries,rt_cache:in_hit,arp_cache:destroys</b></dt> 
<dd>Select the specified files and keys.</dd> 
<dt><b># lnstat -i 10</b></dt> 
<dd>Use an interval of 10 seconds.</dd> 
<dt><b># lnstat -f ip_conntrack</b></dt> 
<dd>Use only the specified file for statistics.</dd> 
<dt><b># lnstat -s 0</b></dt> 
<dd>Do not print a header at all.</dd> 
<dt><b># lnstat -s 20</b></dt> 
<dd>Print a header at start and every 20 lines.</dd> 
<dt><b># lnstat -c -1 -i 1 -f rt_cache -k entries,in_hit,in_slow_tot</b></dt> 
<dd>Display statistics for keys entries, in_hit and in_slow_tot of field rt_cache every second.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/proc/net/stat/arp_cache, /proc/net/stat/ndisc_cache</b></dt> 
<dd>Statistics around neighbor cache and ARP. <b>arp_cache</b> is for IPv4, <b>ndisc_cache</b> is the same for IPv6. <p><b>entries</b> Number of entries in the neighbor table.</p> <p><b>allocs</b> How many neighbor entries have been allocated.</p> <p><b>destroys</b> How many neighbor entries have been removed.</p> <p><b>hash_grows</b> How often the neighbor (hash) table was increased.</p> <p><b>lookups</b> How many lookups were performed.</p> <p><b>hits</b> How many <b>lookups</b> were successful.</p> <p><b>res_failed</b> How many neighbor lookups failed.</p> <p><b>rcv_probes_mcast</b> How many multicast neighbor solicitations were received. (IPv6 only.)</p> <p><b>rcv_probes_ucast</b> How many unicast neighbor solicitations were received. (IPv6 only.)</p> <p><b>periodic_gc_runs</b> How many garbage collection runs were executed.</p> <p><b>forced_gc_runs</b> How many forced garbage collection runs were executed. Happens when adding an entry and the table is too full.</p> <p><b>unresolved_discards</b> How many neighbor table entries were discarded due to lookup failure.</p> <p><b>table_fulls</b> Number of table overflows. Happens if table is full and forced GC run (see <b>forced_gc_runs</b>) has failed.</p>  </dd> 
<dt><b>/proc/net/stat/ip_conntrack, /proc/net/stat/nf_conntrack</b></dt> 
<dd>Conntrack related counters. <b>ip_conntrack</b> is for backwards compatibility with older userspace only and shows the same data as <b>nf_conntrack</b>. <p><b>entries</b> Number of entries in conntrack table.</p> <p><b>searched</b> Number of conntrack table lookups performed.</p> <p><b>found</b> Number of <b>searched</b> entries which were successful.</p> <p><b>new</b> Number of conntrack entries added which were not expected before.</p> <p><b>invalid</b> Number of packets seen which cannot be tracked.</p> <p><b>ignore</b> Number of packets seen which are already connected to a conntrack entry.</p> <p><b>delete</b> Number of conntrack entries which were removed.</p> <p><b>delete_list</b> Number of conntrack entries which were put to dying list.</p> <p><b>insert</b> Number of entries inserted into the list.</p> <p><b>insert_failed</b> Number of entries for which list insertion was attempted but failed (happens if the same entry is already present).</p> <p><b>drop</b> Number of packets dropped due to conntrack failure. Either new conntrack entry allocation failed, or protocol helper dropped the packet.</p> <p><b>early_drop</b> Number of dropped conntrack entries to make room for new ones, if maximum table size was reached.</p> <p><b>icmp_error</b> Number of packets which could not be tracked due to error situation. This is a subset of <b>invalid</b>.</p> <p><b>expect_new</b> Number of conntrack entries added after an expectation for them was already present.</p> <p><b>expect_create</b> Number of expectations added.</p> <p><b>expect_delete</b> Number of expectations deleted.</p> <p><b>search_restart</b> Number of conntrack table lookups which had to be restarted due to hashtable resizes.</p>  </dd> 
<dt><b>/proc/net/stat/rt_cache</b></dt> 
<dd>Routing cache statistics. <p><b>entries</b> Number of entries in routing cache.</p> <p><b>in_hit</b> Number of route cache hits for incoming packets. Deprecated since IP route cache removal, therefore always zero.</p> <p><b>in_slow_tot</b> Number of routing cache entries added for input traffic.</p> <p><b>in_slow_mc</b> Number of multicast routing cache entries added for input traffic.</p> <p><b>in_no_route</b> Number of input packets for which no routing table entry was found.</p> <p><b>in_brd</b> Number of matched input broadcast packets.</p> <p><b>in_martian_dst</b> Number of incoming martian destination packets.</p> <p><b>in_martian_src</b> Number of incoming martian source packets.</p> <p><b>out_hit</b> Number of route cache hits for outgoing packets. Deprecated since IP route cache removal, therefore always zero.</p> <p><b>out_slow_tot</b> Number of routing cache entries added for output traffic.</p> <p><b>out_slow_mc</b> Number of multicast routing cache entries added for output traffic.</p> <p><b>gc_total</b> Total number of garbage collection runs. Deprecated since IP route cache removal, therefore always zero.</p> <p><b>gc_ignored</b> Number of ignored garbage collection runs due to minimum GC interval not reached and routing cache not full. Deprecated since IP route cache removal, therefore always zero.</p> <p><b>gc_goal_miss</b> Number of garbage collector goal misses. Deprecated since IP route cache removal, therefore always zero.</p> <p><b>gc_dst_overflow</b> Number of destination cache overflows. Deprecated since IP route cache removal, therefore always zero.</p> <p><b>in_hlist_search</b> Number of hash table list traversals for input traffic. Deprecated since IP route cache removal, therefore always zero.</p> <p><b>out_hlist_search</b> Number of hash table list traversals for output traffic. Deprecated since IP route cache removal, therefore always zero.</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ip/">ip</a></b>(8)</p> <h2>AUTHOR</h2>
<p>lnstat was written by Harald Welte &lt;laforge@gnumonks.org&gt;.</p>
<p>This manual page was written by Michael Prokop &lt;mika@grml.org&gt; for the Debian project (but may be used by others).</p>

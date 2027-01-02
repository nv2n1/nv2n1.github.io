---
title: "Slurm::Hostlist(3)"
name: "slurm-hostlist"
section: "3"
letter: "s"
url: "/docs/linux/man/3-slurm-hostlist/"
description: "Slurm::Hostlist – Hostlist functions in libslurm"
---

<p>Slurm::Hostlist – Hostlist functions in libslurm</p> <h2>SYNOPSIS</h2>
<pre><code> use Slurm;
 $hostnames = "node1,node[2-5,12]";
 $hl = Slurm::Hostlist::create($hostnames);
 $cnt = $hl-&gt;count;
 $hl-&gt;push("node21,node[27-34]");
 while($host = $hl-&gt;shift()) {
        print $host, "\n";
 }
 print $hl-&gt;ranged_string(), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>The Slurm::Hostlist class is a wrapper of the hostlist functions in libslurm. This package is loaded and bootstrapped with package Slurm.</p> <h2>METHODS</h2> <h3>$hl = Slurm::Hostlist::new($str);</h3>
<p>Create a new hostlist from a string representation. Returns an opaque hostlist object. This is a <b>CLASS METHOD</b>.</p>
<p>The string representation ($str) may contain one or more hostnames or bracketed hostlists separated by either `,' or whitespace. A bracketed hostlist is denoted by a common prefix followed by a list of numeric ranges contained within brackets: e.g. &quot;tux[0-5,12,20-25]&quot;.</p>
<p>To support systems with 3-D topography, a rectangular prism may be described using two three digit numbers separated by &quot;x&quot;: e.g. &quot;bgl[123x456]&quot;. This selects all nodes between 1 and 4 inclusive in the first dimension, between 2 and 5 in the second, and between 3 and 6 in the third dimension for a total of 4*4*4=64 nodes.</p>
<p>If $str is omitted, and empty hostlist is created and returned.</p> <h3>$cnt = $hl-&gt;<b>count()</b>;</h3>
<p>Return the number of hosts in the hostlist.</p> <h3>$pos = $hl-&gt;find($hostname);</h3>
<p>Searches hostlist $hl for the first host matching $hostname and returns position in list if found.</p>
<p>Returns -1 if host is not found.</p> <h3>$cnt = $hl-&gt;push($hosts);</h3>
<p>Push a string representation of hostnames onto a hostlist. The $hosts argument may take the same form as in <b>create()</b>.</p>
<p>Returns the number of hostnames inserted into the list,</p> <h3>$cnt = $hl-&gt;push_host($hostname);</h3>
<p>Push a single host onto the hostlist hl.</p>
<p>This function is more efficient than <b>slurm_hostlist_push()</b> for a single hostname, since the argument does not need to be checked for ranges.</p>
<p>Return value is 1 for success, 0 for failure.</p> <h3>$str = $hl-&gt;<b>ranged_string()</b>;</h3>
<p>Return the string representation of the hostlist $hl. <b>ranged_string()</b> will write a bracketed hostlist representation where possible.</p> <h3>$host = $hl-&gt;<b>shift()</b>;</h3>
<p>Returns the string representation of the first host in the hostlist or `undef' if the hostlist is empty or there was an error allocating memory. The host is removed from the hostlist.</p> <h3>$hl-&gt;<b>uniq()</b>;</h3>
<p>Sort the hostlist $hl and remove duplicate entries.</p> <h2>SEE ALSO</h2>
<p>Slurm</p> <h2>AUTHOR</h2>
<p>This library is created by Hongjia Cao, &lt;hjcao(AT)nudt.edu.cn&gt; and Danny Auble, &lt;da(AT)llnl.gov&gt;. It is distributed with SLURM.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.4 or, at your option, any later version of Perl 5 you may have available.</p>

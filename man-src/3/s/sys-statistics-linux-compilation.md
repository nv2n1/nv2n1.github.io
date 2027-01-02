---
title: "Sys::Statistics::Linux::Compilation(3)"
name: "sys-statistics-linux-compilation"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-statistics-linux-compilation/"
description: "Sys::Statistics::Linux::Compilation – Statistics compilation."
---

<p>Sys::Statistics::Linux::Compilation – Statistics compilation.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sys::Statistics::Linux;
    my $lxs  = Sys::Statistics::Linux-&gt;new( loadavg =&gt; 1 );
    my $stat = $lxs-&gt;get;
    foreach my $key ($stat-&gt;loadavg) {
        print $key, " ", $stat-&gt;loadavg($key), "\n";
    }
    # or
    use Sys::Statistics::Linux::LoadAVG;
    use Sys::Statistics::Linux::Compilation;
    my $lxs  = Sys::Statistics::Linux::LoadAVG-&gt;new();
    my $load = $lxs-&gt;get;
    my $stat = Sys::Statistics::Linux::Compilation-&gt;new({ loadavg =&gt; $load });
    foreach my $key ($stat-&gt;loadavg) {
        print $key, " ", $stat-&gt;loadavg($key), "\n";
    }
    # or
    foreach my $key ($stat-&gt;loadavg) {
        print $key, " ", $stat-&gt;loadavg-&gt;{$key}, "\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides different methods to access and filter the statistics compilation.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Create a new &quot;Sys::Statistics::Linux::Compilation&quot; object. This creator is only useful if you don't call &quot;get()&quot; of &quot;Sys::Statistics::Linux&quot;. You can create a new object with:</p>

<pre>    my $lxs  = Sys::Statistics::Linux::LoadAVG-&gt;new();
    my $load = $lxs-&gt;get;
    my $stat = Sys::Statistics::Linux::Compilation-&gt;new({ loadavg =&gt; $load });
</pre> <h3>Statistic methods</h3>
<dl> 
<dt><b>sysinfo()</b></dt> 
 
<dt><b>cpustats()</b></dt> 
 
<dt><b>procstats()</b></dt> 
 
<dt><b>memstats()</b></dt> 
 
<dt><b>pgswstats()</b></dt> 
 
<dt><b>netstats()</b></dt> 
 
<dt><b>netinfo()</b></dt> 
<dd>&quot;netinfo()&quot; provides raw data - no deltas.</dd> 
<dt><b>sockstats()</b></dt> 
 
<dt><b>diskstats()</b></dt> 
 
<dt><b>diskusage()</b></dt> 
 
<dt><b>loadavg()</b></dt> 
 
<dt><b>filestats()</b></dt> 
 
<dt><b>processes()</b></dt> 

</dl>
<p>All methods returns the statistics as a hash reference in scalar context. In list all methods returns the first level keys of the statistics. Example:</p>

<pre>    my $net  = $stat-&gt;netstats;                 # netstats as a hash reference
    my @dev  = $stat-&gt;netstats;                 # the devices eth0, eth1, ...
    my $eth0 = $stat-&gt;netstats('eth0');         # eth0 statistics as a hash reference
    my @keys = $stat-&gt;netstats('eth0');         # the statistic keys
    my @vals = $stat-&gt;netstats('eth0', @keys);  # the values for the passed device and @keys
    my $val  = $stat-&gt;netstats('eth0', $key);   # the value for the passed device and key
</pre>
<p>Sorted ...</p>

<pre>    my @dev  = sort $stat-&gt;netstats;
    my @keys = sort $stat-&gt;netstats('eth0');
</pre> <h3><b>pstop()</b></h3>
<p>This method is looking for top processes and returns a sorted list of PIDs as an array or array reference depending on the context. It expected two values: a key name and the number of top processes to return.</p>
<p>As example you want to get the top 5 processes with the highest cpu usage:</p>

<pre>    my @top5 = $stat-&gt;pstop( ttime =&gt; 5 );
    # or as a reference
    my $top5 = $stat-&gt;pstop( ttime =&gt; 5 );
</pre>
<p>If you want to get all processes:</p>

<pre>    my @top_all = $stat-&gt;pstop( ttime =&gt; $FALSE );
    # or just
    my @top_all = $stat-&gt;pstop( 'ttime' );
</pre> <h3><b>search()</b>, <b>psfind()</b></h3>
<p>Both methods provides a simple scan engine to find special statistics. Both methods except a filter as a hash reference. It's possible to pass the statistics as second argument if the data is not stored in the object.</p>
<p>The method &quot;search()&quot; scans for statistics and rebuilds the hash tree until that keys that matched your filter and returns the hits as a hash reference.</p>

<pre>    my $hits = $stat-&gt;search({
        processes =&gt; {
            cmd   =&gt; qr/\[su\]/,
            owner =&gt; qr/root/
        },
        cpustats =&gt; {
            idle   =&gt; 'lt:10',
            iowait =&gt; 'gt:10'
        },
        diskusage =&gt; {
            '/dev/sda1' =&gt; {
                usageper =&gt; 'gt:80'
            }
        }
    });
</pre>
<p>This would return the following matches:</p>

<pre>    * processes with the command &quot;[su]&quot;
    * processes with the owner &quot;root&quot;
    * all cpu where &quot;idle&quot; is less than 50
    * all cpu where &quot;iowait&quot; is grather than 10
    * only disk '/dev/sda1' if &quot;usageper&quot; is grather than 80
</pre>
<p>The method &quot;psfind()&quot; scans for processes only and returns a array reference with all process IDs that matched the filter. Example:</p>

<pre>    my $pids = $stat-&gt;psfind({ cmd =&gt; qr/init/, owner =&gt; 'eq:apache' });
</pre>
<p>This would return the following process ids:</p>

<pre>    * processes that matched the command &quot;init&quot;
    * processes with the owner &quot;apache&quot;
</pre>
<p>There are different match operators available:</p>

<pre>    gt  -  grather than
    lt  -  less than
    eq  -  is equal
    ne  -  is not equal
</pre>
<p>Notation examples:</p>

<pre>    gt:50
    lt:50
    eq:50
    ne:50
</pre>
<p>Both argumnents have to be set as a hash reference.</p>
<p>Note: the operators &lt; &gt; = ! are not available any more. It's possible that in further releases could be different changes for &quot;search()&quot; and &quot;psfind()&quot;. So please take a look to the documentation if you use it.</p> <h2>EXPORTS</h2>
<p>No exports.</p> <h2>TODOS</h2>
<pre>   * Are there any wishs from your side? Send me a mail!
</pre> <h2>REPORTING BUGS</h2>
<p>Please report all bugs to &lt;jschulz.cpan(at)bloonix.de&gt;.</p> <h2>AUTHOR</h2>
<p>Jonny Schulz &lt;jschulz.cpan(at)bloonix.de&gt;.</p>
<p>Thanks to Moritz Lenz for his suggestion for the name of this module.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006, 2007 by Jonny Schulz. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

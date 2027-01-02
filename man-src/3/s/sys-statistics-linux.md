---
title: "Sys::Statistics::Linux(3)"
name: "sys-statistics-linux"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-statistics-linux/"
description: "Sys::Statistics::Linux – Front-end module to collect system statistics"
---

<p>Sys::Statistics::Linux – Front-end module to collect system statistics</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sys::Statistics::Linux;
    my $lxs = Sys::Statistics::Linux-&gt;new(
        sysinfo   =&gt; 1,
        cpustats  =&gt; 1,
        procstats =&gt; 1,
        memstats  =&gt; 1,
        pgswstats =&gt; 1,
        netstats  =&gt; 1,
        sockstats =&gt; 1,
        diskstats =&gt; 1,
        diskusage =&gt; 1,
        loadavg   =&gt; 1,
        filestats =&gt; 1,
        processes =&gt; 1,
    );
    sleep 1;
    my $stat = $lxs-&gt;get;</code></pre><h2>DESCRIPTION</h2>
<p>Sys::Statistics::Linux is a front-end module and gather different linux system information like processor workload, memory usage, network and disk statistics and a lot more. Refer the documentation of the distribution modules to get more information about all possible statistics.</p> <h2>MOTIVATION</h2>
<p>My motivation is very simple... every linux administrator knows the well-known tool sar of sysstat. It helps me a lot of time to search for system bottlenecks and to solve problems, but it's hard to parse the output if you want to store the statistics into a database. So I thought to develope Sys::Statistics::Linux. It's not a replacement but it should make it simpler to you to write your own system monitor.</p>
<p>If Sys::Statistics::Linux doesn't provide statistics that are strongly needed then let me know it.</p> <h2>TECHNICAL NOTE</h2>
<p>This distribution collects statistics by the virtual <i>/proc</i> filesystem (procfs) and is developed on the default vanilla kernel. It is tested on x86 hardware with the distributions RHEL, Fedora, Debian, Ubuntu, Asianux, Slackware, Mandriva and openSuSE (SLES on zSeries as well but a long time ago) on kernel versions 2.4 and/or 2.6. It's possible that it doesn't run on all linux distributions if some procfs features are deactivated or too much modified. As example the linux kernel 2.4 can compiled with the option &quot;CONFIG_BLK_STATS&quot; what turn on or off block statistics for devices.</p>
<p>Don't give up if some of the modules doesn't run on your hardware! Tell me what's wrong and I will try to solve it! You just have to make the first move and to send me a mail. :-)</p> <h2>VIRTUAL MACHINES</h2>
<p>Note that if you try to install or run &quot;Sys::Statistics::Linux&quot; under virtual machines on guest systems that some statistics are not available, such as &quot;SockStats&quot;, &quot;PgSwStats&quot; and &quot;DiskStats&quot;. The reason is that not all /proc data are passed to the guests.</p>
<p>If the installation fails then try to force the installation with</p>

<pre>    cpan&gt; force install Sys::Statistics::Linux
</pre>
<p>and notice which tests fails, because this statistics maybe not available on the virtual machine - sorry.</p> <h2>DELTAS</h2>
<p>The statistics for &quot;CpuStats&quot;, &quot;ProcStats&quot;, &quot;PgSwStats&quot;, &quot;NetStats&quot;, &quot;DiskStats&quot; and &quot;Processes&quot; are deltas, for this reason it's necessary to initialize the statistics before the data can be prepared by &quot;get()&quot;. These statistics can be initialized with the methods &quot;new()&quot;, &quot;set()&quot; and &quot;init()&quot;. For any option that is set to 1, the statistics will be initialized by the call of &quot;new()&quot; or &quot;set()&quot;. The call of <b>init()</b> re-initialize all statistics that are set to 1 or 2. By the call of &quot;get()&quot; the initial statistics will be updated automatically. Please refer the section &quot;METHODS&quot; to get more information about the usage of &quot;new()&quot;, &quot;set()&quot;, &quot;init()&quot; and &quot;get()&quot;.</p>
<p>Another exigence is to sleep for a while - at least for one second - before the call of &quot;get()&quot; if you want to get useful statistics. The statistics for &quot;SysInfo&quot;, &quot;MemStats&quot;, &quot;SockStats&quot;, &quot;DiskUsage&quot;, &quot;LoadAVG&quot; and &quot;FileStats&quot; are no deltas. If you need only one of these information you don't need to sleep before the call of &quot;get()&quot;.</p>
<p>The method &quot;get()&quot; prepares all requested statistics and returns the statistics as a Sys::Statistics::Linux::Compilation object. The inital statistics will be updated.</p> <h2>MANUAL <b><a href="/docs/linux/man/5-proc/">PROC</a></b>(5)</h2>
<p>The Linux Programmer's Manual</p>

<pre>    http://www.kernel.org/doc/man-pages/online/pages/man5/proc.5.html
</pre>
<p>If you have questions or don't understand the sense of some statistics then take a look into this awesome documentation.</p> <h2>OPTIONS</h2>
<p>All options are identical with the package names of the distribution in lowercase. To activate the gathering of statistics you have to set the options by the call of &quot;new()&quot; or &quot;set()&quot;. In addition you can deactivate statistics with &quot;set()&quot;.</p>
<p>The options must be set with one of the following values:</p>

<pre>    0 - deactivate statistics
    1 - activate and init statistics
    2 - activate statistics but don't init
</pre>
<p>In addition it's possible to pass a hash reference with options.</p>

<pre>    my $lxs = Sys::Statistics::Linux-&gt;new(
        processes =&gt; {
            init =&gt; 1,
            pids =&gt; [ 1, 2, 3 ]
        },
        netstats =&gt; {
            init =&gt; 1,
            initfile =&gt; $file,
        },
    );
</pre>
<p>Option &quot;initfile&quot; is useful if you want to store initial statistics on the filesystem.</p>

<pre>    my $lxs = Sys::Statistics::Linux-&gt;new(
        cpustats =&gt; {
            init     =&gt; 1,
            initfile =&gt; '/tmp/cpustats.yml',
        },
        diskstats =&gt; {
            init     =&gt; 1,
            initfile =&gt; '/tmp/diskstats.yml',
        },
        netstats =&gt; {
            init     =&gt; 1,
            initfile =&gt; '/tmp/netstats.yml',
        },
        pgswstats =&gt; {
            init     =&gt; 1,
            initfile =&gt; '/tmp/pgswstats.yml',
        },
        procstats =&gt; {
            init     =&gt; 1,
            initfile =&gt; '/tmp/procstats.yml',
        },
    );
</pre>
<p>Example:</p>

<pre>    #!/usr/bin/perl
    use strict;
    use warnings;
    use Sys::Statistics::Linux;
    my $lxs = Sys::Statistics::Linux-&gt;new(
        pgswstats =&gt; {
            init =&gt; 1,
            initfile =&gt; '/tmp/pgswstats.yml'
        }
    );
    $lxs-&gt;get(); # without to sleep
</pre>
<p>The initial statistics are stored to the temporary file:</p>

<pre>    #&gt; cat /tmp/pgswstats.yml
    --- 
    pgfault: 397040955
    pgmajfault: 4611
    pgpgin: 21531693
    pgpgout: 49511043
    pswpin: 8
    pswpout: 272
    time: 1236783534.9328
</pre>
<p>Every time you call the script the initial statistics are loaded/stored from/to the file. This could be helpful if you doesn't run it as daemon and if you want to calculate the average load of your system since the last call. Do you understand? I hope so :)</p>
<p>To get more information about the statistics refer the different modules of the distribution.</p>

<pre>    sysinfo     -  Collect system information              with Sys::Statistics::Linux::SysInfo.
    cpustats    -  Collect cpu statistics                  with Sys::Statistics::Linux::CpuStats.
    procstats   -  Collect process statistics              with Sys::Statistics::Linux::ProcStats.
    memstats    -  Collect memory statistics               with Sys::Statistics::Linux::MemStats.
    pgswstats   -  Collect paging and swapping statistics  with Sys::Statistics::Linux::PgSwStats.
    netstats    -  Collect net statistics                  with Sys::Statistics::Linux::NetStats.
    sockstats   -  Collect socket statistics               with Sys::Statistics::Linux::SockStats.
    diskstats   -  Collect disk statistics                 with Sys::Statistics::Linux::DiskStats.
    diskusage   -  Collect the disk usage                  with Sys::Statistics::Linux::DiskUsage.
    loadavg     -  Collect the load average                with Sys::Statistics::Linux::LoadAVG.
    filestats   -  Collect inode statistics                with Sys::Statistics::Linux::FileStats.
    processes   -  Collect process statistics              with Sys::Statistics::Linux::Processes.
</pre> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Call &quot;new()&quot; to create a new Sys::Statistics::Linux object. You can call &quot;new()&quot; with options. This options would be passed to the method &quot;set()&quot;.</p>
<p>Without options</p>

<pre>    my $lxs = Sys::Statistics::Linux-&gt;new();
</pre>
<p>Or with options</p>

<pre>    my $lxs = Sys::Statistics::Linux-&gt;new( cpustats =&gt; 1 );
</pre>
<p>Would do nothing</p>

<pre>    my $lxs = Sys::Statistics::Linux-&gt;new( cpustats =&gt; 0 );
</pre>
<p>It's possible to call &quot;new()&quot; with a hash reference of options.</p>

<pre>    my %options = (
        cpustats =&gt; 1,
        memstats =&gt; 1
    );
    my $lxs = Sys::Statistics::Linux-&gt;new(\%options);
</pre> <h3><b>set()</b></h3>
<p>Call &quot;set()&quot; to activate or deactivate options.</p>
<p>The following example would call &quot;new()&quot; and initialize &quot;Sys::Statistics::Linux::CpuStats&quot; and delete the object of &quot;Sys::Statistics::Linux::SysInfo&quot;.</p>

<pre>    $lxs-&gt;set(
        processes =&gt;  0, # deactivate this statistic
        pgswstats =&gt;  1, # activate the statistic and calls new() and init() if necessary
        netstats  =&gt;  2, # activate the statistic and call new() if necessary but not init()
    );
</pre>
<p>It's possible to call &quot;set()&quot; with a hash reference of options.</p>

<pre>    my %options = (
        cpustats =&gt; 2,
        memstats =&gt; 2
    );
    $lxs-&gt;set(\%options);
</pre> <h3><b>get()</b></h3>
<p>Call &quot;get()&quot; to get the collected statistics. &quot;get()&quot; returns a Sys::Statistics::Linux::Compilation object.</p>

<pre>    my $lxs  = Sys::Statistics::Linux-&gt;new(\%options);
    sleep(1);
    my $stat = $lxs-&gt;get();
</pre>
<p>Or you can pass the time to sleep with the call of &quot;get()&quot;.</p>

<pre>    my $stat = $lxs-&gt;get($time_to_sleep);
</pre>
<p>Now the statistcs are available with</p>

<pre>    $stat-&gt;cpustats
    # or
    $stat-&gt;{cpustats}
</pre>
<p>Take a look to the documentation of Sys::Statistics::Linux::Compilation for more information.</p> <h3><b>init()</b></h3>
<p>The call of &quot;init()&quot; initiate all activated statistics that are necessary for deltas. That could be helpful if your script runs in a endless loop with a high sleep interval. Don't forget that if you call &quot;get()&quot; that the statistics are deltas since the last time they were initiated.</p>
<p>The following example would calculate average statistics for 30 minutes:</p>

<pre>    # initiate cpustats
    my $lxs = Sys::Statistics::Linux-&gt;new( cpustats =&gt; 1 );
    while ( 1 ) {
        sleep(1800);
        my $stat = $lxs-&gt;get;
    }
</pre>
<p>If you just want a current snapshot of the system each 30 minutes and not the average then the following example would be better for you:</p>

<pre>    # do not initiate cpustats
    my $lxs = Sys::Statistics::Linux-&gt;new( cpustats =&gt; 2 );
    while ( 1 ) {
        $lxs-&gt;init;              # init the statistics
        my $stat = $lxs-&gt;get(1); # get the statistics
        sleep(1800);             # sleep until the next run
    }
</pre>
<p>If you want to write a simple command line utility that prints the current workload to the screen then you can use something like this:</p>

<pre>    my @order = qw(user system iowait idle nice irq softirq total);
    printf &quot;%-20s%8s%8s%8s%8s%8s%8s%8s%8s\n&quot;, 'time', @order;
    my $lxs = Sys::Statistics::Linux-&gt;new( cpustats =&gt; 1 );
    while ( 1 ){
        my $cpu  = $lxs-&gt;get(1)-&gt;cpustats;
        my $time = $lxs-&gt;gettime;
        printf &quot;%-20s%8s%8s%8s%8s%8s%8s%8s%8s\n&quot;,
            $time, @{$cpu-&gt;{cpu}}{@order};
    }
</pre> <h3><b>settime()</b></h3>
<p>Call &quot;settime()&quot; to define a POSIX formatted time stamp, generated with <b>localtime()</b>.</p>

<pre>    $lxs-&gt;settime('%Y/%m/%d %H:%M:%S');
</pre>
<p>To get more information about the formats take a look at &quot;strftime()&quot; of POSIX.pm or the manpage <a href="/docs/linux/man/3-strftime/">strftime</a>(3).</p> <h3><b>gettime()</b></h3>
<p>&quot;gettime()&quot; returns a POSIX formatted time stamp, @foo in list and $bar in scalar context. If the time format isn't set then the default format &quot;%Y-%m-%d %H:%M:%S&quot; will be set automatically. You can also set a time format with &quot;gettime()&quot;.</p>

<pre>    my $date_time = $lxs-&gt;gettime;
</pre>
<p>Or</p>

<pre>    my ($date, $time) = $lxs-&gt;gettime();
</pre>
<p>Or</p>

<pre>    my ($date, $time) = $lxs-&gt;gettime('%Y/%m/%d %H:%M:%S');
</pre> <h2>EXAMPLES</h2>
<p>A very simple perl script could looks like this:</p>

<pre>    use strict;
    use warnings;
    use Sys::Statistics::Linux;
    my $lxs = Sys::Statistics::Linux-&gt;new( cpustats =&gt; 1 );
    sleep(1);
    my $stat = $lxs-&gt;get;
    my $cpu  = $stat-&gt;cpustats-&gt;{cpu};
    print &quot;Statistics for CpuStats (all)\n&quot;;
    print &quot;  user      $cpu-&gt;{user}\n&quot;;
    print &quot;  nice      $cpu-&gt;{nice}\n&quot;;
    print &quot;  system    $cpu-&gt;{system}\n&quot;;
    print &quot;  idle      $cpu-&gt;{idle}\n&quot;;
    print &quot;  ioWait    $cpu-&gt;{iowait}\n&quot;;
    print &quot;  total     $cpu-&gt;{total}\n&quot;;
</pre>
<p>Set and get a time stamp:</p>

<pre>    use strict;
    use warnings;
    use Sys::Statistics::Linux;
    my $lxs = Sys::Statistics::Linux-&gt;new();
    $lxs-&gt;settime('%Y/%m/%d %H:%M:%S');
    print $lxs-&gt;gettime, &quot;\n&quot;;
</pre>
<p>If you want to know how the data structure looks like you can use &quot;Data::Dumper&quot; to check it:</p>

<pre>    use strict;
    use warnings;
    use Sys::Statistics::Linux;
    use Data::Dumper;
    my $lxs = Sys::Statistics::Linux-&gt;new( cpustats =&gt; 1 );
    sleep(1);
    my $stat = $lxs-&gt;get;
    print Dumper($stat);
</pre>
<p>How to get the top 5 processes with the highest cpu workload:</p>

<pre>    use strict;
    use warnings;
    use Sys::Statistics::Linux;
    my $lxs = Sys::Statistics::Linux-&gt;new( processes =&gt; 1 );
    sleep(1);
    my $stat = $lxs-&gt;get;
    my @top5 = $stat-&gt;pstop( ttime =&gt; 5 );
</pre> <h2>BACKWARD COMPATIBILITY</h2>
<p>The old options and keys - CpuStats, NetStats, etc - are still available but deprecated! It's not possible to access the statistics via Sys::Statistics::Linux::Compilation and it's not possible to call &quot;search()&quot; and &quot;psfind()&quot; if you use the old options.</p>
<p>You should use the new options and access the statistics over the accessors</p>

<pre>    $stats-&gt;cpustats
</pre>
<p>or directly with</p>

<pre>    $stats-&gt;{cpustats}
</pre> <h2>PREREQUISITES</h2>
<pre>    Carp
    POSIX
    Test::More
    Time::HiRes
    UNIVERSAL
</pre> <h2>EXPORTS</h2>
<p>No exports.</p> <h2>TODOS</h2>
<pre>   * Are there any wishs from your side? Send me a mail!
</pre> <h2>REPORTING BUGS</h2>
<p>Please report all bugs to &lt;jschulz.cpan(at)bloonix.de&gt;.</p> <h2>AUTHOR</h2>
<p>Jonny Schulz &lt;jschulz.cpan(at)bloonix.de&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2008 by Jonny Schulz. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

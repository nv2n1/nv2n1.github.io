---
title: "Parallel::Prefork::SpareWorkers(3)"
name: "parallel-prefork-spareworkers"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parallel-prefork-spareworkers/"
description: "Parallel::Prefork::SpareWorkers – A prefork server framework with support for (min|max)spareservers"
---

<p>Parallel::Prefork::SpareWorkers – A prefork server framework with support for (min|max)spareservers</p> <h2>SYNOPSIS</h2>
<pre><code>  use Parallel::Prefork::SpareWorkers qw(:status);
  
  my $pm = Parallel::Prefork::SpareWorkers-&gt;new({
    max_workers       =&gt; 40,
    min_spare_workers =&gt; 5,
    max_spare_workers =&gt; 10,
    trap_signals      =&gt; {
      TERM =&gt; 'TERM',
      HUP  =&gt; 'TERM',
      USR1 =&gt; undef,
    },
  });
  
  while ($pm-&gt;signal_received ne 'TERM') {
    load_config();
    $pm-&gt;start and next;
    
    # do what ever you like, as follows
    while (my $sock = $listener-&gt;accept()) {
      $pm-&gt;set_status('A');
      ...
      $sock-&gt;close();
      $pm-&gt;set_status(STATUS_IDLE);
    }
    
    $pm-&gt;finish;
  }
  
  $pm-&gt;wait_all_children;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Parallel::Prefork::SpareWorkers&quot; is a subclass of &quot;Parallel::Prefork&quot; that supports setting minimum and maximum number of spare worker processes, a feature commonly found in network servers. The module adds to &quot;Parallel::Prefork&quot; several initialization parameters, constants, and a method to set state of the worker processes.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Instantiation. &quot;Parallel::Prefork::ShpareWorkers&quot; recognizes the following parameters in addition to those defined by &quot;Parallel::Prefork&quot;. The parameters can be accessed using accessors with same names as well.</p>
<p><i>min_spare_workers</i></p>
<p>minimum number of spare workers (mandatory)</p>
<p><i>max_spare_workers</i></p>
<p>maxmum number of spare workers (default: max_workers)</p>
<p><i>heartbeat</i></p>
<p>a fractional period (in seconds) of child amount checking. Do not use very small numbers to avoid frequent use of CPU (default: 0.25)</p>
<p><i>scoreboard_file</i></p>
<p>filename of scoreboard. If not set, &quot;Parallel::Prefork::SpareWorkers&quot; will create a temporary file.</p> <h3>set_status</h3>
<p>sets a single-byte character state of the worker process. Worker processes should set any character of their choice using the function (but not one of the reserved characters) to declare that it is running some kind of task. Or the state should be set to &quot;STATUS_IDLE&quot; '_' once the worker enters idle state. The other reserved character is &quot;STATUS_NEXIST&quot; '.' which should never be set directly by applications.</p> <h2>CONSTANTS</h2> <h3>STATUS_NEXIST</h3>
<p>scoreboard status character '.', meaning no worker process is assigned to the slot of the scoreboard. Applications should never set this value directly.</p> <h3>STATUS_IDLE</h3>
<p>scoreboard status character '_', meaning that a worker process is in idle state</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See http://www.perl.com/perl/misc/Artistic.html</p>

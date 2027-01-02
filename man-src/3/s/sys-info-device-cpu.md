---
title: "Sys::Info::Device::CPU(3)"
name: "sys-info-device-cpu"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-info-device-cpu/"
description: "Sys::Info::Device::CPU – CPU information."
---

<p>Sys::Info::Device::CPU</p> <h2>VERSION</h2>
<p>version 0.7810</p> <h2>SYNOPSIS</h2>
<pre><code>   use Sys::Info;
   use Sys::Info::Constants qw( :device_cpu );
   my $info = Sys::Info-&gt;new;
   my $cpu  = $info-&gt;device( CPU =&gt; %options );</code></pre><p>Example:</p><pre><code>   printf "CPU: %s\n", scalar($cpu-&gt;identify)  || 'N/A';
   printf "CPU speed is %s MHz\n", $cpu-&gt;speed || 'N/A';
   printf "There are %d CPUs\n"  , $cpu-&gt;count || 1;
   printf "CPU load: %s\n"       , $cpu-&gt;load  || 0;</code></pre><h2>DESCRIPTION</h2>
<p>Collects and returns information about the Central Processing Unit (CPU) on the host machine.</p>
<p>Some platforms can limit the available information under some user accounts and this will affect the accessible amount of data. When this happens, some methods will not return anything usable.</p> <h2>NAME</h2>
<p>Sys::Info::Device::CPU - CPU information.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Acceps parameters in &quot;key =&gt; value&quot; format.</p>
<p><i>cache</i></p>
<p>If has a true value, internal cache will be enabled. Cache timeout can be controlled via &quot;cache_timeout&quot; parameter.</p>
<p>On some platforms, some methods can take a long time to be completed (i.e.: WMI access on Windows platform). If cache is enabled, all gathered data will be saved in an internal in-memory cache and, the related method will serve from cache until the cache expires.</p>
<p>Cache only has a meaning, if you call the related method continiously (in a loop, under persistent environments like GUI, mod_perl, PerlEx, etc.). It will not have any effect if you are calling it only once.</p>
<p><i>cache_timeout</i></p>
<p>Must be used together with &quot;cache&quot; parameter. If cache is enabled, and this is not set, it will take the default value: 10.</p>
<p>Timeout value is in seconds.</p> <h3>identify</h3>
<p>If called in a list context; returns an AoH filled with CPU metadata. If called in a scalar context, returns the name of the CPU (if CPU is multi-core or there are multiple CPUs, it'll also include the number of CPUs).</p>
<p>Returns &quot;undef&quot; upon failure.</p> <h3>speed</h3>
<p>Returns the CPU clock speed in MHz if successful. Returns &quot;undef&quot; otherwise.</p> <h3>count</h3>
<p>Returns the number of CPUs (or number of total cores).</p> <h3>bitness</h3>
<p>If successful, returns the bitness ( 32 or 64 ) of the CPU. Returns false otherwise.</p> <h3>load [, LEVEL]</h3>
<p>Returns the CPU load percentage if successful. Returns &quot;undef&quot; otherwise.</p>
<p>The average CPU load average in the last minute. If you pass a level argument, it'll return the related CPU load.</p>

<pre>    use Sys::Info::Constants qw( :device_cpu );
    printf &quot;CPU Load: %s\n&quot;, $cpu-&gt;load(DCPU_LOAD_LAST_01);
</pre>
<p>Load level constants:</p>

<pre>    LEVEL               MEANING
    -----------------   -------------------------------
    DCPU_LOAD_LAST_01   CPU Load in the last  1 minute
    DCPU_LOAD_LAST_05   CPU Load in the last  5 minutes
    DCPU_LOAD_LAST_10   CPU Load in the last 10 minutes
</pre>
<p>&quot;LEVEL&quot; defaults to &quot;DCPU_LOAD_LAST_01&quot;.</p>
<p>Using this method under <i>Windows</i> is not recommended since, the &quot;WMI&quot; interface will possibly take at least 2 seconds to complete the request.</p> <h3>hyper_threading</h3> <h3>ht</h3>
<p>Returns the number of threads if hyper threading is supported, returns false otherwise.</p> <h2>SEE ALSO</h2>
<p>Sys::Info, Sys::Info::OS, Sys::Info::Device.</p> <h2>AUTHOR</h2>
<p>Burak Gursoy</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Burak Gursoy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

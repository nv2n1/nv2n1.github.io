---
title: "Net::Prometheus::ProcessCollector::linux(3)"
name: "net-prometheus-processcollector-linux"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-prometheus-processcollector-linux/"
description: "\"Net::Prometheus::ProcessCollector::linux\" – Process Collector for linux OS"
---

<p>&quot;Net::Prometheus::ProcessCollector::linux&quot; – Process Collector for linux OS</p> <h2>SYNOPSIS</h2>
<pre><code>   use Net::Prometheus;
   use Net::Prometheus::ProcessCollector::linux;
   my $prometheus = Net::Prometheus-&gt;new;
   $prometheus-&gt;register( Net::Prometheus::ProcessCollector::linux-&gt;new );</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a Net::Prometheus collector instance to provide process-wide metrics for a process running on the <i>linux</i> operating system.</p>
<p>At collection time, if the requested process does not exist, no metrics are returned.</p> <h3>Other Process Collection</h3>
<p>The &quot;pid&quot; argument allows the collector to collect from processes other than the one actually running the code.</p>
<p>Note also that scraping processes owned by other users may not be possible for non-root users. In particular, most systems do not let non-root users see the <i>/proc/self/fd</i> directory of processes they don't own. In this case, the &quot;process_open_fds&quot; metric will not be returned.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $collector = Net::Prometheus::ProcessCollector::linux-&gt;new( %args )
</pre>
<p>As well as the default arguments supported by Net::Prometheus::ProcessCollector, the following extra named arguments are recognised:</p>
<dl> 
<dt>pid =&gt; STR</dt> 
<dd>The numerical PID to collect information about; defaults to the string &quot;self&quot; allowing the exporter to collect information about itself, even over fork calls. <p>If the collector is collecting from &quot;self&quot; or from a numerical PID that matches its own PID, then it will subtract 1 from the count of open file handles, to account for the readdir() handle being used to collect that count. If it is collecting a different process, it will not.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>

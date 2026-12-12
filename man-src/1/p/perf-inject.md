---

title: "perf-inject(1)"
name: "perf-inject"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perf-inject/"
description: "perf-inject – Filter to augment the events stream with additional information"
---

<p> perf-inject &#8211; Filter to augment the events stream with additional information </p>
<h2>SYNOPSIS</h2>
<pre>
<i>perf inject &lt;options&gt;</i>
</pre>
<h2>DESCRIPTION</h2>
<p> perf-inject reads a perf-record event stream and repipes it to stdout. At any point the processing code can inject other events into the event stream &#8211; in this case build-ids (-b option) are read and injected as needed into the event stream. </p>
<p> Build-ids are just the first user of perf-inject &#8211; potentially anything that needs userspace processing to augment the events stream with additional information could make use of this facility.</p>
<h2>OPTIONS</h2>
<p> -b, --build-ids=</p>
<dl>
<dd> Inject build-ids into the output stream</dd></dl>
<p> -v, --verbose</p>
<dl>
<dd> Be more verbose.</dd></dl>
<p> -i, --input=</p>
<dl>
<dd> Input file name. (default: stdin)</dd></dl>
<p> -o, --output=</p>
<dl>
<dd> Output file name. (default: stdout)</dd></dl>
<p> -s, --sched-stat</p>
<dl>
<dd> Merge sched_stat and sched_switch for getting events where and how long tasks slept. sched_switch contains a callchain where a task slept and sched_stat contains a timeslice how long a task slept.</dd></dl>
<p> --kallsyms=&lt;file&gt;</p>
<dl>
<dd> kallsyms pathname</dd></dl>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-perf-record/">perf-record</a></code>(1), <code><a href="/docs/linux/man/1-perf-report/">perf-report</a></code>(1), <code><a href="/docs/linux/man/1-perf-archive/">perf-archive</a></code>(1) </p>

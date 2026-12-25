---

title: "ts(1)"
name: "ts"
section: "1"
letter: "t"
url: "/docs/linux/man/1-ts/"
description: "ts – timestamp input"
---

<p>ts – timestamp input</p> <h2>SYNOPSIS</h2>
<pre><code>ts [-r] [-i | -s] [-m] [format]</code></pre><h2>DESCRIPTION</h2>
<p>ts adds a timestamp to the beginning of each line of input.</p>
<p>The optional format parameter controls how the timestamp is formatted, as used by <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3). The default format is &quot;%b %d %H:%M:%S&quot;. In addition to the regular strftime conversion specifications, &quot;%.S&quot; and &quot;%.s&quot; and &quot;%.T&quot; are like &quot;%S&quot; and &quot;%s&quot; and &quot;%T&quot;, but provide subsecond resolution (ie, &quot;30.00001&quot; and &quot;1301682593.00001&quot; and &quot;1:15:30.00001&quot;).</p>
<p>If the -r switch is passed, it instead converts existing timestamps in the input to relative times, such as &quot;15m5s ago&quot;. Many common timestamp formats are supported. Note that the Time::Duration and Date::Parse perl modules are required for this mode to work. Currently, converting localized dates is not supported.</p>
<p>If both -r and a format is passed, the existing timestamps are converted to the specified format.</p>
<p>If the -i or -s switch is passed, ts reports incremental timestamps instead of absolute ones. The default format changes to &quot;%H:%M:%S&quot;, and &quot;%.S&quot; and &quot;%.s&quot; can be used as well. In case of -i, every timestamp will be the time elapsed since the last timestamp. In case of -s, the time elapsed since start of the program is used.</p>
<p>The -m switch makes the system's monotonic clock be used.</p> <h2>ENVIRONMENT</h2>
<p>The standard TZ environment variable controls what time zone dates are assumed to be in, if a timezone is not specified as part of the date.</p> <h2>AUTHOR</h2>
<p>Copyright 2006 by Joey Hess &lt;id@joeyh.name&gt;</p>
<p>Licensed under the GNU GPL.</p>

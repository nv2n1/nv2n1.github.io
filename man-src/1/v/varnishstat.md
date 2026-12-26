---

title: "varnishstat(1)"
name: "varnishstat"
section: "1"
letter: "v"
url: "/docs/linux/man/1-varnishstat/"
description: "varnishstat – Varnish Cache statistics"
---

<p>varnishstat - Varnish Cache statistics</p> <h2>SYNOPSIS</h2>
<pre><code>varnishstat [-1] [-f &lt;glob&gt;] [-h] [-I &lt;glob&gt;] [-j]
    [-l] [-n &lt;workdir&gt;] [-r] [-t &lt;seconds|off&gt;] [-V] [-X
    &lt;glob&gt;] [-x]</code></pre><h2>DESCRIPTION</h2>
<p>The varnishstat utility displays statistics from a running <a href="/docs/linux/man/1-varnishd/">varnishd</a>(1) instance.</p>
<p>The following options are available:</p> <dl> 
<dt><b>-1</b></dt> 
<dd>Instead of presenting a continuously updated display, print the statistics to stdout.</dd> 
<dt><b>-f</b><i> &lt;glob&gt;</i></dt> 
<dd>Legacy field filtering glob. Use backslash to escape characters. If the argument starts with '^' it is used as an exclusive glob. Multiple -f arguments may be given. Legacy filtering globs are run along with inclusion globs (-I arguments) and exclusion globs (-X arguments) in order on a first-match basis.</dd> 
<dt><b>-h</b></dt> 
<dd>Print program usage and exit</dd> 
<dt><b>-I</b><i> &lt;glob&gt;</i></dt> 
<dd>Field inclusion glob. Use backslash to escape characters. Multiple -I arguments may be given. Exclusion globs are run in order along with exclusion globs (-X arguments) and legacy filtering globs (-f arguments) on a first-match basis.</dd> 
<dt><b>-j</b></dt> 
<dd>Print statistics to stdout as JSON.</dd> 
<dt><b>-l</b></dt> 
<dd>Lists the available fields to use with the -f option.</dd> 
<dt><b>-n</b><i> &lt;workdir&gt;</i></dt> 
<dd>Specify the varnish working directory of the instance to attach to. See <i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i> <b>-n</b> option documentation for additional information and defaults.</dd> 
<dt><b>-r</b></dt> 
<dd>Toggle raw or adjusted gauges, adjusted is the default.</dd> 
<dt><b>-t</b><i> &lt;seconds|off&gt;</i></dt> 
<dd>Timeout before returning error on initial VSM connection. If set the VSM connection is retried every 0.5 seconds for this many seconds. If zero the connection is attempted only once and will fail immediately if unsuccessful. If set to &quot;off&quot;, the connection will not fail, allowing the utility to start and wait indefinitely for the Varnish instance to appear. Defaults to 5 seconds.</dd> 
<dt><b>-V</b></dt> 
<dd>Print version information and exit.</dd> 
<dt><b>-X</b><i> &lt;glob&gt;</i></dt> 
<dd>Field exclusion glob. Use backslash to escape characters. Multiple -X arguments may be given. Exclusion globs are run in order along with inclusion globs (-I arguments) and legacy filtering globs (-f arguments) on a first-match basis.</dd> 
<dt><b>-x</b></dt> 
<dd>Print statistics to stdout as XML.</dd> 
<dt><b>--optstring</b></dt> 
<dd>Print the optstring parameter to <b><a href="/docs/linux/man/3-getopt/">getopt</a>(3)</b> to help writing wrapper scripts.</dd>
</dl><h2>CURSES MODE</h2>
<p>When neither -1, -j nor -x options are given, the application starts up in curses mode. This shows a continuously updated view of the counter values, along with their description.</p>
<p>The top area shows process uptime information.</p>
<p>The center area shows a list of counter values.</p>
<p>The bottom area shows the description of the currently selected counter.</p>
<p>On startup, only counters at INFO level are shown.</p> <h3>Columns</h3>
<p>The following columns are displayed, from left to right:</p> <dl> 
<dt><b>Name</b></dt> 
<dd>The name of the counter</dd> 
<dt><b>Current</b></dt> 
<dd>The current value of the counter.</dd> 
<dt><b>Change</b></dt> 
<dd>The average per second change over the last update interval.</dd> 
<dt><b>Average</b></dt> 
<dd>The average value of this counter over the runtime of the Varnish daemon, or a period if the counter can't be averaged.</dd> 
<dt><b>Avg_10</b></dt> 
<dd>The moving average over the last 10 update intervals.</dd> 
<dt><b>Avg_100</b></dt> 
<dd>The moving average over the last 100 update intervals.</dd> 
<dt><b>Avg_1000</b></dt> 
<dd>The moving average over the last 1000 update intervals.</dd>
</dl><h3>Key bindings</h3> <dl> 
<dt><b>&lt;h&gt;</b></dt> 
<dd>Toggle the help screen.</dd> 
<dt><b>&lt;UP&gt; or &lt;k&gt;</b></dt> 
<dd>Navigate the counter list one line up.</dd> 
<dt><b>&lt;DOWN&gt; or &lt;j&gt;</b></dt> 
<dd>Navigate the counter list one line down.</dd> 
<dt><b>&lt;PAGEUP&gt; or &lt;b&gt; or &lt;CTRL-B&gt;</b></dt> 
<dd>Navigate the counter list one page up.</dd> 
<dt><b>&lt;PAGEDOWN&gt; or &lt;SPACE&gt; or &lt;CTRL-F&gt;</b></dt> 
<dd>Navigate the counter list one page down.</dd> 
<dt><b>&lt;HOME&gt; or &lt;g&gt;</b></dt> 
<dd>Navigate the counter list to the top.</dd> 
<dt><b>&lt;END&gt; or &lt;G&gt;</b></dt> 
<dd>Navigate the counter list to the bottom.</dd> 
<dt><b>&lt;d&gt;</b></dt> 
<dd>Toggle between showing and hiding unseen counters. Unseen counters are those that has been zero for the entire runtime of varnishstat. Defaults to hide unseen counters.</dd> 
<dt><b>&lt;r&gt;</b></dt> 
<dd>Toggle between showing raw and adjusted gauges. When a gauge is decremented faster than it is incremented, it may appear as a large integer with its most significant bit set. By default such values are adjusted to zero.</dd> 
<dt><b>&lt;e&gt;</b></dt> 
<dd>Toggle scaling of values.</dd> 
<dt><b>&lt;v&gt;</b></dt> 
<dd>Increase verbosity. Defaults to only showing informational counters.</dd> 
<dt><b>&lt;V&gt;</b></dt> 
<dd>Decrease verbosity. Defaults to only showing informational counters.</dd> 
<dt><b>&lt;q&gt;</b></dt> 
<dd>Quit.</dd> 
<dt><b>&lt;CTRL+T&gt;</b></dt> 
<dd>Sample now.</dd> 
<dt><b>&lt;0&gt;</b></dt> 
<dd>Reset averages.</dd> 
<dt><b>&lt;+&gt;</b></dt> 
<dd>Increase refresh interval.</dd> 
<dt><b>&lt;-&gt;</b></dt> 
<dd>Decrease refresh interval.</dd>
</dl><h2>OUTPUTS</h2>
<p>The XML output format is:</p> 
<pre>&lt;varnishstat timestamp=&quot;YYYY-MM-DDTHH:mm:SS&quot;&gt;
  &lt;stat&gt;
    &lt;name&gt;FIELD NAME&lt;/name&gt;
    &lt;value&gt;FIELD VALUE&lt;/value&gt;
    &lt;flag&gt;FIELD SEMANTICS&lt;/flag&gt;
    &lt;format&gt;FIELD DISPLAY FORMAT&lt;/format&gt;
    &lt;description&gt;FIELD DESCRIPTION&lt;/description&gt;
  &lt;/stat&gt;
  [..]
&lt;/varnishstat&gt;
</pre>
<p>The JSON output format is:</p> 
<pre>{
  &quot;timestamp&quot;: &quot;YYYY-MM-DDTHH:mm:SS&quot;,
  &quot;FIELD NAME&quot;: {
    &quot;description&quot;: &quot;FIELD DESCRIPTION&quot;,
    &quot;flag&quot;: &quot;FIELD SEMANTICS&quot;, &quot;format&quot;: &quot;FIELD DISPLAY FORMAT&quot;,
    &quot;value&quot;: FIELD VALUE
  },
  &quot;FIELD NAME&quot;: {
    &quot;description&quot;: &quot;FIELD DESCRIPTION&quot;,
    &quot;flag&quot;: &quot;FIELD SEMANTICS&quot;, &quot;format&quot;: &quot;FIELD DISPLAY FORMAT&quot;,
    &quot;value&quot;: FIELD VALUE
  },
  [..]
}
</pre>
<p>Timestamp is the time when the report was generated by varnishstat.</p> <h2>SEE ALSO</h2> <ul> <li><i><a href="/docs/linux/man/1-varnishd/">varnishd</a>(1)</i></li> <li><i><a href="/docs/linux/man/1-varnishhist/">varnishhist</a>(1)</i></li> <li><i><a href="/docs/linux/man/1-varnishlog/">varnishlog</a>(1)</i></li> <li><i><a href="/docs/linux/man/1-varnishncsa/">varnishncsa</a>(1)</i></li> <li><i><a href="/docs/linux/man/1-varnishtop/">varnishtop</a>(1)</i></li> <li>curses(3)</li> <li><i><a href="/docs/linux/man/7-varnish-counters/">varnish-counters</a>(7)</i></li>
</ul><h2>AUTHORS</h2>
<p>This manual page was written by Dag-Erling Smørgrav, Per Buer, Lasse Karstensen and Martin Blix Grydeland.</p>

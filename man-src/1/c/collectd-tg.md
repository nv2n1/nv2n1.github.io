---

title: "collectd-tg(1)"
name: "collectd-tg"
section: "1"
letter: "c"
url: "/docs/linux/man/1-collectd-tg/"
description: "collectd-tg – Traffic generator for collectd."
---

<p>collectd-tg – Traffic generator for collectd.</p> <h2>SYNOPSIS</h2>
<pre><code>collectd-tg -n num_vl -H num_hosts -p num_plugins -i interval -d dest -D dport</code></pre><h2>DESCRIPTION</h2>
<p><b>collectd-tg</b> generates bogus <i>collectd</i> network traffic. While host, plugin and values are generated randomly, the generated traffic tries to mimic &quot;real&quot; traffic as closely as possible.</p> <h2>ARGUMENTS AND OPTIONS</h2>
<p>The following options are understood by <i>collectd-tg</i>. The order of the arguments generally doesn't matter, as long as no argument is passed more than once.</p>
<dl> 
<dt><b>-n</b> <i>num_vl</i></dt> 
<dd>Sets the number of unique <i>value lists</i> (VL) to generate. Defaults to 10000.</dd> 
<dt><b>-H</b> <i>num_hosts</i></dt> 
<dd>Sets the number of unique hosts to simulate. Defaults to 1000.</dd> 
<dt><b>-p</b> <i>num_plugins</i></dt> 
<dd>Sets the number of unique plugins to simulate. Defaults to 20.</dd> 
<dt><b>-i</b> <i>interval</i></dt> 
<dd>Sets the interval in which each <i>value list</i> is dispatched. Defaults to 10.0 seconds.</dd> 
<dt><b>-d</b> <i>dest</i></dt> 
<dd>Sets the destination to which to send the generated network traffic. Defaults to the IPv6 multicast address, &quot;ff18::efc0:4a42&quot;.</dd> 
<dt><b>-D</b> <i>dport</i></dt> 
<dd>Sets the destination port or service to which to send the generated network traffic. Defaults to <i>collectd's</i> default port, 25826.</dd> 
<dt><b>-h</b></dt> 
<dd>Print usage summary.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-collectd/">collectd</a></b>(1), <b><a href="/docs/linux/man/5-collectd-conf/">collectd.conf</a></b>(5)</p> <h2>AUTHOR</h2>
<p>Florian Forster &lt;octo at collectd.org&gt;</p>

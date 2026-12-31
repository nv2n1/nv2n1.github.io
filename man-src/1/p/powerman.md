---

title: "powerman(1)"
name: "powerman"
section: "1"
letter: "p"
url: "/docs/linux/man/1-powerman/"
description: "powerman – power on/off nodes"
---

<p>powerman – power on/off nodes</p> <h2>SYNOPSIS</h2>
<pre><code>pm [OPTIONS] [ACTION [TARGETS ...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>powerman</b> provides power management in a data center or compute cluster environment. It performs operations such as power on, power off, and power cycle via remote power controller devices. Target hostnames are mapped to plugs on devices in <i><a href="/docs/linux/man/5-powerman-conf/">powerman.conf</a>(5).</i></p> <h2>ACTIONS</h2>
<dl> 
<dt><i>-1, --on</i></dt> 
<dd>Power ON targets.</dd> 
<dt><i>-0, --off</i></dt> 
<dd>Power OFF targets.</dd> 
<dt><i>-c, --cycle</i></dt> 
<dd>Power cycle targets.</dd> 
<dt><i>-q, --query</i></dt> 
<dd>Query plug status of targets, if specified, or all targets if not. Status is not cached; each time this option is used, powermand queries the appropriate devices. Targets connected to devices that could not be contacted (e.g. due to network failure) or had some other type of error or are reported as status &quot;unknown&quot;. If possible, output will be compressed into host ranges.</dd> 
<dt><i>-l, --list</i></dt> 
<dd>List available targets. If possible, output will be compressed into a host range (see TARGET SPECIFICATION below).</dd> 
<dt><i>-r, --reset</i></dt> 
<dd>Assert hardware reset for targets.</dd> 
<dt><i>-f, --flash</i></dt> 
<dd>Turn beacon ON for targets.</dd> 
<dt><i>-u, --unflash</i></dt> 
<dd>Turn beacon OFF for targets.</dd> 
<dt><i>-B, --beacon</i></dt> 
<dd>Query beacon status of targets, if specified, or all targets if not.</dd> 
<dt><i>-t, --temp</i></dt> 
<dd>Query node temperature of targets, if specified, or all targets if not. Temperature information is not interpreted by powerman and is reported as received from the device on one line per target, prefixed by target name.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><i>-h, --server-host host[:port]</i></dt> 
<dd>Connect to a powerman daemon on non-default host and optionally port.</dd> 
<dt><i>-x, --exprange</i></dt> 
<dd>Expand host ranges in query responses.</dd> 
<dt><i>-V, --version</i></dt> 
<dd>Display the powerman version number and exit.</dd> 
<dt><i>-L, --license</i></dt> 
<dd>Show powerman license information.</dd> 
<dt><i>-H, --help</i></dt> 
<dd>Show command usage.</dd> 
<dt><i>-g, --genders</i></dt> 
<dd>Interpret targets as genders attributes rather than node names. Each attribute is expanded to the list of nodes that have that attribute, then those lists are combined to make a list of target node names.</dd>
</dl> <h2>TEST/DEBUG OPTIONS</h2>
<p>The following options may be helpful in the test environment or when debugging device scripts.</p>
<dl> 
<dt><i>-T, --telemetry</i></dt> 
<dd>Causes device telemetry information to be displayed as commands are processed. Useful for debugging device scripts.</dd> 
<dt><i>-R, --retry-connect N</i></dt> 
<dd>Retry connect to server up to N times with a 100ms delay after each failure.</dd> 
<dt><i>-d, --device</i></dt> 
<dd>Displays device status information for the device(s) that control the targets, if specified, or all devices if not.</dd>
</dl> <h2>TARGET SPECIFICATION</h2>
<p><b>powerman</b> target hostnames may be specified as comma separated or space separated hostnames or host ranges. Host ranges are of the general form: prefix[n-m,l-k,...], where n &lt; m and l &lt; k, etc., This form should not be confused with regular expression character classes (also denoted by ``[]''). For example, foo[19] does not represent foo1 or foo9, but rather represents a degenerate range: foo19.</p>
<p>This range syntax is meant only as a convenience on clusters with a prefixNN naming convention and specification of ranges should not be considered necessary -- the list foo1,foo9 could be specified as such, or by the range foo[1,9].</p>
<p>Some examples of powerman targets follows:</p>
<p>Power on hosts bar,baz,foo01,foo02,...,foo05 <br/> powerman --on bar baz foo[01-05]</p>
<p>Power on hosts bar,foo7,foo9,foo10 <br/> powerman --on bar,foo[7,9-10]</p>
<p>Power on foo0,foo4,foo5 <br/> powerman --on foo[0,4-5]</p>
<p>As a reminder to the reader, some shells will interpret brackets ([ and ]) for pattern matching. Depending on your shell, it may be necessary to enclose ranged lists within quotes. For example, in tcsh, the last example above should be executed as:</p>
<pre>    powerman --on &quot;foo[0,4-5]&quot;</pre>
 <h2>FILES</h2>
<p>/usr/bin/powerman <br/> /usr/bin/pm</p>
 <h2>ORIGIN</h2>
<p>PowerMan was originally developed by Andrew Uselton on LLNL's Linux clusters. This software is open source and distributed under the terms of the GNU GPL.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-powerman/">powerman</a></b>(1), <b><a href="/docs/linux/man/8-powermand/">powermand</a></b>(8), <b><a href="/docs/linux/man/8-httppower/">httppower</a></b>(8), <b><a href="/docs/linux/man/8-plmpower/">plmpower</a></b>(8), <b><a href="/docs/linux/man/8-vpcd/">vpcd</a></b>(8), <b><a href="/docs/linux/man/5-powerman-conf/">powerman.conf</a></b>(5), <b><a href="/docs/linux/man/5-powerman-dev/">powerman.dev</a></b>(5).</p>
<p><b>http://github.com/chaos/powerman</b></p>

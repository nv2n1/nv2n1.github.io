---

title: "condor_ping(1)"
name: "condor_ping"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_ping/"
description: "Attempt a security negotiation to determine if it succeeds"
---

<p>condor_ping – HTCondor Manual</p>
<p>Attempt a security negotiation to determine if it succeeds</p>
 <h2>SYNOPSIS</h2>
<p>condor_ping [-help | -version ]</p><p>condor_ping [-debug ] [-address &lt;a.b.c.d:port&gt;] [-pool host name] [-name daemon name] [-type subsystem] [-config filename] [-quiet | -table | -verbose | -long | -format | -af ] token [token [...] ]</p><h2>DESCRIPTION</h2>
<p><i>condor_ping</i> attempts a security negotiation to discover whether the configuration is set such that the negotiation succeeds. The target of the negotiation is defined by one or a combination of the <b>address</b>, <b>pool</b>, <b>name</b>, or <b>type</b> options. If no target is specified, the default target is the <i>condor_schedd</i> daemon on the local machine.</p>
<p>One or more <i>token</i> s may be listed, thereby specifying one or more authorization level to impersonate in security negotiation. A token is the value <b>ALL</b>, an authorization level, a command name, or the integer value of a command. The many command names and their associated integer values will more likely be used by experts, and they are defined in the file <b>condor_includes/condor_commands.h</b>.</p>
<p>An authorization level may be one of the following strings. If <b>ALL</b> is listed, then negotiation is attempted for each of these possible authorization levels. Note that OWNER is no longer used in HTCondor, but is kept here for use when talking to older daemons (prior to 9.9.0).</p> <p>READ WRITE ADMINISTRATOR SOAP CONFIG OWNER DAEMON NEGOTIATOR ADVERTISE_MASTER ADVERTISE_STARTD ADVERTISE_SCHEDD CLIENT</p><h2>OPTIONS</h2> <dl> 
<dt><b>-help</b></dt> 
<dd>Display usage information</dd> 
<dt><b>-version</b></dt> 
<dd>Display version information</dd> 
<dt><b>-debug</b></dt> 
<dd>Print extra debugging information as the command executes.</dd> 
<dt><b>-config</b> <i>filename</i></dt> 
<dd>Attempt the negotiation based on the contents of the configuration file contents in file <i>filename</i>.</dd> 
<dt><b>-address</b> <i>&lt;a.b.c.d:port&gt;</i></dt> 
<dd>Target the given IP address with the negotiation attempt.</dd> 
<dt><b>-pool</b> <i>hostname</i></dt> 
<dd>Target the given <i>host</i> with the negotiation attempt. May be combined with specifications defined by <b>name</b> and <b>type</b> options.</dd> 
<dt><b>-name</b> <i>daemonname</i></dt> 
<dd>Target the daemon given by <i>daemonname</i> with the negotiation attempt.</dd> 
<dt><b>-type</b> <i>subsystem</i></dt> 
<dd>Target the daemon identified by <i>subsystem</i>, one of the values of the predefined <b>$(SUBSYSTEM)</b> macro.</dd> 
<dt><b>-quiet</b></dt> 
<dd>Set exit status only; no output displayed.</dd> 
<dt><b>-table</b></dt> 
<dd>Output is displayed with one result per line, in a table format.</dd> 
<dt><b>-verbose</b></dt> 
<dd>Display all available output.</dd> 
<dt><b>-long</b></dt> 
<dd>Display result classads.</dd> 
<dt><b>-format</b> <i>fmt attr</i></dt> 
<dd>(Custom option) Display attribute or expression <i>attr</i> in format <i>fmt</i>. To display the attribute or expression the format must contain a single <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-style conversion specifier. Attributes must be from the resource ClassAd. Expressions are ClassAd expressions and may refer to attributes in the resource ClassAd. If the attribute is not present in a given ClassAd and cannot be parsed as an expression, then the format option will be silently skipped. %r prints the unevaluated, or raw values. The conversion specifier must match the type of the attribute or expression. %s is suitable for strings such as <b>Name</b>, %d for integers such as <b>LastHeardFrom</b>, and %f for floating point numbers such as LoadAvg &lt;href=&quot;../classad-attributes/machine-classad-attributes.html#LoadAvg&quot;&gt;. %v identifies the type of the attribute, and then prints the value in an appropriate format. %V identifies the type of the attribute, and then prints the value in an appropriate format as it would appear in the <b>-long</b> format. As an example, strings used with %V will have quote marks. An incorrect format will result in undefined behavior. Do not use more than one conversion specifier in a given format. More than one conversion specifier will result in undefined behavior. To output multiple attributes repeat the <b>-format</b> option once for each desired attribute. Like <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-style formats, one may include other text that will be reproduced directly. A format without any conversion specifiers may be specified, but an attribute is still required. Include a backslash followed by an 'n' to specify a line break.</dd> 
<dt><b>-autoformat[:lhVr,tng]</b> <i>attr1 [attr2 ...]</i> or <b>-af[:lhVr,tng]</b> <i>attr1 [attr2 ...]</i></dt> 
<dd>(Output option) Display attribute(s) or expression(s) formatted in a default way according to attribute types. This option takes an arbitrary number of attribute names as arguments, and prints out their values, with a space between each value and a newline character after the last value. It is like the <b>-format</b> option without format strings. This output option does not work in conjunction with the <b>-run</b> option. <p>It is assumed that no attribute names begin with a dash character, so that the next word that begins with dash is the start of the next option. The <b>autoformat</b> option may be followed by a colon character and formatting qualifiers to deviate the output formatting from the default:</p> <p><b>l</b> label each field,</p> <p><b>h</b> print column headings before the first line of output,</p> <p><b>V</b> use %V rather than %v for formatting (string values are quoted),</p> <p><b>r</b> print &quot;raw&quot;, or unevaluated values,</p> <p><b>,</b> add a comma character after each field,</p> <p><b>t</b> add a tab character before each field instead of the default space character,</p> <p><b>n</b> add a newline character after each field,</p> <p><b>g</b> add a newline character between ClassAds, and suppress spaces before each field.</p> <p>Use <b>-af:h</b> to get tabular values with headings.</p> <p>Use <b>-af:lrng</b> to get -long equivalent format.</p> <p>The newline and comma characters may not be used together. The <b>l</b> and <b>h</b> characters may not be used together.</p> </dd>
</dl>
<h2>EXAMPLES</h2>
<p>The example Unix command</p> 
<pre>$ condor_ping  -address &quot;&lt;127.0.0.1:9618&gt;&quot; -table READ WRITE DAEMON
</pre>
<p>places double quote marks around the sinful string to prevent the less than and the greater than characters from causing redirect of input and output. The given IP address is targeted with 3 attempts to negotiate: one at the <b>READ</b> authorization level, one at the <b>WRITE</b> authorization level, and one at the <b>DAEMON</b> authorization level.</p> <h2>EXIT STATUS</h2>
<p><i>condor_ping</i> will exit with the status value of the negotiation it attempted, where 0 (zero) indicates success, and 1 (one) indicates failure. If multiple security negotiations were attempted, the exit status will be the logical OR of all values.</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>

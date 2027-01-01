---
title: "lttng-event-rule(7)"
name: "lttng-event-rule"
section: "7"
letter: "l"
url: "/docs/linux/man/7-lttng-event-rule/"
description: "lttng-event-rule – Common LTTng event rule specification"
---

<p>lttng-event-rule – Common LTTng event rule specification</p> <h2>SYNOPSIS</h2>
<p>Specify an event rule to match Linux kernel tracepoint or system call events:</p><pre><code>--type=(kernel:tracepoint | kernel:syscall[:entry|:exit|:entry+exit])]
[--name=NAME] [--filter=EXPR]</code></pre><p>Specify an event rule to match Linux kernel kprobe or user space probe events:</p><pre><code>--type=(kernel:kprobe | kernel:uprobe) --location=LOC
[--event-name=EVENTNAME]</code></pre><p>Specify an event rule to match user space tracepoint events:</p><pre><code>--type=user:tracepoint [--name=NAME] [--exclude-name=XNAME]...
[--log-level=(LOGLEVEL | LOGLEVEL.. | ..)] [--filter=EXPR]</code></pre><p>Specify an event rule to match Java/Python logging events:</p><pre><code>--type=(jul | log4j | log4j2 | python):logging [--name=NAME]
[--log-level=(LOGLEVEL | LOGLEVEL.. | ..)] [--filter=EXPR]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page shows how to specify an LTTng event rule on the command line.</p>
<p>As of LTTng 2.15.1, the command-line options documented here only apply to the <b>event-rule-matches</b> trigger condition specifier (see <b><a href="/docs/linux/man/1-lttng-add-trigger/">lttng-add-trigger</a></b>(1)).</p>
<p>See <b>lttng-concepts</b>(7) to learn more about instrumentation points, events, and event rules.</p>
<p><b>Note</b> <br/>
</p> <p>This manual page only describes the common event rule options. The <b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1) commands which require an event rule specification may accept or require other options and arguments, depending on the context.</p>
<p>For example, the <b><a href="/docs/linux/man/1-lttng-add-trigger/">lttng-add-trigger</a></b>(1) command also accepts <b>--capture</b> options with the <b>event-rule-matches</b> trigger condition.</p>
 <h3>Overview of event rule condtions</h3>
<p>For LTTng to emit an event <i>E</i>, <i>E</i> must satisfy <b>all</b> the conditions of an event rule, that is:</p>

<p>•The instrumentation point from which LTTng creates <i>E</i> has a specific type.</p><p>See the “Instrumentation point type condition” section below.</p> 
<p>•A pattern matches the name of <i>E</i> while another pattern doesn’t.</p><p>See the “Event name condition” section below.</p> 
<p>•The log level of the instrumentation point from which LTTng creates <i>E</i> is at least as severe as some value, or is exactly some value.</p><p>See the “Instrumentation point log level condition” section below.</p> 
<p>•The fields of the payload of <i>E</i> and the current context fields satisfy a filter expression.</p><p>See the “Event payload and context filter condition” section below.</p> <p>The dedicated command-line options of most conditions are optional: if you don’t specify the option, the associated condition is always satisfied.</p> <h3>Instrumentation point type condition</h3>
<p>An event <i>E</i> satisfies the instrumentation point type condition of an event rule if the instrumentation point from which LTTng creates <i>E</i> is, depending on the argument of the <b>--type</b> option:</p>
<p><b>kernel:tracepoint</b></p>
<p>An LTTng kernel tracepoint, that is, a statically defined point in the source code of the kernel image or of a kernel module with LTTng kernel tracer macros.</p><p>List the available Linux kernel tracepoints with <b>lttng list --kernel</b>. See <b><a href="/docs/linux/man/1-lttng-list/">lttng-list</a></b>(1) to learn more.</p> <p><b>kernel:syscall:entry</b>, <b>kernel:syscall:exit</b>, <b>kernel:syscall:entry+exit</b></p>
<p>The entry, exit, or entry and exit of a Linux kernel system call.</p><p>List the available Linux kernel system call instrumentation points with <b>lttng list --kernel --syscall</b>. See <b><a href="/docs/linux/man/1-lttng-list/">lttng-list</a></b>(1) to learn more.</p> <p><b>kernel:kprobe</b></p>
<p>A Linux kprobe, that is, a single probe dynamically placed in the compiled kernel code.</p><p>You must specify the kprobe location with the <b>--location</b> option.</p>
<p>The payload of a Linux kprobe event is empty.</p> <p><b>kernel:uprobe</b></p>
<p>A Linux user space probe, that is, a single probe dynamically placed at the entry of a compiled user space application/library function through the kernel.</p><p>LTTng 2.15.1 supports the ELF and SystemTap User-level Statically Defined Tracing (USDT; a DTrace-style marker) probing methods. LTTng only supports USDT probes which are NOT reference-counted.</p>
<p>You must specify the user space probe location with the <b>--location</b> option.</p>
<p>The payload of a Linux user space probe event is empty.</p> <p><b>user:tracepoint</b></p>
<p>An LTTng user space tracepoint, that is, a statically defined point in the source code of a C/C++ application/library with LTTng user space tracer macros.</p><p>List the available user space tracepoints with <b>lttng list --userspace</b>. See <b><a href="/docs/linux/man/1-lttng-list/">lttng-list</a></b>(1) to learn more.</p> <p><b>jul:logging</b></p>
<p>A <b>java.util.logging</b> logging statement.</p><p>List the available <b>java.util.logging</b> loggers with <b>lttng list --jul</b>. See <b><a href="/docs/linux/man/1-lttng-list/">lttng-list</a></b>(1) to learn more.</p> <p><b>log4j:logging</b></p>
<p>An Apache log4j 1.x logging statement.</p><p>List the available Apache log4j 1.x loggers with <b>lttng list --log4j</b>. See <b><a href="/docs/linux/man/1-lttng-list/">lttng-list</a></b>(1) to learn more.</p> <p><b>log4j2:logging</b></p>
<p>An Apache Log4j 2 logging statement.</p><p>List the available Apache Log4j 2 loggers with <b>lttng list --log4j2</b>. See <b><a href="/docs/linux/man/1-lttng-list/">lttng-list</a></b>(1) to learn more.</p> <p><b>python:logging</b></p>
<p>A Python logging statement.</p><p>List the available Python loggers with <b>lttng list --python</b>. See <b><a href="/docs/linux/man/1-lttng-list/">lttng-list</a></b>(1) to learn more.</p> <h3>Event name condition</h3>
<p>An event <i>E</i> satisfies the event name condition of an event rule <i>ER</i> if the two following statements are true:</p>

<p>•You don’t specify the <b>--name</b>=<i>NAME</i> option or, depending on the instrumentation type condition (see the “Instrumentation point type condition” section above) of <i>ER</i>, <i>NAME</i> matches:</p><p><b>kernel:tracepoint</b>, <b>user:tracepoint</b></p>
<p>The full name of the tracepoint from which LTTng creates <i>E</i>.</p><p>Note that the full name of a user space tracepoint is <i>PROVIDER</i><b>:</b><i>NAME</i>, where <i>PROVIDER</i> is the tracepoint provider name and <i>NAME</i> is the tracepoint name.</p> <p><b>jul:logging</b>, <b>log4j:logging</b>, <b>log4j2:logging</b>, <b>python:logging</b></p>
<p>The name of the Java or Python logger from which LTTng creates <i>E</i>.</p>
<p><b>kernel:syscall:entry</b>, <b>kernel:syscall:exit</b>, <b>kernel:syscall:entry+exit</b></p>
<p>The name of the system call, without any <b>sys_</b> prefix, from which LTTng creates <i>E</i>.</p> 
<p>•You don’t specify any <b>--exclude-name</b>=<i>XNAME</i> option or none of the <i>XNAME</i> arguments matches the full name of the user space tracepoint from which LTTng creates <i>E</i>.</p><p>The <b>--exclude-name</b> option is only available with the <b>--type</b>=<b>user:tracepoint</b> option.</p> <p>This condition is only meaningful for the LTTng tracepoint, logging statement, and Linux system call instrumentation point types: it’s always satisfied for the other types.</p>
<p>In all cases, <i>NAME</i> and <i>XNAME</i> are globbing patterns: the <b>*</b> character means “match anything”. To match a literal <b>*</b> character, use <b>\*</b>.</p>
<p><b>Important</b> <br/>
</p> <p>Make sure to <b>single-quote</b> <i>NAME</i> and <i>XNAME</i> when they contain the <b>*</b> character and when you run an <b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1) command from a shell.</p>
 <p>As of LTTng 2.15.1, not specifying the <b>--name</b> option is equivalent to specifying <b>--name</b>=<b>'*´</b>, but this default may change in the future.</p> <h3>Instrumentation point log level condition</h3>
<p>An event <i>E</i> satisfies the instrumentation point log level condition of an event rule if either:</p>

<p>•You specify the <b>--log-level</b>=<b>..</b> option or you don’t specify the <b>--log-level</b> option.</p><p>Defaulting to <b>--log-level</b>=<b>..</b> when you don’t specify the <b>--log-level</b> option is specific to LTTng 2.15.1 and may change in the future.</p> 
<p>•The log level of the LTTng user space tracepoint or logging statement from which LTTng creates <i>E</i> is:</p><p>With the <b>--log-level</b>=<i>LOGLEVEL</i><b>..</b> option</p>
<p>At least as severe as <i>LOGLEVEL</i>.</p>
<p>With the <b>--log-level</b>=<i>LOGLEVEL</i> option</p>
<p>Exactly <i>LOGLEVEL</i>.</p> <p>As of LTTng 2.15.1, the <b>..</b><i>LOGLEVEL</i> and <i>LOGLEVEL</i><b>..</b><i>LOGLEVEL</i> formats are NOT supported.</p>
<p>This condition is only meaningful for the LTTng user space tracepoint and logging statement instrumentation point types: it’s always satisfied for other types.</p>
<p>The available values of <i>LOGLEVEL</i> are, depending on the argument of the <b>--type</b> option, from the most to the least severe:</p>
<p><b>user:tracepoint</b></p> 
<p>•<b>EMERG</b> (0)</p>

<p>•<b>ALERT</b> (1)</p>

<p>•<b>CRIT</b> (2)</p>

<p>•<b>ERR</b> (3)</p>

<p>•<b>WARNING</b> (4)</p>

<p>•<b>NOTICE</b> (5)</p>

<p>•<b>INFO</b> (6)</p>

<p>•<b>DEBUG_SYSTEM</b> (7)</p>

<p>•<b>DEBUG_PROGRAM</b> (8)</p>

<p>•<b>DEBUG_PROCESS</b> (9)</p>

<p>•<b>DEBUG_MODULE</b> (10)</p>

<p>•<b>DEBUG_UNIT</b> (11)</p>

<p>•<b>DEBUG_FUNCTION</b> (12)</p>

<p>•<b>DEBUG_LINE</b> (13)</p>

<p>•<b>DEBUG</b> (14)</p> <p><b>jul:logging</b></p> 
<p>•<b>OFF</b> (<b>INT32_MAX</b>)</p>

<p>•<b>SEVERE</b> (1000)</p>

<p>•<b>WARNING</b> (900)</p>

<p>•<b>INFO</b> (800)</p>

<p>•<b>CONFIG</b> (700)</p>

<p>•<b>FINE</b> (500)</p>

<p>•<b>FINER</b> (400)</p>

<p>•<b>FINEST</b> (300)</p>

<p>•<b>ALL</b> (<b>INT32_MIN</b>)</p> <p><b>log4j:logging</b></p> 
<p>•<b>OFF</b> (<b>INT32_MAX</b>)</p>

<p>•<b>FATAL</b> (50000)</p>

<p>•<b>ERROR</b> (40000)</p>

<p>•<b>WARN</b> (30000)</p>

<p>•<b>INFO</b> (20000)</p>

<p>•<b>DEBUG</b> (10000)</p>

<p>•<b>TRACE</b> (5000)</p>

<p>•<b>ALL</b> (<b>INT32_MIN</b>)</p> <p><b>log4j2:logging</b></p> 
<p>•<b>OFF</b> (<b>0</b>)</p>

<p>•<b>FATAL</b> (100)</p>

<p>•<b>ERROR</b> (200)</p>

<p>•<b>WARN</b> (300)</p>

<p>•<b>INFO</b> (400)</p>

<p>•<b>DEBUG</b> (500)</p>

<p>•<b>TRACE</b> (600)</p>

<p>•<b>ALL</b> (<b>INT32_MAX</b>)</p> <p><b>python:logging</b></p> 
<p>•<b>CRITICAL</b> (50)</p>

<p>•<b>ERROR</b> (40)</p>

<p>•<b>WARNING</b> (30)</p>

<p>•<b>INFO</b> (20)</p>

<p>•<b>DEBUG</b> (10)</p>

<p>•<b>NOTSET</b> (0)</p> <h3>Event payload and context filter condition</h3>
<p>An event <i>E</i> satisfies the event payload and context filter condition of an event rule if the <b>--filter</b>=<i>EXPR</i> option is missing or if <i>EXPR</i> is <i>true</i>.</p>
<p>This condition is only meaningful for the LTTng tracepoint and Linux system call instrumentation point types: it’s always satisfied for other types.</p>
<p><i>EXPR</i> can contain references to the payload fields of <i>E</i> and to the current context fields.</p>
<p><b>Important</b> <br/>
</p> <p>Make sure to <b>single-quote</b> <i>EXPR</i> when you run an <b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1) command from a shell, as filter expressions typically include characters having a special meaning for most shells.</p>
 <p>The expected syntax of <i>EXPR</i> is similar to the syntax of a C language conditional expression (an expression which an <b>if</b> statement can evaluate), but there are a few differences:</p>

<p>•A <i>NAME</i> expression identifies an event payload field named <i>NAME</i> (a C identifier).</p><p>Use the C language dot and square bracket notations to access nested structure and array/sequence fields. You can only use a constant, positive integer number within square brackets. If the index is out of bounds, <i>EXPR</i> is <i>false</i>.</p>
<p>The value of an enumeration field is an integer.</p>
<p>When a field expression doesn’t exist, <i>EXPR</i> is <i>false</i>.</p>
<p>Examples: <b>my_field</b>, <b>target_cpu</b>, <b>seq[7]</b>, <b>msg.user[1].data[2][17]</b>.</p> 
<p>•A <b>$ctx.</b><i>TYPE</i> expression identifies the statically-known context field having the type <i>TYPE</i> (a C identifier).</p><p>List the available statically-known context field names with the <b><a href="/docs/linux/man/1-lttng-add-context/">lttng-add-context</a></b>(1) command. As of LTTng 2.15.1, context field names starting with <b>perf:</b> aren’t supported.</p>
<p>When a field expression doesn’t exist, <i>EXPR</i> is <i>false</i>.</p>
<p>Examples: <b>$ctx.prio</b>, <b>$ctx.gid</b>, <b>$ctx.preemptible</b>.</p> 
<p>•A <b>$app.</b><i>PROVIDER</i><b>:</b><i>TYPE</i> expression identifies the application-specific context field having the type <i>TYPE</i> (a C identifier) from the provider <i>PROVIDER</i> (a C identifier).</p><p>When a field expression doesn’t exist, <i>EXPR</i> is <i>false</i>.</p>
<p>Example: <b>$app.server:cur_user</b>.</p> 
<p>•Compare strings, either string fields or string literals (double-quoted), with the <b>==</b> and <b>!=</b> operators.</p><p>When comparing to a string literal, the <b>*</b> character means “match anything”. To match a literal <b>*</b> character, use <b>\*</b>.</p>
<p>Examples: <b>my_field == &quot;user34&quot;</b>, <b>my_field == my_other_field</b>, <b>my_field == &quot;192.168.*&quot;</b>.</p> 
<p>•The precedence table of the operators which are supported in <i>EXPR</i> is as follows. In this table, the highest precedence is 1:</p><table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Precedence</b></td> <td style="vertical-align: top;"><b>Operator</b></td> <td style="vertical-align: top;"><b>Description</b></td> <td style="vertical-align: top;"><b>Associativity</b></td> </tr> <tr> <td style="vertical-align: top;">1</td> <td style="vertical-align: top;"><b>-</b></td> <td style="vertical-align: top;">Unary minus</td> <td style="vertical-align: top;">Right-to-left</td> </tr> <tr> <td style="vertical-align: top;">1</td> <td style="vertical-align: top;"><b>+</b></td> <td style="vertical-align: top;">Unary plus</td> <td style="vertical-align: top;">Right-to-left</td> </tr> <tr> <td style="vertical-align: top;">1</td> <td style="vertical-align: top;"><b>!</b></td> <td style="vertical-align: top;">Logical NOT</td> <td style="vertical-align: top;">Right-to-left</td> </tr> <tr> <td style="vertical-align: top;">1</td> <td style="vertical-align: top;"><b>~</b></td> <td style="vertical-align: top;">Bitwise NOT</td> <td style="vertical-align: top;">Right-to-left</td> </tr> <tr> <td style="vertical-align: top;">2</td> <td style="vertical-align: top;"><b>&lt;&lt;</b></td> <td style="vertical-align: top;">Bitwise left shift</td> <td style="vertical-align: top;">Left-to-right</td> </tr> <tr> <td style="vertical-align: top;">2</td> <td style="vertical-align: top;"><b>&gt;&gt;</b></td> <td style="vertical-align: top;">Bitwise right shift</td> <td style="vertical-align: top;">Left-to-right</td> </tr> <tr> <td style="vertical-align: top;">3</td> <td style="vertical-align: top;"><b>&amp;</b></td> <td style="vertical-align: top;">Bitwise AND</td> <td style="vertical-align: top;">Left-to-right</td> </tr> <tr> <td style="vertical-align: top;">4</td> <td style="vertical-align: top;"><b>^</b></td> <td style="vertical-align: top;">Bitwise XOR</td> <td style="vertical-align: top;">Left-to-right</td> </tr> <tr> <td style="vertical-align: top;">5</td> <td style="vertical-align: top;"><b>|</b></td> <td style="vertical-align: top;">Bitwise OR</td> <td style="vertical-align: top;">Left-to-right</td> </tr> <tr> <td style="vertical-align: top;">6</td> <td style="vertical-align: top;"><b>&lt;</b></td> <td style="vertical-align: top;">Less than</td> <td style="vertical-align: top;">Left-to-right</td> </tr> <tr> <td style="vertical-align: top;">6</td> <td style="vertical-align: top;"><b>&lt;=</b></td> <td style="vertical-align: top;">Less than or equal to</td> <td style="vertical-align: top;">Left-to-right</td> </tr> <tr> <td style="vertical-align: top;">6</td> <td style="vertical-align: top;"><b>&gt;</b></td> <td style="vertical-align: top;">Greater than</td> <td style="vertical-align: top;">Left-to-right</td> </tr> <tr> <td style="vertical-align: top;">6</td> <td style="vertical-align: top;"><b>&gt;=</b></td> <td style="vertical-align: top;">Greater than or equal to</td> <td style="vertical-align: top;">Left-to-right</td> </tr> <tr> <td style="vertical-align: top;">7</td> <td style="vertical-align: top;"><b>==</b></td> <td style="vertical-align: top;">Equal to</td> <td style="vertical-align: top;">Left-to-right</td> </tr> <tr> <td style="vertical-align: top;">7</td> <td style="vertical-align: top;"><b>!=</b></td> <td style="vertical-align: top;">Not equal to</td> <td style="vertical-align: top;">Left-to-right</td> </tr> <tr> <td style="vertical-align: top;">8</td> <td style="vertical-align: top;"><b>&amp;&amp;</b></td> <td style="vertical-align: top;">Logical AND</td> <td style="vertical-align: top;">Left-to-right</td> </tr> <tr> <td style="vertical-align: top;">9</td> <td style="vertical-align: top;"><b>||</b></td> <td style="vertical-align: top;">Logical OR</td> <td style="vertical-align: top;">Left-to-right</td> </tr>
</table>
<p>Parentheses are supported to bypass the default order.</p>
<p><b>Important</b> <br/>
</p>
<p>Unlike the C language, the bitwise AND and OR operators (<b>&amp;</b> and <b>|</b>) in <i>EXPR</i> take precedence over relational operators (<b>&lt;</b>, <b>&lt;=</b>, <b>&gt;</b>, <b>&gt;=</b>, <b>==</b>, and <b>!=</b>). This means the expression <b>2 &amp; 2 == 2</b> is <i>true</i> while the equivalent C expression is <i>false</i>.</p>
<p>The arithmetic operators are NOT supported.</p><p>LTTng first casts all integer constants and fields to signed 64-bit integers. The representation of negative integers is two’s complement. This means that, for example, the signed 8-bit integer field 0xff (-1) becomes 0xffffffffffffffff (still -1) once casted.</p>
<p>Before a bitwise operator is applied, LTTng casts all its operands to unsigned 64-bit integers, and then casts the result back to a signed 64-bit integer. For the bitwise NOT operator, it’s the equivalent of this C expression:</p>
 <pre>(int64_t) ~((uint64_t) val)</pre> <p>For the binary bitwise operators, it’s the equivalent of those C expressions:</p>
 <pre>(int64_t) ((uint64_t) lhs &gt;&gt; (uint64_t) rhs)
(int64_t) ((uint64_t) lhs &lt;&lt; (uint64_t) rhs)
(int64_t) ((uint64_t) lhs &amp; (uint64_t) rhs)
(int64_t) ((uint64_t) lhs ^ (uint64_t) rhs)
(int64_t) ((uint64_t) lhs | (uint64_t) rhs)</pre> <p>If the right-hand side of a bitwise shift operator (<b>&lt;&lt;</b> and <b>&gt;&gt;</b>) is not in the [0, 63] range, then <i>EXPR</i> is <i>false</i>.</p> <p><i>EXPR</i> examples:</p>
 <pre>msg_id == 23 &amp;&amp; size &gt;= 2048</pre>  <pre>$ctx.procname == &quot;lttng*&quot; &amp;&amp; (!flag || poel &lt; 34)</pre>  <pre>$app.my_provider:my_context == 17.34e9 || some_enum &gt;= 14</pre>  <pre>$ctx.cpu_id == 2 &amp;&amp; filename != &quot;*.log&quot;</pre>  <pre>eax_reg &amp; 0xff7 == 0x240 &amp;&amp; x[4] &gt;&gt; 12 &lt;= 0x1234</pre> <h3>Migration from a recording event rule specification</h3>
<p>Since LTTng 2.13, what this manual page documents is the standard, common way to specify an LTTng event rule.</p>
<p>With the <b><a href="/docs/linux/man/1-lttng-enable-event/">lttng-enable-event</a></b>(1) command, you also specify an event rule, but with deprecated options and arguments.</p>
<p>The following table shows how to translate from the <b><a href="/docs/linux/man/1-lttng-enable-event/">lttng-enable-event</a></b>(1) options and arguments to the common event rule specification options:</p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Recording event rule option(s)/argument(s)</b></td> <td style="vertical-align: top;"><b>Common event rule option(s)</b></td> </tr> <tr> <td style="vertical-align: top;"><b>--kernel</b> and <b>--tracepoint</b></td> <td style="vertical-align: top;"><b>--type</b>=<b>kernel:tracepoint</b></td> </tr> <tr> <td style="vertical-align: top;"><b>--kernel</b> and <b>--syscall</b></td> <td style="vertical-align: top;"><b>--type</b>=<b>kernel:syscall:entry+exit</b></td> </tr> <tr> <td style="vertical-align: top;"><b>--probe</b>=<i>LOC</i> and <i>RECORDNAME</i> (non-option)</td> <td style="vertical-align: top;"><b>--type</b>=<b>kernel:kprobe</b>, <b>--location</b>=<i>LOC</i>, and <b>--event-name</b>=<i>RECORDNAME</i></td> </tr> <tr> <td style="vertical-align: top;"><b>--userspace-probe</b>=<i>LOC</i> and <i>RECORDNAME</i> (non-option)</td> <td style="vertical-align: top;"><b>--type</b>=<b>kernel:uprobe</b>, <b>--location</b>=<i>LOC</i>, and <b>--event-name</b>=<i>RECORDNAME</i></td> </tr> <tr> <td style="vertical-align: top;"><b>--function</b>=<i>LOC</i> and <i>RECORDNAME</i> (non-option)</td> <td style="vertical-align: top;">Not available as of LTTng 2.15.1</td> </tr> <tr> <td style="vertical-align: top;"><b>--userspace</b> and <b>--tracepoint</b></td> <td style="vertical-align: top;"><b>--type</b>=<b>user:tracepoint</b></td> </tr> <tr> <td style="vertical-align: top;"><b>--jul</b> and <b>--tracepoint</b></td> <td style="vertical-align: top;"><b>--type</b>=<b>jul:logging</b></td> </tr> <tr> <td style="vertical-align: top;"><b>--log4j</b> and <b>--tracepoint</b></td> <td style="vertical-align: top;"><b>--type</b>=<b>log4j:logging</b></td> </tr> <tr> <td style="vertical-align: top;"><b>--log4j2</b> and <b>--tracepoint</b></td> <td style="vertical-align: top;"><b>--type</b>=<b>log4j2:logging</b></td> </tr> <tr> <td style="vertical-align: top;"><b>--python</b> and <b>--tracepoint</b></td> <td style="vertical-align: top;"><b>--type</b>=<b>python:logging</b></td> </tr> <tr> <td style="vertical-align: top;"><i>NAME</i> (non-option)</td> <td style="vertical-align: top;"><b>--name</b>=<i>NAME</i></td> </tr> <tr> <td style="vertical-align: top;"><b>--all</b></td> <td style="vertical-align: top;"><b>--name</b>=<b>'*´</b> or no <b>--name</b> option</td> </tr> <tr> <td style="vertical-align: top;"><b>--exclude</b>=<i>XNAME</i>[<b>,</b><i>XNAME</i>]...</td> <td style="vertical-align: top;"><b>--exclude-name</b>=<i>XNAME</i> for each <i>XNAME</i></td> </tr> <tr> <td style="vertical-align: top;"><b>--loglevel</b>=<i>LOGLEVEL</i></td> <td style="vertical-align: top;"><b>--log-level</b>=<i>LOGLEVEL</i><b>..</b></td> </tr> <tr> <td style="vertical-align: top;"><b>--loglevel-only</b>=<i>LOGLEVEL</i></td> <td style="vertical-align: top;"><b>--log-level</b>=<i>LOGLEVEL</i></td> </tr> <tr> <td style="vertical-align: top;"><b>--filter</b>=<i>EXPR</i></td> <td style="vertical-align: top;"><b>--filter</b>=<i>EXPR</i></td> </tr>
</table>
 <h2>OPTIONS</h2> <h3>Instrumentation point type condition</h3>
<p>See the “Instrumentation point type condition” section above.</p>
<p><b>-E</b> <i>NAME</i>, <b>--event-name</b>=<i>NAME</i></p>
<p>With the <b>--type</b>=<b>kernel:kprobe</b> or <b>--type</b>=<b>kernel:uprobe</b> option, set the name of the emitted events to <i>NAME</i> instead of the <i>LOC</i> argument of the <b>--location</b>=<i>LOC</i> option.</p><p>Defaulting to <i>LOC</i> is specific to LTTng 2.15.1 and may change in the future.</p> <p><b>-L</b> <i>LOC</i>, <b>--location</b>=<i>LOC</i></p> <p>With the <b>--type</b>=<b>kernel:kprobe</b> option</p>
<p>Set the location of the Linux kprobe to insert to <i>LOC</i>.</p><p><i>LOC</i> is one of:</p>

<p>•An address (<b>0x</b> hexadecimal prefix supported).</p>

<p>•A symbol name.</p>

<p>•A symbol name and an offset (<i>SYMBOL</i><b>+</b><i>OFFSET</i> format).</p> <p>With the <b>--type</b>=<b>kernel:uprobe</b> option</p>
<p>Set the location of the user space probe to insert to <i>LOC</i>.</p><p><i>LOC</i> is one of:</p>
<p>[<b>elf:</b>]<i>PATH</i><b>:</b><i>SYMBOL</i></p>
<p>An available symbol within a user space application or library.</p><p><i>PATH</i></p>
<p>Application or library path.</p><p>One of:</p>

<p>•An absolute path.</p>

<p>•A relative path.</p>

<p>•The name of an application as found in the directories listed in the <b>PATH</b> environment variable.</p> <p><i>SYMBOL</i></p>
<p>Symbol name of the function of which to instrument the entry.</p><p><i>SYMBOL</i> can be any defined code symbol in the output of the <b><a href="/docs/linux/man/1-nm/">nm</a></b>(1) command, including with its <b>--dynamic</b> option, which lists dynamic symbols.</p> <p>As of LTTng 2.15.1, not specifying <b>elf:</b> is equivalent to specifying it, but this default may change in the future.</p>
<p>Examples:</p>

<p>•<b>/usr/lib/libc.so.6:malloc</b></p>

<p>•<b>./myapp:createUser</b></p>

<p>•<b>elf:httpd:ap_run_open_htaccess</b></p> <p><b>sdt:</b><i>PATH</i><b>:</b><i>PROVIDER</i><b>:</b><i>NAME</i></p>
<p>A SystemTap User-level Statically Defined Tracing (USDT) probe within a user space application or library.</p><p><i>PATH</i></p>
<p>Application or library path.</p><p>This can be:</p>

<p>•An absolute path.</p>

<p>•A relative path.</p>

<p>•The name of an application as found in the directories listed in the <b>PATH</b> environment variable.</p> <p><i>PROVIDER</i>, <i>NAME</i></p>
<p>USDT provider and probe names.</p><p>For example, with the following USDT probe:</p>
 <pre>DTRACE_PROBE2(&quot;server&quot;, &quot;accept_request&quot;,
              request_id, ip_addr);</pre> <p>The provider/probe name pair is <b>server:accept_request</b>.</p> <p>Example: <b>sdt:./build/server:server:accept_request</b></p> <p><b>-t</b> <i>TYPE</i>, <b>--type</b>=<i>TYPE</i></p>
<p>Only match events which LTTng creates from an instrumentation point having the type <i>TYPE</i>.</p><p><i>TYPE</i> is one of:</p>
<p><b>kernel:tracepoint</b></p>
<p>LTTng kernel tracepoint.</p><p>As of LTTng 2.15.1, <b>kernel</b> is an alias, but this may change in the future.</p> <p><b>user:tracepoint</b></p>
<p>LTTng user space tracepoint.</p><p>As of LTTng 2.15.1, <b>user</b> is an alias, but this may change in the future.</p> <p><b>kernel:syscall:entry</b></p>
<p>Linux system call entry.</p><p>As of LTTng 2.15.1, <b>syscall:entry</b> is an alias, but this may change in the future.</p> <p><b>kernel:syscall:exit</b></p>
<p>Linux system call exit.</p><p>As of LTTng 2.15.1, <b>syscall:exit</b> is an alias, but this may change in the future.</p> <p><b>kernel:syscall:entry+exit</b></p>
<p>Linux system call entry and exit (two distinct instrumentation points).</p><p>As of LTTng 2.15.1, the following are aliases, but this may change in the future:</p>

<p>•<b>syscall:entry+exit</b></p>

<p>•<b>kernel:syscall</b></p>

<p>•<b>syscall</b></p> <p><b>kernel:kprobe</b></p>
<p>Linux kprobe.</p><p>As of LTTng 2.15.1, <b>kprobe</b> is an alias, but this may change in the future.</p>
<p>You must specify the location of the kprobe to insert with the <b>--location</b> option.</p>
<p>You may specify the name of the emitted events with the <b>--event-name</b> option.</p> <p><b>kernel:uprobe</b></p>
<p>Linux user space probe.</p><p>You must specify the location of the user space probe to insert with the <b>--location</b> option.</p>
<p>You may specify the name of the emitted events with the <b>--event-name</b> option.</p> <p><b>jul:logging</b></p>
<p><b>java.util.logging</b> logging statement.</p><p>As of LTTng 2.15.1, <b>jul</b> is an alias, but this may change in the future.</p> <p><b>log4j:logging</b></p>
<p>Apache log4j 1.x logging statement.</p><p>As of LTTng 2.15.1, <b>log4j</b> is an alias, but this may change in the future.</p> <p><b>log4j2:logging</b></p>
<p>Apache Log4j 2 logging statement.</p><p>As of LTTng 2.15.1, <b>log4j2</b> is an alias, but this may change in the future.</p> <p><b>python:logging</b></p>
<p>Python logging statement.</p><p>As of LTTng 2.15.1, <b>python</b> is an alias, but this may change in the future.</p> <h3>Event name condition</h3>
<p>See the “Event name condition” section above.</p>
<p><b>-n</b> <i>NAME</i>, <b>--name</b>=<i>NAME</i></p>
<p>Only match events of which <i>NAME</i> matches, depending on the argument of the <b>--type</b> option:</p><p><b>kernel:tracepoint</b>, <b>user:tracepoint</b></p>
<p>The full name of the LTTng tracepoint.</p>
<p><b>jul:logging</b>, <b>log4j:logging</b>, <b>log4j2:logging</b>, <b>python:logging</b></p>
<p>The Java or Python logger name.</p>
<p><b>kernel:syscall:entry</b>, <b>kernel:syscall:exit</b>, <b>kernel:syscall:entry+exit</b></p>
<p>The name of the system call, without any <b>sys_</b> prefix.</p>
<p>This option is NOT available with other instrumentation point types.</p>
<p>As of LTTng 2.15.1, not specifying this option is equivalent to specifying <b>--name</b>=<b>'*´</b> (when it applies), but this default may change in the future.</p> <p><b>-x</b> <i>XNAME</i>, <b>--exclude-name</b>=<i>XNAME</i></p>
<p>Only match events of which <i>XNAME</i> does NOT match the full name of the LTTng user space tracepoint.</p><p>Only available with the <b>--type</b>=<b>user:tracepoint</b> option.</p> <p><i>NAME</i> and <i>XNAME</i> are globbing patterns: the <b>*</b> character means “match anything”. To match a literal <b>*</b> character, use <b>\*</b>.</p> <h3>Instrumentation point log level condition</h3>
<p>See the “Instrumentation point log level condition” section above.</p>
<p><b>-l</b> <i>LOGLEVELSPEC</i>, <b>--log-level</b>=<i>LOGLEVELSPEC</i></p>
<p>Only match events of which the log level of the LTTng tracepoint or logging statement is, depending on the format of <i>LOGLEVELSPEC</i>:</p><p><i>LOGLEVEL</i><b>..</b></p>
<p>At least as severe as <i>LOGLEVEL</i>.</p>
<p><i>LOGLEVEL</i></p>
<p>Exactly <i>LOGLEVEL</i>.</p>
<p><b>..</b></p>
<p>Anything.</p>
<p>This option is NOT available with the following options:</p>

<p>•<b>--type</b>=<b>kernel:tracepoint</b></p>

<p>•<b>--type</b>=<b>kernel:syscall:entry</b></p>

<p>•<b>--type</b>=<b>kernel:syscall:exit</b></p>

<p>•<b>--type</b>=<b>kernel:syscall:entry+exit</b></p>

<p>•<b>--type</b>=<b>kernel:kprobe</b></p>

<p>•<b>--type</b>=<b>kernel:uprobe</b></p><p>As of LTTng 2.15.1, not specifying this option is equivalent to specifying <b>--log-level</b>=<b>..</b> (when it applies), but this default may change in the future.</p> <h3>Event payload and context filter condition</h3>
<p>See the “Event payload and context filter condition” section above.</p>
<p><b>-f</b> <i>EXPR</i>, <b>--filter</b>=<i>EXPR</i></p>
<p>Only match events of which <i>EXPR</i>, which can contain references to event payload and current context fields, is <i>true</i>.</p><p>This option is only available with the following options:</p>

<p>•<b>--type</b>=<b>kernel:tracepoint</b></p>

<p>•<b>--type</b>=<b>kernel:syscall:entry</b></p>

<p>•<b>--type</b>=<b>kernel:syscall:exit</b></p>

<p>•<b>--type</b>=<b>kernel:syscall:entry+exit</b></p> <h2>RESOURCES</h2>
<p>•LTTng project website &lt;https://lttng.org&gt;</p>

<p>•LTTng documentation &lt;https://lttng.org/docs&gt;</p>

<p>•LTTng bug tracker &lt;https://bugs.lttng.org&gt;</p>

<p>•Git repositories &lt;https://git.lttng.org&gt;</p>

<p>•GitHub organization &lt;https://github.com/lttng&gt;</p>

<p>•Continuous integration &lt;https://ci.lttng.org/&gt;</p>

<p>•Mailing list &lt;https://lists.lttng.org/&gt; for support and development: <b>lttng-dev@lists.lttng.org</b></p>

<p>•IRC channel &lt;irc://irc.oftc.net/lttng&gt;: <b>#lttng</b> on <b>irc.oftc.net</b></p>

<p>•Mastodon &lt;https://mastodon.social/@lttng&gt;</p> <h2>COPYRIGHT</h2>
<p>This program is part of the LTTng-tools project.</p>
<p>LTTng-tools is distributed under the GNU General Public License version 2 &lt;http://www.gnu.org/licenses/old-licenses/gpl-2.0.en.html&gt;. See the <b>LICENSE</b> &lt;https://github.com/lttng/lttng-tools/blob/master/LICENSE&gt; file for details.</p> <h2>THANKS</h2>
<p>Special thanks to Michel Dagenais and the DORSAL laboratory &lt;http://www.dorsal.polymtl.ca/&gt; at École Polytechnique de Montréal for the LTTng journey.</p>
<p>Also thanks to the Ericsson teams working on tracing which helped us greatly with detailed bug reports and unusual test cases.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1), <b><a href="/docs/linux/man/1-lttng-add-trigger/">lttng-add-trigger</a></b>(1), <b><a href="/docs/linux/man/1-lttng-list/">lttng-list</a></b>(1), <b>lttng-concepts</b>(7)</p>

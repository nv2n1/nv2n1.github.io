---
title: "lttng-enable-event(1)"
name: "lttng-enable-event"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lttng-enable-event/"
description: "lttng-enable-event – Create or enable LTTng recording event rules"
---

<p>lttng-enable-event – Create or enable LTTng recording event rules</p> <h2>SYNOPSIS</h2>
<p>Create or enable one or more recording event rules to match Linux kernel tracepoint or system call events:</p><pre><code>lttng [GENERAL OPTIONS] enable-event --kernel [--tracepoint | --syscall]
      (--all | NAME[,NAME]...) [--filter=EXPR]
      [--session=SESSION] [--channel=CHANNEL]</code></pre><p>Create or enable a recording event rule to match Linux kernel events created from a dynamic instrumentation point:</p><pre><code>lttng [GENERAL OPTIONS] enable-event --kernel
      (--probe=LOC | --function=LOC | --userspace-probe=LOC) RECORDNAME
      [--session=SESSION] [--channel=CHANNEL]</code></pre><p>Create or enable one or more recording event rules to match user space tracepoint events:</p><pre><code>lttng [GENERAL OPTIONS] enable-event --userspace [--tracepoint]
      (--all | NAME[,NAME]...) [--exclude=XNAME[,XNAME]...]
      [--loglevel=LOGLEVEL | --loglevel-only=LOGLEVEL] [--filter=EXPR]
      [--session=SESSION] [--channel=CHANNEL]</code></pre><p>Create or enable one or more recording event rules to match Java/Python logging events:</p><pre><code>lttng [GENERAL OPTIONS] enable-event (--jul | --log4j | --log4j2 |
                                      --python)
      [--tracepoint] (--all | NAME[,NAME]...)
      [--loglevel=LOGLEVEL | --loglevel-only=LOGLEVEL] [--filter=EXPR]
      [--session=SESSION] [--channel=CHANNEL]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>lttng enable-event</b> command does one of:</p>

<p>•Create one or more recording event rules.</p>

<p>•Enable one or more disabled recording event rules.</p><p>See the “Enable a disabled recording event rule” section below.</p> <p>See <b>lttng-concepts</b>(7) to learn more about instrumentation points, events, recording event rules, and event records.</p>
<p>The recording event rule(s) to create or enable belong to:</p>
<p>With the <b>--session</b>=<i>SESSION</i> option</p>
<p>The recording session named <i>SESSION</i>.</p>
<p>Without the <b>--session</b> option</p>
<p>The current recording session (see <b>lttng-concepts</b>(7) to learn more about the current recording session).</p>
<p>With the <b>--channel</b>=<i>CHANNEL</i> option</p>
<p>The channel named <i>CHANNEL</i>.</p>
<p>Without the <b>--channel</b> option</p>
<p>The channel named <b>channel0</b>.</p><p>If there’s already a channel for the selected recording session and domain which isn’t named <b>channel0</b>, the <b>enable-event</b> command fails. Otherwise, it automatically creates it.</p> <p>See the “EXAMPLES” section below for usage examples.</p>
<p>List the recording event rules of a specific recording session and/or channel with the <b>lttng-list</b>(1) and <b>lttng-status</b>(1) commands.</p>
<p>Disable an enabled recording event rule with the <b>lttng-disable-event</b>(1) command.</p> <h3>Overview of recording event rule conditions</h3>
<p>For LTTng to emit and record an event <i>E</i>, <i>E</i> must satisfy <b>all</b> the conditions of a recording event rule <i>ER</i>, that is:</p>
<p>Explicit conditions</p>
<p>You set the following conditions when you create or enable <i>ER</i> with the <b>enable-event</b> command:</p>
<p>•The instrumentation point type from which LTTng creates <i>E</i> has a specific type.</p><p>See the “Instrumentation point type condition” section below.</p> 
<p>•A pattern matches the name of <i>E</i> while another pattern doesn’t.</p><p>See the “Event name condition” section below.</p> 
<p>•The log level of the instrumentation point from which LTTng creates <i>E</i> is at least as severe as some value, or is exactly some value.</p><p>See the “Instrumentation point log level condition” section below.</p> 
<p>•The fields of the payload of <i>E</i> and the current context fields satisfy a filter expression.</p><p>See the “Event payload and context filter condition” section below.</p> <p>Implicit conditions</p> 
<p>•<i>ER</i> itself is enabled.</p><p>A recording event rule is enabled on creation.</p>
<p>Enable a disabled recording event rule with the <b>enable-event</b> command.</p> 
<p>•The channel to which <i>ER</i> is attached is enabled.</p><p>A channel is enabled on creation.</p>
<p>Enable a disabled channel with the <b>lttng-enable-channel</b>(1) command.</p> 
<p>•The recording session of <i>ER</i> is active (started).</p><p>A recording session is inactive (stopped) on creation.</p>
<p>Start an inactive recording session with the <b>lttng-start</b>(1) command.</p> 
<p>•The process for which LTTng creates <i>E</i> is allowed to record events.</p><p>All processes are allowed to record events on recording session creation.</p>
<p>Use the <b>lttng-track</b>(1) and <b>lttng-untrack</b>(1) commands to select which processes are allowed to record events based on specific process attributes.</p> <p>The dedicated command-line options of most conditions are optional: if you don’t specify the option, the associated condition is always satisfied.</p> <h3>Instrumentation point type condition</h3>
<p>An event <i>E</i> satisfies the instrumentation point type condition of a recording event rule if the instrumentation point from which LTTng creates <i>E</i> is:</p>
<p>For the Linux kernel tracing domain (<b>--kernel</b> option)</p> <p>With the <b>--tracepoint</b> option or without any other instrumentation point type option</p>
<p>An LTTng kernel tracepoint, that is, a statically defined point in the source code of the kernel image or of a kernel module with LTTng kernel tracer macros.</p><p>As of LTTng 2.15.1, this is the default instrumentation point type of the Linux kernel tracing domain, but this may change in the future.</p>
<p>List the available Linux kernel tracepoints with <b>lttng list --kernel</b>. See <b>lttng-list</b>(1) to learn more.</p> <p>With the <b>--syscall</b> option</p>
<p>The entry and exit of a Linux kernel system call.</p><p>List the available Linux kernel system call instrumentation points with <b>lttng list --kernel --syscall</b>. See <b>lttng-list</b>(1) to learn more.</p> <p>With the <b>--probe</b> option</p>
<p>A Linux kprobe, that is, a single probe dynamically placed in the compiled kernel code.</p><p>The argument of the <b>--probe</b> option is the location of the kprobe to insert, either a symbol or a memory address, while <i>RECORDNAME</i> is the name of the record of <i>E</i> (see the “Event record name” section below).</p>
<p>The payload of a Linux kprobe event is empty.</p> <p>With the <b>--userspace-probe</b> option</p>
<p>A Linux user space probe, that is, a single probe dynamically placed at the entry of a compiled user space application/library function through the kernel.</p><p>The argument of the <b>--userspace-probe</b> option is the location of the user space probe to insert, one of:</p>

<p>•A path and symbol (ELF method).</p>

<p>•A path, provider name, and probe name (SystemTap User-level Statically Defined Tracing (USDT) method; a DTrace-style marker).</p><p>As of LTTng 2.15.1, LTTng only supports USDT probes which are NOT reference-counted.</p> <p><i>RECORDNAME</i> is the name of the record of <i>E</i> (see the “Event record name” section below).</p>
<p>The payload of a Linux user space probe event is empty.</p> <p>With the <b>--function</b> option</p>
<p>A Linux kretprobe, that is, two probes dynamically placed at the entry and exit of a function in the compiled kernel code.</p><p>The argument of the <b>--function</b> option is the location of the Linux kretprobe to insert, either a symbol or a memory address, while <i>RECORDNAME</i> is the name of the record of <i>E</i> (see the “Event record name” section below).</p>
<p>The payload of a Linux kretprobe event is empty.</p> <p>For the user space tracing domain (<b>--userspace</b> option)</p> <p>With or without the <b>--tracepoint</b> option</p>
<p>An LTTng user space tracepoint, that is, a statically defined point in the source code of a C/C++ application/library with LTTng user space tracer macros.</p><p>As of LTTng 2.15.1, this is the default and sole instrumentation point type of the user space tracing domain, but this may change in the future.</p>
<p>List the available user space tracepoints with <b>lttng list --userspace</b>. See <b>lttng-list</b>(1) to learn more.</p> <p>For the <b>java.util.logging</b> (<b>--jul</b> option), Apache log4j 1.x (<b>--log4j</b> option), Apache Log4j 2 (<b>--log4j2</b> option), and Python (<b>--python</b> option) tracing domains</p> <p>With or without the <b>--tracepoint</b> option</p>
<p>A logging statement.</p><p>As of LTTng 2.15.1, this is the default and sole instrumentation point type of the <b>java.util.logging</b>, Apache log4j 1.x, Apache Log4j 2, and Python tracing domains, but this may change in the future.</p>
<p>List the available Java and Python loggers with <b>lttng list --jul</b>, <b>lttng list --log4j</b>, <b>lttng list --log4j2</b>, and <b>lttng list --python</b>. See <b>lttng-list</b>(1) to learn more.</p> <h3>Event name condition</h3>
<p>An event <i>E</i> satisfies the event name condition of a recording event rule <i>ER</i> if the two following statements are true:</p>

<p>•You specify the <b>--all</b> option or, depending on the instrumentation type condition (see the “Instrumentation point type condition” section above) of <i>ER</i>, <i>NAME</i> matches:</p><p>LTTng tracepoint</p>
<p>The full name of the tracepoint from which LTTng creates <i>E</i>.</p><p>Note that the full name of a user space tracepoint is <i>PROVIDER</i><b>:</b><i>NAME</i>, where <i>PROVIDER</i> is the tracepoint provider name and <i>NAME</i> is the tracepoint name.</p> <p>Logging statement</p>
<p>The name of the Java or Python logger from which LTTng creates <i>E</i>.</p>
<p>Linux system call</p>
<p>The name of the system call, without any <b>sys_</b> prefix, from which LTTng creates <i>E</i>.</p> 
<p>•You don’t specify the <b>--exclude</b>=<i>XNAME</i>[<b>,</b><i>XNAME</i>]... option or, depending on the instrumentation type condition of <i>ER</i>, none of the <i>XNAME</i> arguments matches the full name of the user space tracepoint from which LTTng creates <i>E</i>.</p><p>The <b>--exclude</b> option is only available with the <b>--userspace</b> option.</p> <p>This condition is only meaningful for the LTTng tracepoint, logging statement, and Linux system call instrumentation point types: it’s always satisfied for the other types.</p>
<p>In all cases, <i>NAME</i> and <i>XNAME</i> are globbing patterns: the <b>*</b> character means “match anything”. To match a literal <b>*</b> character, use <b>\*</b>. To match a literal <b>,</b> character, use <b>\,</b>.</p>
<p><b>Important</b> <br/>
</p> <p>Make sure to <b>single-quote</b> <i>NAME</i> and <i>XNAME</i> when they contain the <b>*</b> character and when you run the <b>enable-event</b> command from a shell.</p>
 <p>With the LTTng tracepoint, logging statement, and Linux system call instrumentation point types, the <b>enable-event</b> command creates or enables one independent recording event rule per <i>NAME</i> argument (non-option, comma-separated). With the <b>--all</b> option, the <b>enable-event</b> command creates or enables a single recording event rule.</p> <h3>Instrumentation point log level condition</h3>
<p>An event <i>E</i> satisfies the instrumentation point log level condition of a recording event rule if either:</p>

<p>•The <b>--loglevel</b> and <b>--loglevel-only</b> options are missing.</p>

<p>•The log level of the LTTng user space tracepoint or logging statement which creates <i>E</i> is:</p><p>With the <b>--loglevel</b>=<i>LOGLEVEL</i> option</p>
<p>At least as severe as <i>LOGLEVEL</i>.</p>
<p>With the <b>--loglevel-only</b>=<i>LOGLEVEL</i> option</p>
<p>Exactly <i>LOGLEVEL</i>.</p> <p>This condition is only meaningful for the LTTng user space tracepoint and logging statement instrumentation point types: it’s always satisfied for other types.</p>
<p>The available values of <i>LOGLEVEL</i> are, depending on the tracing domain, from the most to the least severe:</p>
<p>User space (<b>--userspace</b> option)</p> 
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

<p>•<b>DEBUG</b> (14)</p> <p><b>java.util.logging</b> (<b>--jul</b> option)</p> 
<p>•<b>OFF</b> (<b>INT32_MAX</b>)</p>

<p>•<b>SEVERE</b> (1000)</p>

<p>•<b>WARNING</b> (900)</p>

<p>•<b>INFO</b> (800)</p>

<p>•<b>CONFIG</b> (700)</p>

<p>•<b>FINE</b> (500)</p>

<p>•<b>FINER</b> (400)</p>

<p>•<b>FINEST</b> (300)</p>

<p>•<b>ALL</b> (<b>INT32_MIN</b>)</p> <p>Apache log4j 1.x (<b>--log4j</b> option)</p> 
<p>•<b>OFF</b> (<b>INT32_MAX</b>)</p>

<p>•<b>FATAL</b> (50000)</p>

<p>•<b>ERROR</b> (40000)</p>

<p>•<b>WARN</b> (30000)</p>

<p>•<b>INFO</b> (20000)</p>

<p>•<b>DEBUG</b> (10000)</p>

<p>•<b>TRACE</b> (5000)</p>

<p>•<b>ALL</b> (<b>INT32_MIN</b>)</p> <p>Apache Log4j 2 (<b>--log4j2</b> option)</p> 
<p>•<b>OFF</b> (<b>0</b>)</p>

<p>•<b>FATAL</b> (100)</p>

<p>•<b>ERROR</b> (200)</p>

<p>•<b>WARN</b> (300)</p>

<p>•<b>INFO</b> (400)</p>

<p>•<b>DEBUG</b> (500)</p>

<p>•<b>TRACE</b> (600)</p>

<p>•<b>ALL</b> (<b>INT32_MAX</b>)</p> <p>Python (<b>--python</b> option)</p> 
<p>•<b>CRITICAL</b> (50)</p>

<p>•<b>ERROR</b> (40)</p>

<p>•<b>WARNING</b> (30)</p>

<p>•<b>INFO</b> (20)</p>

<p>•<b>DEBUG</b> (10)</p>

<p>•<b>NOTSET</b> (0)</p> <h3>Event payload and context filter condition</h3>
<p>An event <i>E</i> satisfies the event payload and context filter condition of a recording event rule if the <b>--filter</b>=<i>EXPR</i> option is missing or if <i>EXPR</i> is <i>true</i>.</p>
<p>This condition is only meaningful for the LTTng tracepoint and Linux system call instrumentation point types: it’s always satisfied for other types.</p>
<p><i>EXPR</i> can contain references to the payload fields of <i>E</i> and to the current context fields.</p>
<p><b>Important</b> <br/>
</p> <p>Make sure to <b>single-quote</b> <i>EXPR</i> when you run the <b>enable-event</b> command from a shell, as filter expressions typically include characters having a special meaning for most shells.</p>
 <p>The expected syntax of <i>EXPR</i> is similar to the syntax of a C language conditional expression (an expression which an <b>if</b> statement can evaluate), but there are a few differences:</p>

<p>•A <i>NAME</i> expression identifies an event payload field named <i>NAME</i> (a C identifier).</p><p>Use the C language dot and square bracket notations to access nested structure and array/sequence fields. You can only use a constant, positive integer number within square brackets. If the index is out of bounds, <i>EXPR</i> is <i>false</i>.</p>
<p>The value of an enumeration field is an integer.</p>
<p>When a field expression doesn’t exist, <i>EXPR</i> is <i>false</i>.</p>
<p>Examples: <b>my_field</b>, <b>target_cpu</b>, <b>seq[7]</b>, <b>msg.user[1].data[2][17]</b>.</p> 
<p>•A <b>$ctx.</b><i>TYPE</i> expression identifies the statically-known context field having the type <i>TYPE</i> (a C identifier).</p><p>List the available statically-known context field names with the <b>lttng-add-context</b>(1) command. As of LTTng 2.15.1, context field names starting with <b>perf:</b> aren’t supported.</p>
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
(int64_t) ((uint64_t) lhs | (uint64_t) rhs)</pre> <p>If the right-hand side of a bitwise shift operator (<b>&lt;&lt;</b> and <b>&gt;&gt;</b>) is not in the [0, 63] range, then <i>EXPR</i> is <i>false</i>.</p> <p><b>Note</b> <br/>
</p> <p>Use the <b>lttng-track</b>(1) and <b>lttng-untrack</b>(1) commands to allow or disallow processes to record LTTng events based on their attributes instead of using equivalent statically-known context fields in <i>EXPR</i> like <b>$ctx.pid</b>.</p>
<p>The former method is much more efficient.</p>
 <p><i>EXPR</i> examples:</p>
 <pre>msg_id == 23 &amp;&amp; size &gt;= 2048</pre>  <pre>$ctx.procname == &quot;lttng*&quot; &amp;&amp; (!flag || poel &lt; 34)</pre>  <pre>$app.my_provider:my_context == 17.34e9 || some_enum &gt;= 14</pre>  <pre>$ctx.cpu_id == 2 &amp;&amp; filename != &quot;*.log&quot;</pre>  <pre>eax_reg &amp; 0xff7 == 0x240 &amp;&amp; x[4] &gt;&gt; 12 &lt;= 0x1234</pre> <h3>Event record name</h3>
<p>When LTTng records an event <i>E</i>, the resulting event record has a name which depends on the instrumentation point type condition (see the “Instrumentation point type condition” section above) of the recording event rule which matched <i>E</i>:</p>
<p>LTTng tracepoint (<b>--kernel</b>/<b>--userspace</b> and <b>--tracepoint</b> options)</p>
<p>Full name of the tracepoint from which LTTng creates <i>E</i>.</p><p>Note that the full name of a user space tracepoint is <i>PROVIDER</i><b>:</b><i>NAME</i>, where <i>PROVIDER</i> is the tracepoint provider name and <i>NAME</i> is the tracepoint name.</p> <p><b>java.util.logging</b> logging statement (<b>--jul</b> and <b>--tracepoint</b> options)</p>
<p><b>lttng_jul:event</b></p><p>Such an event record has a string field <b>logger_name</b> which contains the name of the <b>java.util.logging</b> logger from which LTTng creates <i>E</i>.</p> <p>Apache log4j 1.x logging statement (<b>--log4j</b> and <b>--tracepoint</b> options)</p>
<p><b>lttng_log4j:event</b></p><p>Such an event record has a string field <b>logger_name</b> which contains the name of the Apache log4j 1.x logger from which LTTng creates <i>E</i>.</p> <p>Apache Log4j 2 logging statement (<b>--log4j2</b> and <b>--tracepoint</b> options)</p>
<p><b>lttng_log4j2:event</b></p><p>Such an event record has a string field <b>logger_name</b> which contains the name of the Apache Log4j 2 logger from which LTTng creates <i>E</i>.</p> <p>Python logging statement (<b>--python</b> and <b>--tracepoint</b> options)</p>
<p><b>lttng_python:event</b></p><p>Such an event record has a string field <b>logger_name</b> which contains the name of the Python logger from which LTTng creates <i>E</i>.</p> <p>Linux system call (<b>--kernel</b> and <b>--syscall</b> options)</p> <p>Entry</p>
<p><b>syscall_entry_</b><i>NAME</i>, where <i>NAME</i> is the name of the system call from which LTTng creates <i>E</i>, without any <b>sys_</b> prefix.</p>
<p>Exit</p>
<p><b>syscall_exit_</b><i>NAME</i>, where <i>NAME</i> is the name of the system call from which LTTng creates <i>E</i>, without any <b>sys_</b> prefix.</p> <p>Linux kprobe (<b>--kernel</b> and <b>--probe</b> options), Linux user space probe (<b>--kernel</b> and <b>--userspace-probe</b> options)</p>
<p><i>RECORDNAME</i> (first non-option argument).</p>
<p>Linux kretprobe (<b>--kernel</b> and <b>--function</b> options)</p> <p>Entry</p>
<p><i>RECORDNAME</i><b>_entry</b></p>
<p>Exit</p>
<p><i>RECORDNAME</i><b>_exit</b></p> <h3>Enable a disabled recording event rule</h3>
<p>The <b>enable-event</b> command can enable a disabled recording event rule, as listed in the output of the <b>lttng-list</b>(1) command.</p>
<p>You may enable a disabled recording event rule regardless of the activity (started or stopped) of its recording session (see <b>lttng-start</b>(1) and <b>lttng-stop</b>(1)).</p>
<p>To enable a disabled recording event rule, run the <b>enable-event</b> command with the exact same options and arguments that you used to create it. In particular, with the <b>--filter</b>=<i>EXPR</i> option, <i>EXPR</i> must be the exact same string as the one you used on creation.</p> <h2>OPTIONS</h2>
<p>See <b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1) for <i>GENERAL OPTIONS</i>.</p> <h3>Tracing domain</h3>
<p>One of:</p>
<p><b>-j</b>, <b>--jul</b></p>
<p>Create or enable recording event rules in the <b>java.util.logging</b> (JUL) tracing domain.</p>
<p><b>-k</b>, <b>--kernel</b></p>
<p>Create or enable recording event rules in the Linux kernel tracing domain.</p>
<p><b>-l</b>, <b>--log4j</b></p>
<p>Create or enable recording event rules in the Apache log4j 1.x tracing domain.</p>
<p><b>--log4j2</b></p>
<p>Create or enable recording event rules in the Apache Log4j 2 tracing domain.</p>
<p><b>-p</b>, <b>--python</b></p>
<p>Create or enable recording event rules in the Python tracing domain.</p>
<p><b>-u</b>, <b>--userspace</b></p>
<p>Create or enable recording event rules in the user space tracing domain.</p> <h3>Recording target</h3>
<p><b>-c</b> <i>CHANNEL</i>, <b>--channel</b>=<i>CHANNEL</i></p>
<p>Create or enable recording event rules attached to the channel named <i>CHANNEL</i> instead of <b>channel0</b>.</p>
<p><b>-s</b> <i>SESSION</i>, <b>--session</b>=<i>SESSION</i></p>
<p>Create or enable recording event rules in the recording session named <i>SESSION</i> instead of the current recording session.</p> <h3>Instrumentation point type condition</h3>
<p>See the “Instrumentation point type condition” section above.</p>
<p>At most one of:</p>
<p><b>--function</b>=<i>LOC</i></p>
<p>Only match Linux kretprobe events.</p><p>Only available with the <b>--kernel</b> option.</p>
<p><i>LOC</i> is one of:</p>

<p>•A function address (<b>0x</b> hexadecimal prefix supported).</p>

<p>•A function symbol name.</p>

<p>•A function symbol name and an offset (<i>SYMBOL</i><b>+</b><i>OFFSET</i> format).</p>
<p>You must specify the event record name with <i>RECORDNAME</i>. See the “Event record name” section above to learn more.</p> <p><b>--probe</b>=<i>LOC</i></p>
<p>Only match Linux kprobe events.</p><p>Only available with the <b>--kernel</b> option.</p>
<p><i>LOC</i> is one of:</p>

<p>•An address (<b>0x</b> hexadecimal prefix supported).</p>

<p>•A symbol name.</p>

<p>•A symbol name and an offset (<i>SYMBOL</i><b>+</b><i>OFFSET</i> format).</p>
<p>You must specify the event record name with <i>RECORDNAME</i>. See the “Event record name” section above to learn more.</p> <p><b>--userspace-probe</b>=<i>LOC</i></p>
<p>Only match Linux user space probe events.</p><p>Only available with the <b>--kernel</b> option.</p>
<p><i>LOC</i> is one of:</p>
<p>[<b>elf:</b>]<i>PATH</i><b>:</b><i>SYMBOL</i></p>
<p>Probe an available symbol within a user space application or library.</p><p><i>PATH</i></p>
<p>Application or library path.</p><p>One of:</p>

<p>•An absolute path.</p>

<p>•A relative path.</p>

<p>•The name of an application as found in the directories listed in the <b>PATH</b> environment variable.</p> <p><i>SYMBOL</i></p>
<p>Symbol name of the function of which to instrument the entry.</p><p><i>SYMBOL</i> can be any defined code symbol in the output of the <b><a href="/docs/linux/man/1-nm/">nm</a></b>(1) command, including with its <b>--dynamic</b> option, which lists dynamic symbols.</p> <p>As of LTTng 2.15.1, not specifying <b>elf:</b> is equivalent to specifying it, but this default may change in the future.</p>
<p>Examples:</p>

<p>•<b>--userspace-probe=/usr/lib/libc.so.6:malloc</b></p>

<p>•<b>--userspace-probe=./myapp:createUser</b></p>

<p>•<b>--userspace-probe=elf:httpd:ap_run_open_htaccess</b></p> <p><b>sdt:</b><i>PATH</i><b>:</b><i>PROVIDER</i><b>:</b><i>NAME</i></p>
<p>Use a SystemTap User-level Statically Defined Tracing (USDT) probe within a user space application or library.</p><p><i>PATH</i></p>
<p>Application or library path.</p><p>This can be:</p>

<p>•An absolute path.</p>

<p>•A relative path.</p>

<p>•The name of an application as found in the directories listed in the <b>PATH</b> environment variable.</p> <p><i>PROVIDER</i>, <i>NAME</i></p>
<p>USDT provider and probe names.</p><p>For example, with the following USDT probe:</p>
 <pre>DTRACE_PROBE2(&quot;server&quot;, &quot;accept_request&quot;,
              request_id, ip_addr);</pre> <p>The provider/probe name pair is <b>server:accept_request</b>.</p> <p>Example: <b>--userspace-probe=sdt:./build/server:server:accept_request</b></p> <p>You must specify the event record name with <i>RECORDNAME</i>. See the “Event record name” section above to learn more.</p> <p><b>--syscall</b></p>
<p>Only match Linux system call events.</p><p>Only available with the <b>--kernel</b> option.</p> <p><b>--tracepoint</b></p>
<p>Only match:</p><p>With the <b>--kernel</b> or <b>--userspace</b> option</p>
<p>LTTng tracepoint events.</p>
<p>With the <b>--jul</b>, <b>--log4j</b>, <b>--log4j2</b>, or <b>--python</b> option</p>
<p>Logging events.</p> <p>With the <b>--kernel</b>, not specifying any of the instrumentation point type options is equivalent to specifying the <b>--tracepoint</b> option, but this default may change in the future.</p>
<p>With the <b>--userspace</b>, <b>--jul</b>, <b>--log4j</b>, <b>--log4j2</b>, and <b>--python</b> options, not specifying the <b>--tracepoint</b> option is equivalent to specifying it, but this default may change in the future.</p> <h3>Event name condition</h3>
<p>See the “Event name condition” section above.</p>
<p><b>-a</b>, <b>--all</b></p>
<p>Equivalent to a single <i>NAME</i> argument (LTTng tracepoint or logger name) set to <b>*</b> (match anything).</p><p>You may NOT use this option with a <i>NAME</i> argument.</p> <p><b>-x</b> <i>XNAME</i>[,<i>XNAME</i>]..., <b>--exclude</b>=<i>XNAME</i>[,<i>XNAME</i>]...</p>
<p>Only match events of which none of the <i>XNAME</i> arguments matches the full name of the LTTng user space tracepoint.</p><p>Only available with the <b>--userspace</b> option.</p>
<p><i>XNAME</i> is a globbing pattern: the <b>*</b> character means “match anything”. To match a literal <b>*</b> character, use <b>\*</b>. To match a literal <b>,</b> character, use <b>\,</b>.</p> <h3>Instrumentation point log level condition</h3>
<p>See the “Instrumentation point log level condition” section above.</p>
<p>At most one of:</p>
<p><b>--loglevel</b>=<i>LOGLEVEL</i></p>
<p>Only match events of which the log level of the LTTng tracepoint or logging statement is at least as severe as <i>LOGLEVEL</i>.</p>
<p><b>--loglevel-only</b>=<i>LOGLEVEL</i></p>
<p>Only match events of which the log level of the LTTng tracepoint or logging statement is exactly <i>LOGLEVEL</i>.</p>
<p>The instrumentation point log level options above are NOT available with the <b>--kernel</b> option.</p> <h3>Event payload and context filter condition</h3>
<p>See the “Event payload and context filter condition” section above.</p>
<p><b>-f</b> <i>EXPR</i>, <b>--filter</b>=<i>EXPR</i></p>
<p>Only match events of which <i>EXPR</i>, which can contain references to event payload and current context fields, is <i>true</i>.</p><p>This option is only available with the <b>--tracepoint</b> or <b>--syscall</b> option.</p> <h3>Program information</h3>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help.</p><p>This option attempts to launch <b>/usr/bin/man</b> to view this manual page. Override the manual pager path with the <b>LTTNG_MAN_BIN_PATH</b> environment variable.</p> <p><b>--list-options</b></p>
<p>List available command options and quit.</p> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>Success</p>
<p><b>1</b></p>
<p>Command error</p>
<p><b>2</b></p>
<p>Undefined command</p>
<p><b>3</b></p>
<p>Fatal error</p>
<p><b>4</b></p>
<p>Command warning (something went wrong during the command)</p> <h2>ENVIRONMENT</h2>
<p><b>LTTNG_ABORT_ON_ERROR</b></p>
<p>Set to <b>1</b> to abort the process after the first error is encountered.</p>
<p><b>LTTNG_HOME</b></p>
<p>Path to the LTTng home directory.</p><p>Defaults to <b>$HOME</b>.</p>
<p>Useful when the Unix user running the commands has a non-writable home directory.</p> <p><b>LTTNG_LIST_LEGACY</b></p>
<p>Set to <b>1</b> to use the legacy output format (LTTng 2.14 and earlier) for the <b>lttng-list</b>(1) command instead of the modern output format.</p><p>Note that the legacy output doesn’t show anything related to features introduced after LTTng 2.14.</p> <p><b>LTTNG_MAN_BIN_PATH</b></p>
<p>Absolute path to the manual pager to use to read the LTTng command-line help (with <b>lttng-help</b>(1) or with the <b>--help</b> option) instead of <b>/usr/bin/man</b>.</p>
<p><b>LTTNG_NO_UTF_8</b></p>
<p>Set to <b>1</b> to NOT emit multi-byte UTF-8 sequences, even if the locale claims to support it.</p>
<p><b>LTTNG_SESSION_CONFIG_XSD_PATH</b></p>
<p>Path to the directory containing the <b>session.xsd</b> recording session configuration XML schema.</p>
<p><b>LTTNG_SESSIOND_PATH</b></p>
<p>Absolute path to the LTTng session daemon binary (see <b><a href="/docs/linux/man/8-lttng-sessiond/">lttng-sessiond</a></b>(8)) to spawn from the <b>lttng-create</b>(1) command.</p><p>The <b>--sessiond-path</b> general option overrides this environment variable.</p> <p><b>LTTNG_TERM_COLOR</b></p>
<p>Controls when to emit terminal SGR codes in the output.</p><p>The <b>NO_COLOR</b> environment variable overrides this.</p>
<p>One of:</p>
<p><b>auto</b> (default)</p>
<p>Only emit SGR codes when the standard output is connected to a color-capable terminal.</p>
<p><b>always</b></p>
<p>Always emit SGR codes.</p>
<p><b>never</b></p>
<p>Never emit SGR codes.</p> <p><b>NO_COLOR</b></p>
<p>If set and not empty, then it’s equivalent to setting <b>LTTNG_TERM_COLOR</b> to <b>never</b>.</p><p>See NO_COLOR &lt;https://no-color.org/&gt; to learn more.</p> <h2>FILES</h2>
<p><b>$LTTNG_HOME/.lttngrc</b></p>
<p>Unix user’s LTTng runtime configuration.</p><p>This is where LTTng stores the name of the Unix user’s current recording session between executions of <b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1). <b>lttng-create</b>(1) and <b>lttng-set-session</b>(1) set the current recording session.</p> <p><b>$LTTNG_HOME/lttng-traces</b></p>
<p>Default output directory of LTTng traces in local and snapshot modes.</p><p>Override this path with the <b>--output</b> option of the <b>lttng-create</b>(1) command.</p> <p><b>$LTTNG_HOME/.lttng</b></p>
<p>Unix user’s LTTng runtime and configuration directory.</p>
<p><b>$LTTNG_HOME/.lttng/sessions</b></p>
<p>Default directory containing the Unix user’s saved recording session configurations (see <b>lttng-save</b>(1) and <b>lttng-load</b>(1)).</p>
<p><b>/etc/lttng/sessions</b></p>
<p>Directory containing the system-wide saved recording session configurations (see <b>lttng-save</b>(1) and <b>lttng-load</b>(1)).</p>
<p><b>Note</b> <br/>
</p> <p><b>$LTTNG_HOME</b> defaults to the value of the <b>HOME</b> environment variable.</p>
 <h2>EXAMPLES</h2>
<p><b>Example 1. Create a recording event rule which matches all Linux system call events (current recording session, default channel).</b></p> <p>See the <b>--all</b> and <b>--syscall</b> options.</p>
 <pre>$ lttng enable-event --kernel --all --syscall</pre> <p><b>Example 2. Create a recording event rule which matches user space tracepoint events named specifically (current recording session, default channel).</b></p> <p>The recording event rule below matches all user space tracepoint events of which the name starts with <b>my_provider:msg</b>.</p>
 <pre>$ lttng enable-event --userspace 'my_provider:msg*'</pre> <p><b>Example 3. Create three recording event rules which match Python logging events named specifically (current recording session, default channel).</b></p>  <pre>$ lttng enable-event --python server3,ui.window,user-mgmt</pre> <p><b>Example 4. Create a recording event rule which matches Apache log4j 1.x logging events with a specific log level range (current recording session, specific channel).</b></p> <p>See the <b>--channel</b>, <b>--all</b>, and <b>--loglevel</b> options.</p>
 <pre>$ lttng enable-event --log4j --channel=my-loggers \
                     --all --loglevel=INFO</pre> <p><b>Example 5. Create a recording event rule which matches Apache Log4j 2 logging events with the specific </b><b>WARN</b> log level (current recording session, specific channel).</p> <p>See the <b>--channel</b>, <b>--all</b>, and <b>--loglevel</b> options.</p>
 <pre>$ lttng enable-event --log4j2 --channel=my-loggers \
                     --all --loglevel-only=WARN</pre> <p><b>Example 6. Create a recording event rule which matches specific Linux kprobe events (current recording session, default channel).</b></p> <p>The recording event rule below matches the entry of <b>usb_disconnect()</b> Linux kernel function calls. The records of such events are named <b>usbd</b> (see the “Event record name” section above).</p>
<p>See the <b>--probe</b> option.</p>
 <pre>$ lttng enable-event --kernel --probe=usb_disconnect usbd</pre> <p><b>Example 7. Create a recording event rule which matches Linux kernel tracepoint events which satisfy an event payload and context filter (specific recording session, default channel).</b></p> <p>See the <b>--session</b> and <b>--filter</b> options.</p>
 <pre>$ lttng enable-event --kernel --session=my-session 'sched_*' \
        --filter='$ctx.preemptible &amp;&amp; comm != &quot;systemd*&quot;'</pre> <p><b>Example 8. Enable two Linux kernel tracepoint recording event rules (current recording session, specific channel).</b></p> <p>See the <b>--channel</b> option.</p>
 <pre>$ lttng enable-event --kernel --channel=tva ja,wendy</pre> <h2>RESOURCES</h2>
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
<p><b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1), <b>lttng-disable-event</b>(1), <b>lttng-enable-channel</b>(1), <b>lttng-list</b>(1), <b>lttng-start</b>(1), <b>lttng-track</b>(1), <b>lttng-concepts</b>(7)</p>

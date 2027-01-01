---
title: "lttng-add-trigger(1)"
name: "lttng-add-trigger"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lttng-add-trigger/"
description: "lttng-add-trigger – Add an LTTng trigger"
---

<p>lttng-add-trigger – Add an LTTng trigger</p> <h2>SYNOPSIS</h2>
<pre><code>lttng [GENERAL OPTIONS] add-trigger [--name=NAME] [--owner-uid=UID]
      --condition=CONDTYPE [CONDARGS]
      --action=ACTTYPE [ACTARGS] [--action=ACTTYPE [ACTARGS]]...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>lttng add-trigger</b> command creates and adds an LTTng <i>trigger</i> to the connected session daemon (see <b><a href="/docs/linux/man/8-lttng-sessiond/">lttng-sessiond</a></b>(8)).</p>
<p>See <b>lttng-concepts</b>(7) to learn more about LTTng triggers.</p>
<p>By default, the <b>add-trigger</b> command automatically assigns a name, unique for a given session daemon and Unix user, to the added trigger. Assign a custom name with the <b>--name</b>.</p>
<p>The <b>add-trigger</b> command adds a trigger for your Unix user. If your Unix user is <b>root</b>, you may add the trigger as another user with the <b>--owner-uid</b> option.</p>
<p>Specify the condition of the trigger to add with a condition specifier and its actions with one or more action specifiers. The order of the action specifiers is significant: LTTng attempts to execute the actions of a firing trigger in this order.</p>
<p>See the “EXAMPLES” section below for usage examples.</p>
<p>List the triggers of your Unix user, or of all users if your Unix user is <b>root</b>, with the <b>lttng-list-triggers</b>(1) command.</p>
<p>Remove a trigger with the <b>lttng-remove-trigger</b>(1) command.</p> <h3>Condition specifier</h3>
<p>Synopsis:</p>
 <pre><b>--condition</b>=<i>CONDTYPE</i> [<i>CONDARGS</i>]</pre> <p>A condition specifier is the <b>--condition</b> option, which specifies the type of condition <i>CONDTYPE</i>, followed, depending on <i>CONDTYPE</i>, with zero or more arguments <i>CONDARGS</i>.</p>
<p>The available condition types are:</p>
<p><b>channel-buffer-usage-ge</b>, <b>channel-buffer-usage-le</b></p>
<p>Synopses:</p> <pre><b>--condition</b>=<b>channel-buffer-usage-ge</b> <b>--session</b>=<i>SESSION</i>
<b>--channel</b>=<i>CHANNEL</i>
<b>--domain</b>=(<b>kernel</b> | <b>user</b> | <b>jul</b> | <b>log4j</b> | <b>log4j2</b> | <b>python</b>)
(<b>--threshold-ratio</b>=<i>RATIO</i> | <b>--threshold-size</b>=<i>SIZE</i>)
 
<b>--condition</b>=<b>channel-buffer-usage-le</b> <b>--session</b>=<i>SESSION</i>
<b>--channel</b>=<i>CHANNEL</i>
<b>--domain</b>=(<b>kernel</b> | <b>user</b> | <b>jul</b> | <b>log4j</b> | <b>log4j2</b> | <b>python</b>)
(<b>--threshold-ratio</b>=<i>RATIO</i> | <b>--threshold-size</b>=<i>SIZE</i>)
 </pre>
<p>A <b>channel-buffer-usage-ge</b> or <b>channel-buffer-usage-le</b> condition is considered satisfied when the ring buffer usage of the channel <i>CHANNEL</i> (within the recording session <i>SESSION</i> and the tracing domain specified by <b>--domain</b>) becomes greater/less than or equal to either:</p><p>With the <b>--threshold-size</b>=<i>SIZE</i> option</p>
<p><i>SIZE</i> bytes.</p><p><i>SIZE</i> supports the <b>k</b> (KiB), <b>M</b> (MiB), and <b>G</b> (GiB) suffixes.</p> <p>With the <b>--threshold-ratio</b>=<i>RATIO</i> option</p>
<p><i>RATIO</i> times the total size of the ring buffer of the targeted channel.</p><p><i>RATIO</i> is a floating point number from 0 to 1.</p> <p>Every time the monitor timer (see the <b>--monitor-timer</b> option of <b>lttng-enable-channel</b>(1)) of a channel expires, LTTng updates its statistics, including its buffer usage. This is when LTTng tries to evaluate <b>channel-buffer-usage-ge</b> and <b>channel-buffer-usage-le</b> conditions.</p>
<p>The short options <b>-c</b>, <b>-d</b>, <b>-s</b>, and <b>-t</b> are aliases of <b>--channel</b>, <b>--domain</b>, <b>--session</b>, and <b>--threshold-size</b>.</p> <p><b>event-rule-matches</b></p>
<p>Synopsis:</p> <pre><b>--condition</b>=<b>event-rule-matches</b> [<b>--capture</b>=<i>CDESCR</i>]... <i>ERSPEC</i>
 </pre>
<p>An <b>event-rule-matches</b> condition is considered satisfied when the event rule specified with <i>ERSPEC</i> matches an event.</p><p>See <b>lttng-event-rule</b>(7) to learn how to specify an event rule (<i>ERSPEC</i> part).</p>
<p>Capture event record and context fields with one or more <b>--capture</b> options (see the “Capture descriptor” section below to learn more). When an <b>event-rule-matches</b> condition with capture descriptors is satisfied, the captured field values are available in the evaluation object of the condition using the liblttng-ctl C API.</p>
<p><b>Important</b> <br/>
</p>
<p>Make sure to <b>single-quote</b> <i>CDESCR</i> when you run the <b>add-trigger</b> command from a shell, as capture descriptors can include characters having a special meaning for most shells.</p> <p><b>session-consumed-size-ge</b></p>
<p>Synopsis:</p> <pre><b>--condition</b>=<b>session-consumed-size-ge</b> <b>--session</b>=<i>SESSION</i>
<b>--threshold-size</b>=<i>THRESHOLD</i>
 </pre>
<p>A <b>session-consumed-size-ge</b> condition is considered satisfied when the total consumed size of the tracing data of all the channels of the recording session <i>SESSION</i> becomes greater than or equal to <i>THRESHOLD</i> bytes.</p><p>Every time the monitor timer (see the <b>--monitor-timer</b> option of <b>lttng-enable-channel</b>(1)) of a channel expires, LTTng updates the statistics, like the total consumed tracing data size, of its owning recording session. This is when LTTng tries to evaluate <b>session-consumed-size-ge</b> conditions.</p>
<p><i>THRESHOLD</i> supports the <b>k</b> (KiB), <b>M</b> (MiB), and <b>G</b> (GiB) suffixes.</p>
<p>The short options <b>-s</b> and <b>-t</b> are aliases of <b>--session</b> and <b>--threshold-size</b>.</p> <p><b>session-rotation-starts</b>, <b>session-rotation-finishes</b></p>
<p>Synopses:</p> <pre><b>--condition</b>=<b>session-rotation-starts</b> <b>--session</b>=<i>SESSION</i>
 
<b>--condition</b>=<b>session-rotation-finishes</b> <b>--session</b>=<i>SESSION</i>
 </pre>
<p>A <b>session-rotation-starts</b> or <b>session-rotation-finishes</b> condition is considered satisfied when the rotation operation (see <b>lttng-rotate</b>(1)) of the recording session <i>SESSION</i> starts or finishes.</p><p>The short option <b>-s</b> is an alias of <b>--session</b>.</p> <h3>Capture descriptor</h3>
<p>A capture descriptor is a textual expression which describes how to read an event record or context field.</p>
<p>The argument of a <b>--capture</b> option, when using an “event rule matches” condition specifier (<b>event-rule-matches</b>), is a capture descriptor.</p>
<p>A capture descriptor expression is one of:</p>
<p><i>NAME</i></p>
<p>An event record field named <i>NAME</i>.</p><p>The supported event record field types are:</p>

<p>•Integer</p>

<p>•Enumeration (integral value)</p>

<p>•Floating point number</p>

<p>•Static array of integers</p>

<p>•Dynamic array (“sequence”) of integers</p>

<p>•Text string</p>
<p>Examples: <b>my_field</b>, <b>target_cpu</b>, <b>ip</b>.</p> <p><b>$ctx.</b><i>NAME</i></p>
<p>A statically-known context field named <i>NAME</i>.</p><p>List the available statically-known context field names with <b>lttng-add-context</b>(1). As of LTTng 2.15.1, context field names starting with <b>perf:</b> aren’t supported.</p>
<p>Examples: <b>$ctx.prio</b>, <b>$ctx.gid</b>, <b>$ctx.preemptible</b>.</p> <p><b>$app.</b><i>PROVIDER</i><b>.</b><i>NAME</i></p>
<p>An application-specific context field named <i>NAME</i> from the provider <i>PROVIDER</i>.</p><p>See <b>lttng-add-context</b>(1) to learn more about application-specific context fields.</p>
<p>Example: <b>$app.server:cur_user</b>.</p> <p><i>EXPR</i><b>[</b><i>INDEX</i><b>]</b></p>
<p>The element at index <i>INDEX</i> of the array field (static or dynamic) identified by the expression <i>EXPR</i>.</p><p><i>INDEX</i> must be a constant, positive integral value.</p>
<p>Examples: <b>ip[3]</b>, <b>user_ids[15]</b>.</p> <p>If, when an event rule matches, a given capture descriptor doesn’t identify an existing event or context field, then the captured value is reported as being unavailable. This applies to:</p>

<p>•A nonexistent event record field name.</p>

<p>•A nonexistent statically-known context field name.</p>

<p>•A nonexistent application-specific context field name.</p>

<p>•An out-of-bounds array field index.</p> <h3>Action specifier</h3>
<p>Synopsis:</p>
 <pre><b>--action</b>=<i>ACTTYPE</i> [<i>ACTARGS</i>]</pre> <p>An action specifier is the <b>--action</b> option, which specifies the type of action <i>ACTTYPE</i>, followed, depending on <i>ACTTYPE</i>, with zero or more arguments <i>ACTARGS</i>.</p>
<p>The available action types are:</p>
<p>Notify</p>
<p>Synopsis:</p> <pre><b>--action</b>=<b>notify</b> [<b>--rate-policy</b>=<i>POLICY</i>]
 </pre>
<p>Sends a notification through the notification mechanism of the session daemon (see <b><a href="/docs/linux/man/8-lttng-sessiond/">lttng-sessiond</a></b>(8)).</p><p>The session daemon sends details about the condition evaluation along with the notification.</p>
<p>As of LTTng 2.15.1, you can write a C/C++ program to receive LTTng notifications (see the liblttng-ctl C headers).</p>
<p>See below for the <b>--rate-policy</b> option.</p> <p>Start a recording session</p>
<p>Synopsis:</p> <pre><b>--action</b>=<b>start-session</b> <i>SESSION</i> [<b>--rate-policy</b>=<i>POLICY</i>]
 </pre>
<p>Starts the recording session named <i>SESSION</i> like <b>lttng-start</b>(1) would.</p><p>If no recording session has the name <i>SESSION</i> when LTTng is ready to execute the action, LTTng does nothing.</p>
<p>See below for the <b>--rate-policy</b> option.</p> <p>Stop a recording session</p>
<p>Synopsis:</p> <pre><b>--action</b>=<b>stop-session</b> <i>SESSION</i> [<b>--rate-policy</b>=<i>POLICY</i>]
 </pre>
<p>Stops the recording session named <i>SESSION</i> like <b>lttng-stop</b>(1) would.</p><p>If no recording session has the name <i>SESSION</i> when LTTng is ready to execute the action, LTTng does nothing.</p>
<p>See below for the <b>--rate-policy</b> option.</p> <p>Rotate a recording session</p>
<p>Synopsis:</p> <pre><b>--action</b>=<b>rotate-session</b> <i>SESSION</i> [<b>--rate-policy</b>=<i>POLICY</i>]
 </pre>
<p>Archives the current trace chunk of the recording session named <i>SESSION</i> like <b>lttng-rotate</b>(1) would.</p><p>If no recording session has the name <i>SESSION</i> when LTTng is ready to execute the action, LTTng does nothing.</p>
<p>See below for the <b>--rate-policy</b> option.</p> <p>Take a recording session snapshot</p>
<p>Synopsis:</p> <pre><b>--action</b>=<b>snapshot-session</b> <i>SESSION</i> [<b>--name</b>=<i>NAME</i>]
                          [<b>--max-size</b>=<i>SIZE</i>]
                          [<b>--path</b>=<i>PATH</i> | <b>--url</b>=<i>URL</i> |
                           (<b>--ctrl-url</b>=<i>URL</i> <b>--data-url</b>=<i>URL</i>)]
                          [<b>--rate-policy</b>=<i>POLICY</i>]
 </pre>
<p>Takes a snapshot of the recording session named <i>SESSION</i> like <b>lttng-snapshot</b>(1) would.</p><p>When the condition of the trigger is satisfied, the recording session named <i>SESSION</i>, if any, must be a snapshot-mode recording session (see <b>lttng-create</b>(1)).</p>
<p>If no recording session has the name <i>SESSION</i> when LTTng is ready to execute the action, LTTng does nothing.</p>
<p>See the <b>add-output</b> action of the <b>lttng-snapshot</b>(1) command to learn about the snapshot output options: <b>--name</b>/<b>-n</b>, <b>--max-size</b>/<b>-m</b>, <b>--url</b>, <b>--ctrl-url</b>/<b>-C</b>, and <b>--data-url</b>/<b>-D</b>. The <b>--path</b> option specifies to write the snapshot to the local directory <i>PATH</i>.</p> <p>See below for the <b>--rate-policy</b> option.</p>
<p>Common action options (as of LTTng 2.15.1):</p>
<p><b>--rate-policy</b>=<i>POLICY</i></p>
<p>Set the rate policy of the action to <i>POLICY</i> instead of <b>every:1</b> (always execute).</p><p>A trigger which “fires” (its condition is satisfied) leads to an execution request for each of its actions, in order. An execution request of a given action <i>A</i> first increments the execution request count <i>C</i> of <i>A</i>. An execution request can then become an actual execution when <i>C</i> satisfies the rate policy of <i>A</i>.</p>
<p><i>POLICY</i> is one of:</p>
<p><b>once-after:</b><i>COUNT</i></p>
<p>Only execute <i>A</i> when <i>C</i> is equal to <i>COUNT</i>.</p><p>In other words, execute <i>A</i> a single time after <i>COUNT</i> execution requests.</p> <p><b>every:</b><i>COUNT</i></p>
<p>Only execute <i>A</i> when <i>C</i> is a multiple of <i>COUNT</i>.</p><p>In other words, execute <i>A</i> every <i>COUNT</i> execution requests.</p> <p><i>COUNT</i> must be an integer greater than 0.</p>
<p>As of LTTng 2.15.1, you can use this option with any action type, but new action types in the future may not support it.</p> <h2>OPTIONS</h2> <h3>Identification</h3>
<p><b>--name</b>=<i>NAME</i></p>
<p>Set the unique name of the trigger to add to <i>NAME</i> instead of the <b>add-trigger</b> command automatically assigning one.</p>
<p><b>--owner-uid</b>=<i>UID</i></p>
<p>Add the trigger as the Unix user having the user ID <i>UID</i>.</p><p>You may only use this option if your Unix user is <b>root</b>.</p> <h3>Specifier</h3>
<p><b>--condition</b>=<i>CONDTYPE</i></p>
<p>Introductory option for a condition specifier of type <i>CONDTYPE</i>.</p><p>See the “Condition specifier” section above to learn more.</p> <p><b>--action</b>=<i>ACTTYPE</i></p>
<p>Introductory option for an action specifier of type <i>ACTTYPE</i>.</p><p>See the “Action specifier” section above to learn more.</p> <h3>Program information</h3>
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
<p><b>Example 1. Add an “event rule matches” trigger of which the action is to send a notification.</b></p> <p>The <b>event-rule-matches</b> trigger condition below specifies an event rule which matches any Linux system call entry event with a name starting with <b>exec</b>.</p>
 <pre>$ lttng add-trigger --condition=event-rule-matches \
                    --type=syscall:entry \
                    --name='exec*' --action=notify</pre> <p><b>Example 2. Add an “event rule matches” trigger of which the action is to stop a recording session and then rotate it.</b></p> <p>The <b>event-rule-matches</b> trigger condition below specifies an event rule which matches any user space tracepoint event with a name starting with <b>my_app:</b> and with a log level at least as severe as a warning.</p>
<p>The order of the <b>--action</b> options below is significant.</p>
 <pre>$ lttng add-trigger --condition=event-rule-matches \
                    --type=user --name='my_app:*' \
                    --log-level=TRACE_WARNING.. \
                    --action=stop-session my-session \
                    --action=rotate-session my-session</pre> <p>See <b>lttng-concepts</b>(7) to learn more about recording sessions and rotations.</p> <p><b>Example 3. Add an “event rule matches” trigger with a specific name.</b></p> <p>The <b>event-rule-matches</b> trigger condition below specifies an event rule which matches events which LTTng creates from the <b>my-logger</b> Python logger.</p>
<p>The added trigger is named <b>my-trigger</b>, a unique name for your Unix user.</p>
<p>See the <b>--name</b> option.</p>
 <pre>$ lttng add-trigger --name=my-trigger \
                    --condition=event-rule-matches \
                    --type=python --name=my-logger \
                    --action=snapshot-session my-session</pre> <p><b>Example 4. Add an “event rule matches” trigger as another Unix user.</b></p> <p>The command line below adds a trigger as the <b>mireille</b> Unix user.</p>
<p>Your Unix user must be <b>root</b> to use the <b>--owner-uid</b> option.</p>
<p>The condition of the trigger specifies an event rule which matches LTTng kernel tracepoint events with a name which starts with <b>sched</b>.</p>
 <pre># lttng add-trigger --owner-uid=$(id --user mireille) \
                    --condition=event-rule-matches \
                    --type=kernel --name='sched*' \
                    --action=notify</pre> <p><b>Example 5. Add an “event rule matches” trigger with a notification action to be executed every 10 times.</b></p> <p>The <b>event-rule-matches</b> trigger condition below specifies an event rule which matches all user space tracepoint events.</p>
<p>See the <b>--rate-policy</b> option above.</p>
 <pre>$ lttng add-trigger --condition=event-rule-matches \
                    --type=user --action=notify \
                    --rate-policy=every:10</pre> <p><b>Example 6. Add an “event rule matches” trigger with a recording session starting action to be executed a single time after 40 times.</b></p> <p>The <b>event-rule-matches</b> trigger condition below specifies an event rule which matches any Linux system call event (entry and exit) of which the <b>fd</b> event record field is less than 3.</p>
<p>See the <b>--rate-policy</b> option above.</p>
 <pre>$ lttng add-trigger --condition=event-rule-matches \
                    --type=syscall --filter='fd &lt; 3' \
                    --action=start-session my-session \
                    --rate-policy=once-after:40</pre> <p><b>Example 7. Add a “recording session consumed data size becomes greater than” trigger of which the action is to rotate the recording session.</b></p> <p>The <b>session-consumed-size-ge</b> trigger condition below is considered satisfied when the total consumed size of the recording session named <b>my-session</b> becomes greater than or equal to 100 MiB.</p>
 <pre>$ lttng add-trigger --condition=session-consumed-size-ge \
                    --session=my-session --threshold-size=100M \
                    --action=rotate-session my-session</pre> <p>See <b>lttng-concepts</b>(7) to learn more about recording sessions and rotations.</p> <p><b>Example 8. Add a “channel buffer usage becomes greater than or equal to” trigger of which the actions are to send a notification and to rotate the recording session.</b></p> <p>The <b>channel-buffer-usage-ge</b> trigger condition below is considered satisfied when the ring buffer usage of the Linux kernel channel named <b>my-channel</b> within the recording session named <b>my-session</b> becomes greater than or equal to 512 KiB.</p>
<p>The order of the <b>--action</b> options below is significant.</p>
 <pre>$ lttng add-trigger --condition=channel-buffer-usage-ge \
                    --session=my-session --channel=my-channel \
                    --domain=kernel --threshold-size=512k \
                    --action=notify \
                    --action=rotate-session my-session</pre> <p>See <b>lttng-concepts</b>(7) to learn more about recording sessions, channels, and rotations.</p> <p><b>Example 9. Add a “recording session rotation finishes” trigger of which the action is to send a notification.</b></p> <p>The <b>session-rotation-finishes</b> trigger condition below is considered satisfied when a rotation of the recording session named <b>my-session</b> finishes.</p>
 <pre>$ lttng add-trigger --condition=session-rotation-finishes \
                    --session=my-session --action=notify</pre> <p>See <b>lttng-concepts</b>(7) to learn more about recording sessions and rotations.</p> <h2>RESOURCES</h2>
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
<p><b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1), <b>lttng-list-triggers</b>(1), <b>lttng-remove-trigger</b>(1), <b>lttng-concepts</b>(7)</p>

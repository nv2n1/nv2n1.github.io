---
title: "lttng-enable-channel(1)"
name: "lttng-enable-channel"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lttng-enable-channel/"
description: "lttng-enable-channel – Create or enable LTTng channels"
---

<p>lttng-enable-channel – Create or enable LTTng channels</p> <h2>SYNOPSIS</h2>
<p>Create a Linux kernel channel:</p><pre><code>lttng [GENERAL OPTIONS] enable-channel --kernel
      [--discard | --overwrite] [--output=(mmap | splice)]
      [--subbuf-size=SIZE] [--num-subbuf=COUNT]
      [--switch-timer=PERIODUS] [--read-timer=PERIODUS]
      [--monitor-timer=PERIODUS]
      [--buffer-ownership=system] [--buffer-allocation=per-cpu]
      [--tracefile-size=SIZE [--tracefile-count=COUNT]]
      [--session=SESSION] CHANNEL</code></pre><p>Create a user space channel:</p><pre><code>lttng [GENERAL OPTIONS] enable-channel --userspace
      [--overwrite |
       [--discard] [--blocking-timeout=TIMEOUTUS]
       [--auto-reclaim-memory=(off | consumed | older-than:AGEUS)]]
      [--output=mmap] [--buffer-ownership=(user | process)]
      [--buffer-allocation=(per-cpu | per-channel)]
      [--buffer-preallocation=(preallocate | on-demand)]
      [--subbuf-size=SIZE] [--num-subbuf=COUNT]
      [--switch-timer=PERIODUS] [--read-timer=PERIODUS]
      [--monitor-timer=PERIODUS] [--watchdog-timer=PERIODUS]
      [--tracefile-size=SIZE [--tracefile-count=COUNT]]
      [--session=SESSION] CHANNEL</code></pre><p>Enable channel(s):</p><pre><code>lttng [GENERAL OPTIONS] enable-channel (--userspace | --kernel)
      [--session=SESSION] CHANNEL[,CHANNEL]...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>lttng enable-channel</b> command does one of:</p>

<p>•Create a channel named <i>CHANNEL</i>.</p>

<p>•Enable one or more disabled channels named <i>CHANNEL</i> (non-option argument, comma-separated).</p>
<p>See <b>lttng-concepts</b>(7) to learn more about channels.</p>
<p>The channel(s) to create or enable belong to:</p>
<p>With the <b>--session</b>=<i>SESSION</i> option</p>
<p>The recording session named <i>SESSION</i>.</p>
<p>Without the <b>--session</b> option</p>
<p>The current recording session (see <b>lttng-concepts</b>(7) to learn more about the current recording session).</p>
<p><b>Note</b> <br/>
</p> <p>The <b>lttng-enable-event</b>(1) command can automatically create a default channel when no channel exists for the provided tracing domain.</p>
 <p>See the “EXAMPLES” section below for usage examples.</p>
<p>List the channels of a given recording session with the <b>lttng-list</b>(1) and <b>lttng-status</b>(1) commands.</p>
<p>Disable an enabled channel with the <b>lttng-disable-channel</b>(1) command.</p>
<p><b>Important</b> <br/>
</p> <p>As of LTTng 2.15.1, you may NOT perform the following operations with the <b>enable-channel</b> command:</p>

<p>•Change an attribute of an existing channel.</p>

<p>•Enable a disabled channel once its recording session has been active (started; see <b>lttng-start</b>(1)) at least once.</p>

<p>•Create a channel once its recording session has been active at least once.</p>

<p>•Create a user space channel with a given buffer ownership model (<b>--buffer-ownership</b> set to <b>user</b> or <b>process</b>) and create a second user space channel with a different buffer ownership model in the same recording session.</p>
 <h2>OPTIONS</h2>
<p>See <b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1) for <i>GENERAL OPTIONS</i>.</p> <h3>Tracing domain</h3>
<p>One of:</p>
<p><b>-k</b>, <b>--kernel</b></p>
<p>Create or enable channels in the Linux kernel domain.</p>
<p><b>-u</b>, <b>--userspace</b></p>
<p>Create or enable channels in the user space domain.</p> <h3>Recording target</h3>
<p><b>-s</b> <i>SESSION</i>, <b>--session</b>=<i>SESSION</i></p>
<p>Create or enable channels in the recording session named <i>SESSION</i> instead of the current recording session.</p> <h3>Buffer ownership model</h3>
<p>One of:</p>
<p><b>--buffers-global</b></p>
<p>Equivalent to <b>--buffer-ownership</b>=<b>system</b>.</p><p>Deprecated.</p> <p><b>--buffer-ownership</b>=<i>MODEL</i></p>
<p>Depending on <i>MODEL</i>:</p><p><b>process</b></p>
<p>Allocate one set of ring buffers (one per CPU or one for the whole channel, depending on <b>--buffer-allocation</b>) for each instrumented process of:</p><p>If you connect to the root session daemon</p>
<p>All Unix users.</p><p>See the “Session daemon connection” section of <b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1) to learn how a user application connects to a session daemon.</p> <p>Otherwise</p>
<p>Your Unix user.</p>
<p>Only available with the <b>--userspace</b> option.</p> <p><b>system</b></p>
<p>Allocate a single set of ring buffers (one per CPU) for the whole system.</p><p>Only available with the <b>--kernel</b> option.</p>
<p>As of LTTng 2.15.1, this is the default buffer ownership model for the Linux kernel tracing domain, but this may change in the future.</p> <p><b>user</b></p>
<p>Allocate one set of ring buffers (one per CPU or one for the whole channel, depending on <b>--buffer-allocation</b>) shared by all the instrumented processes of:</p><p>If you connect to the root session daemon</p>
<p>Each Unix user.</p><p>See the “Session daemon connection” section of <b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1) to learn how a user application connects to a session daemon.</p> <p>Otherwise</p>
<p>Your Unix user.</p>
<p>Only available with the <b>--userspace</b> option.</p>
<p>As of LTTng 2.15.1, this is the default buffer ownership model for the user space tracing domain, but this may change in the future.</p> <p><b>--buffers-pid</b></p>
<p>Equivalent to <b>--buffer-ownership</b>=<b>process</b>.</p><p>Deprecated.</p> <p><b>--buffers-uid</b></p>
<p>Equivalent to <b>--buffer-ownership</b>=<b>user</b>.</p><p>Deprecated.</p> <h3>Buffer allocation policy</h3>
<p><b>--buffer-allocation</b>=<i>POLICY</i></p>
<p>Depending on <i>POLICY</i>, allocate one ring buffer for:</p><p><b>per-channel</b></p>
<p>The whole channel.</p><p>Setting <b>--buffer-ownership</b> to <b>user</b> or <b>process</b> determines what entity gets a channel-wise ring buffer.</p>
<p>Only available with the <b>--userspace</b> option.</p> <p><b>per-cpu</b></p>
<p>Each CPU.</p><p>Setting <b>--buffer-ownership</b> to <b>user</b>, <b>process</b>, or <b>system</b> determines what entity gets a set of per-CPU ring buffers.</p>
<p>Using this buffer allocation policy implies adding the <b>cpu_id</b> context field, without any way to remove it, for the created channel, similar to running:</p>
 <pre>$ lttng add-context --session=SESSION --channel=CHANNEL \
                    --type=cpu_id</pre> <p>As of LTTng 2.15.1, this is the default buffer allocation policy, but this may change in the future.</p> <h3>Buffer preallocation policy</h3>
<p><b>--buffer-preallocation</b>=<i>POLICY</i></p>
<p>Depending on <i>POLICY</i>, allocate:</p><p><b>preallocate</b></p>
<p>The full backing memory for all ring buffers when you create the channel.</p><p>This policy provides consistent performance but uses more memory upfront. Use this policy to optimize instrumented application startup time.</p>
<p>As of LTTng 2.15.1, this is the default buffer preallocation policy, but this may change in the future.</p> <p><b>on-demand</b></p>
<p>Backing memory for ring buffers incrementally, as needed during tracing.</p><p>This policy uses less initial memory but may introduce slight performance overhead when allocating new memory during tracing.</p> <p>Only available with the <b>--userspace</b> option.</p> <h3>Automatic memory reclaim</h3>
<p><b>--auto-reclaim-memory</b>=<i>STRATEGY</i></p>
<p>Set the automatic memory reclaim strategy to <i>STRATEGY</i> for the created channel.</p><p><i>STRATEGY</i> is one of:</p>
<p><b>off</b> (default)</p>
<p>No automatic memory reclaim.</p>
<p><b>consumed</b></p>
<p>LTTng automatically reclaims the memory of sub-buffers as soon as they’re consumed (read).</p><p>This strategy is not available for channels of recording sessions in snapshot mode or without an output.</p> <p><b>older-than:</b><i>AGEUS</i></p>
<p>LTTng automatically reclaims the memory of sub-buffers of which the <i>closing time</i> exceeds <i>AGEUS</i> µs.</p><p>The <b>ms</b> (milliseconds), <b>s</b> (seconds), <b>m</b> (minutes), and <b>h</b> (hours) suffixes are supported.</p>
<p>This is more or less equivalent to automatically running the <b>lttng-reclaim-memory</b>(1) command. LTTng automatically evaluates the eligibility of sub-buffers for a memory reclaim operation at regular intervals (every half <i>AGEUS</i> µs, but also at least a period defined at build time) and reclaims sub-buffers of which the age of the <i>closing time</i> have exceeded <i>AGEUS</i> µs.</p>
<p>More specifically:</p>
<p>If <i>AGEUS</i> &gt; last stream activity age</p>
<p>Only sub-buffers of which the age, at the moment of closing them, is greater than <i>AGEUS</i> are eligible for a memory reclaim.</p>
<p>If <i>AGEUS</i> &lt; last stream activity age</p>
<p><i>All</i> sub-buffers are eligible and LTTng flushes the targeted channel so that any open sub-buffer gets closed to become eligible.</p> <p>Only available with the <b>--userspace</b> and <b>--discard</b> options.</p> <h3>Event record loss mode</h3>
<p><b>--blocking-timeout</b>=<i>TIMEOUTUS</i></p>
<p>Set the blocking timeout value of the channel to <i>TIMEOUTUS</i> µs for instrumented applications executed with a set <b>LTTNG_UST_ALLOW_BLOCKING</b> environment variable.</p><p><i>TIMEOUTUS</i> is one of:</p>
<p><b>0</b> (default)</p>
<p>Do not block (non-blocking mode).</p>
<p><b>inf</b></p>
<p>Block forever until a sub-buffer is available to write the event record.</p>
<p><i>N</i>, a positive value</p>
<p>Wait for at most <i>N</i> µs when trying to write to a sub-buffer. After <i>N</i> µs, discard the event record.</p>
<p>This option is only available with both the <b>--userspace</b> and <b>--discard</b> options.</p> <p>One of:</p>
<p><b>--discard</b></p>
<p>Discard event records when there’s no available sub-buffer.</p><p>As of LTTng 2.15.1, this is the default event record loss mode, but this may change in the future.</p> <p><b>--overwrite</b></p>
<p>Overwrite the whole sub-buffer containing the oldest event records when there’s no available sub-buffer (flight recorder mode).</p> <h3>Sub-buffers</h3>
<p><b>--num-subbuf</b>=<i>COUNT</i></p>
<p>Use <i>COUNT</i> sub-buffers per ring buffer.</p><p>The effective value is <i>COUNT</i> rounded up to the next power of two.</p>
<p>Default values:</p>
<p><b>--userspace</b> and <b>--buffer-ownership</b>=<b>user</b> options</p>
<p><b>4</b></p>
<p><b>--userspace</b> and <b>--buffer-ownership</b>=<b>process</b> options</p>
<p><b>4</b></p>
<p><b>--kernel</b> and <b>--buffer-ownership</b>=<b>system</b> options</p>
<p><b>4</b></p>
<p><b>metadata</b> channel</p>
<p><b>2</b></p> <p><b>--output</b>=<i>TYPE</i></p>
<p>Set the output type of the channel to <i>TYPE</i>.</p><p><i>TYPE</i> is one of:</p>
<p><b>mmap</b></p>
<p>Share ring buffers between the tracer and the consumer daemon with the <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) system call.</p>
<p><b>splice</b></p>
<p>Share ring buffers between the tracer and the consumer daemon with the <b><a href="/docs/linux/man/2-splice/">splice</a></b>(2) system call.</p><p>Only available with the <b>--kernel</b> option.</p> <p>Default values:</p>
<p><b>--userspace</b> and <b>--buffer-ownership</b>=<b>user</b> options</p>
<p><b>mmap</b></p>
<p><b>--userspace</b> and <b>--buffer-ownership</b>=<b>process</b> options</p>
<p><b>mmap</b></p>
<p><b>--kernel</b> and <b>--buffer-ownership</b>=<b>system</b> options</p>
<p><b>splice</b></p>
<p><b>metadata</b> channel</p>
<p><b>mmap</b></p> <p><b>--subbuf-size</b>=<i>SIZE</i></p>
<p>Set the size of each sub-buffer to <i>SIZE</i> bytes.</p><p>The effective value is <i>SIZE</i> rounded up to the next power of two.</p>
<p>The <b>k</b> (KiB), <b>M</b> (MiB), and <b>G</b> (GiB) suffixes are supported.</p>
<p>The minimum sub-buffer size, for each tracer, is the maximum value between the default below and the system page size (see <b><a href="/docs/linux/man/1-getconf/">getconf</a></b>(1) with the <b>PAGE_SIZE</b> variable).</p>
<p>Default values:</p>
<p><b>--userspace</b> and <b>--buffer-ownership</b>=<b>user</b> options</p>
<p><b>524288</b></p>
<p><b>--userspace</b> and <b>--buffer-ownership</b>=<b>process</b> options</p>
<p><b>16384</b></p>
<p><b>--kernel</b> and <b>--buffer-ownership</b>=<b>system</b> options</p>
<p><b>1048576</b></p>
<p><b>metadata</b> channel</p>
<p><b>4096</b></p> <h3>Trace files</h3>
<p><b>--tracefile-count</b>=<i>COUNT</i></p>
<p>Limit the number of trace files which LTTng writes for this channel to <i>COUNT</i>.</p><p><i>COUNT</i> set to <b>0</b> means “unlimited”.</p>
<p>Default: <b>0</b>.</p>
<p>You must also use the <b>--tracefile-size</b> option with this option.</p> <p><b>--tracefile-size</b>=<i>SIZE</i></p>
<p>Set the maximum size of each trace file which LTTng writes for this channel to <i>SIZE</i> bytes.</p><p><i>SIZE</i> set to <b>0</b> means “unlimited”.</p>
<p>Default: <b>0</b>.</p>
<p><b>Note</b> <br/>
</p>
<p>Data streams which LTTng writes for a channel configured with this option may inaccurately report discarded event records as of CTF 1.8 and CTF 2.</p> <h3>Timers</h3>
<p><b>--monitor-timer</b>=<i>PERIODUS</i></p>
<p>Set the period of the monitor timer of the channel to <i>PERIODUS</i> µs.</p><p>Set <i>PERIODUS</i> to <b>0</b> to disable the monitor timer.</p>
<p>Default values:</p>
<p><b>--userspace</b> and <b>--buffer-ownership</b>=<b>user</b> options</p>
<p><b>1000000</b></p>
<p><b>--userspace</b> and <b>--buffer-ownership</b>=<b>process</b> options</p>
<p><b>1000000</b></p>
<p><b>--kernel</b> and <b>--buffer-ownership</b>=<b>system</b> options</p>
<p><b>1000000</b></p> <p><b>--read-timer</b>=<i>PERIODUS</i></p>
<p>Set the period of the read timer of the channel to <i>PERIODUS</i> µs.</p><p>Set <i>PERIODUS</i> to <b>0</b> to disable the read timer.</p>
<p>Default values:</p>
<p><b>--userspace</b> and <b>--buffer-ownership</b>=<b>user</b> options</p>
<p><b>0</b></p>
<p><b>--userspace</b> and <b>--buffer-ownership</b>=<b>process</b> options</p>
<p><b>0</b></p>
<p><b>--kernel</b> and <b>--buffer-ownership</b>=<b>system</b> options</p>
<p><b>200000</b></p>
<p><b>metadata</b> channel</p>
<p><b>0</b></p> <p><b>--switch-timer</b>=<i>PERIODUS</i></p>
<p>Set the period of the switch timer of the channel to <i>PERIODUS</i> µs.</p><p>Set <i>PERIODUS</i> to <b>0</b> to disable the switch timer.</p>
<p>Default values:</p>
<p><b>--userspace</b> and <b>--buffer-ownership</b>=<b>user</b> options</p>
<p><b>0</b></p>
<p><b>--userspace</b> and <b>--buffer-ownership</b>=<b>process</b> options</p>
<p><b>0</b></p>
<p><b>--kernel</b> and <b>--buffer-ownership</b>=<b>system</b> options</p>
<p><b>0</b></p>
<p><b>metadata</b> channel</p>
<p><b>0</b></p> <p><b>--watchdog-timer</b>=<i>PERIODUS</i></p>
<p>Set the period of the watchdog timer of the channel to <i>PERIODUS</i> µs.</p><p>Set <i>PERIODUS</i> to <b>0</b> to disable the watchdog timer.</p>
<p>You may only use this option with the <b>--userspace</b> and <b>--buffer-ownership</b>=<b>user</b> options.</p>
<p>Default value: <b>2000000</b>.</p> <h3>Program information</h3>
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
<p><b>Example 1. Create a Linux kernel channel with default attributes in the current recording session.</b></p> <p>The following command line only creates a new channel if <b>my-channel</b> doesn’t name an existing Linux kernel channel in the current recording session.</p>
 <pre>$ lttng enable-channel --kernel my-channel</pre> <p><b>Example 2. Create a user space channel with a per-process buffer ownership model in a specific recording session.</b></p> <p>See the <b>--session</b> and <b>--buffer-ownership</b> options.</p>
 <pre>$ lttng enable-channel --session=my-session --userspace \
                       --buffer-ownership=process my-channel</pre> <p><b>Example 3. Create a user space channel with a per-user buffer ownership model (default) and a per-channel buffer allocation policy.</b></p> <p>See the <b>--buffer-allocation</b> option.</p>
 <pre>$ lttng enable-channel --userspace \
                       --buffer-allocation=per-channel my-channel</pre> <p><b>Example 4. Create a user space channel with an “on-demand” preallocation policy and an automatic memory reclaim.</b></p> <p>See the <b>--buffer-preallocation</b> and <b>--auto-reclaim-memory</b> options.</p>
 <pre>$ lttng enable-channel --userspace my-channel \
                       --buffer-preallocation=on-demand \
                       --auto-reclaim-memory=older-than:30s</pre> <p><b>Example 5. Create a Linux kernel channel in the current recording session with four 32-MiB sub-buffers per ring buffer.</b></p> <p>See the <b>--num-subbuf</b> and <b>--subbuf-size</b> options.</p>
 <pre>$ lttng enable-channel --kernel my-channel \
                       --num-subbuf=4 --subbuf-size=32M</pre> <p><b>Example 6. Create a user space channel in the current recording session with trace file rotation.</b></p> <p>See the <b>--tracefile-count</b> and <b>--tracefile-size</b> options.</p>
 <pre>$ lttng enable-channel --userspace my-channel \
                       --tracefile-count=16 --tracefile-size=8M</pre> <p><b>Example 7. Enable two user space channels of a specific recording session.</b></p>  <pre>$ lttng enable-channel --session=my-session --userspace \
                       canal-d,rds</pre> <h2>RESOURCES</h2>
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
<p><b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1), <b>lttng-disable-channel</b>(1), <b>lttng-list</b>(1), <b>lttng-concepts</b>(7)</p>

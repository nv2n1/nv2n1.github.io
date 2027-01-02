---
title: "kw-debug(1)"
name: "kw-debug"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kw-debug/"
description: "kw-debug – Kernel debug -"
---

<p>kw-debug - Kernel debug -</p> <h2>SYNOPSIS</h2>
<pre><code>kw debug [(-e | --event) &lt;event-syntax&gt; [(-d | --disable)] [(-k | --history)] [(-f | --follow)] ]
kw debug [(-t | --ftrace)]
kw debug [(-g | --dmesg) [(-f | --follow)] [(-c | --cmd) "COMMAND"] ]
kw debug [(-l | --list)[=(&lt;ftrace&gt; | &lt;events&gt;)]] [(-e | --event)]
kw debug [--reset]
kw debug [(-h | --help)]
kw debug [(--verbose)]</code></pre><h2>DESCRIPTION</h2>
<p>Linux kernel provides multiple mechanisms for debugging; in particular, kw tries to simplify the debug process for three of them: events, ftrace, and dmesg. All the debug options intend to support remote and local targets.</p> <h3>EVENTS TRACE</h3>
<p>In order to take advantage of the event feature wrapped inside kw, it is necessary to follow the small syntax described below:</p> <p><b>event[:&lt;specific-event[[filter]]&gt;[,&lt;specific-event[[filter]]&gt;,...]][;event...]</b></p><p>Let's detail the above syntax step-by-step:</p> <ul> <li><i>event</i>: It should be an event available in the kernel, e.g., <i>/sys/kernel/debug/tracing/events/amdgpu_dm</i>. If you don't know what kind of events you have available for your debug task, you can use the list option. Notice that users can specify multiple events by separating them with ';'.</li> <li><i>specific-event</i>: Inside each event (informed via event), users can specify which specific event they want to check. For example, inside <i>amdgpu_dm</i> we have <i>amdgpu_dm_dc_clocks_state</i>, which can be translated to &quot;amdgpu_dm:amdgpu_dm_dc_clocks_state&quot;.</li> <li><i>filter</i>: Usually, each event supports filters and users can specify it via kw debug by using the filter syntax. For example: <i>amdgpu_dm:amdgpu_dm_dce_clocks_state[sclk_khz &gt; 0]</i>.</li>
</ul><p>Notice that users have a flexible way of defining the events they want to trace by using the event syntax. Additionally, the debug option provides other features that simplify the work with debug data from Linux Kernel.</p> <h3>FTRACE TRACE</h3>
<p>The kernel provides a feature named ftrace that enables developers to have a high-level view of the code execution. Kw wraps this feature under the <i>--ftrace</i> option. If the user does not provide any output, kw will display all available ftrace options.</p>
<p>The ftrace debug feature provides different trace algorithms (you can see all options by using the <i>--list</i> option) and simplifies the output. The <i>--ftrace</i> option wraps these two configurations by using the following syntax:</p> <p><b>ftrace_type[:filter[,filter, ...]]</b></p><p>Let's take a close look at the above syntax:</p> <ul> <li><i>ftrace_type</i>: Use this option to indicate the ftrace algorithm that you want to use.</li> <li><i>filter</i>: Ftrace allows users to filter its output. This option sets specific function names or even a pattern filtered by ftrace; notice that you can pass multiple filters separated by commas.</li>
</ul><h3>DMESG LOG</h3>
<p>Dmesg log is vital for debugging issues in the Linux kernel, and kw debug provides the --dmesg option to help developers quickly collect this information. Notice that this feature work in the local and remote context.</p> <h3>LIST</h3>
<p>There are multiple debug options available under ftrace and event. For this reason, kw debug provides the list feature responsible for showing the available options. If you use <i>--list</i> with no parameters, kw will show all ftrace algorithms and events options; you can provide the specific debug option by using ftrace or event. In particular, if you want to list details about a particular event, you can use <i>event:TARGET_EVENT</i>.</p> <h3>RESET</h3>
<p>When users cancel some of the debug operations, we might have a situation where we accidentally leave some configurations set, which may cause problems when trying to use the debug option a second time. In particular, it is common to have a hung process in the trace_pipe file. The option <i>--reset</i> is responsible for resetting and killing any debug option process.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-d, --disable:</b></dt> 
<dd>Disable all events specified inside <i>--event &quot;&quot;</i> and <i>--ftrace</i>. This feature does not apply to <i>--dmesg</i> option.</dd> 
<dt><b>-l, --list[=(&lt;ftrace&gt; | &lt;events&gt;)]:</b></dt> 
<dd>If used together with the event option, it will list all available events. If a specific event is informed via <i>--events &quot;&lt;event&gt;&quot;</i>, this option will only list specific events related to the &quot;&lt;event&gt;&quot;. This feature does not apply to --dmesg option.</dd> 
<dt><b>-k, --history:</b></dt> 
<dd>Create a debug directory that keeps track of all debugs made by the users. It creates a directory and organizes it based on an ID and date.</dd> 
<dt><b>-f, --follow:</b></dt> 
<dd>Real time output.</dd> 
<dt><b>-c, --cmd:</b></dt> 
<dd>If this parameter is used combined with <i>--event</i> or <i>--ftrace</i>, the following sequence will happen: (1) Enable specific trace, (2) collect trace in background, (3) run the command, (4) disable traces. When used with <i>--dmesg</i>, kw will (1) clean the dmesg log, (2) run the command, (3) and collect the log.</dd> 
<dt><b>--verbose:</b></dt> 
<dd>Verbose mode is an option that causes the kw program to display debug messages to track its steps. This functionality is very useful during the debugging process, allowing you to identify possible errors more easily.</dd>
</dl><h2>EXAMPLES</h2>
<p>For this set of examples, let's suppose that you are debugging the AMD GPU driver. You can start by trying to learn the options available to you via:</p> 
<pre>kw debug --list
</pre>
<p>The above command will show all debug options available in the target kernel. Now that you can see all the available options let's suppose that you have the amdgpu driver; you can list its specific events by using:</p> 
<pre>kw debug --list --event &quot;amdgpu_dm&quot;
</pre>
<p>You can also use:</p> 
<pre>kw debug --list=&quot;ftrace&quot;
kw debug --list=&quot;events:amdgpu_dm&quot;
</pre>
<p>Now that you found all the trace options available for your target driver, you can enable that event trace and follow it in real-time by using something like this:</p> 
<pre>kw debug --event &quot;amdgpu_dm:amdgpu_dm_atomic_update_cursor&quot; --follow
</pre>
<p>If you want to save the trace output in a log file, you can use the flag <i>--history</i>:</p> 
<pre>kw debug --event &quot;amdgpu_dm:amdgpu_dm_atomic_update_cursor&quot; --follow --history
</pre>
<p>If you interrupt the above command with Ctrl + C, kw will disable the target event in the target machine. In other words, something similar to the below command will be executed:</p> 
<pre>kw debug --event &quot;amdgpu_dm&quot; --disable
</pre>
<p>Another powerful debug trick is the <i>--cmd</i> option that makes kw enable the target trace, execute a specific command, disable the trace at the end, and bring the log to the host machine:</p> 
<pre>kw debug --event &quot;amdgpu_dm:amdgpu_dm_dce_clocks_state[sclk_khz &gt; 0]&quot; --cmd &quot;DO SOMETHING&quot;
</pre>
<p>If you want to see the dmesg log from the target machine, you can use:</p> 
<pre>kw debug --dmesg
</pre>
<p>For keeping following the dmesg log and save it locally, you can use:</p> 
<pre>kw debug --dmesg --follow --history
</pre>
<p>Let's say that you want to run a command in a remote machine and collect the dmesg log after the command execution, you can use:</p> 
<pre>kw debug --dmesg --cmd &quot;/home/user/specific_app&quot;
</pre>
<p>Suppose that you have an AMD and you want to track the display manager's behavior. You can use the below command to achieve this goal:</p> 
<pre>kw debug --ftrace=&quot;function_graph:amdgpu_dm*&quot; --follow --history
</pre>
<p>If you want to run a command and capture the ftrace, you can use:</p> 
<pre>kw debug --ftrace=&quot;function_graph:amdgpu_dm_*&quot; --cmd=&quot;/root/igt-build/tests/kms_atomic --run-subtest test-only&quot; --history
</pre>
<p>Reset the debug option to its default:</p> 
<pre>kw debug --reset
</pre>

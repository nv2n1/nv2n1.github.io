---
title: "perfetto(1)"
name: "perfetto"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perfetto/"
description: "perfetto – capture traces"
---

<p>perfetto – capture traces</p> <h2>DESCRIPTION</h2>
<p>This section describes how to use the perfetto commandline binary to capture traces. Examples are given in terms of an Android device connected over ADB.</p>
<p>perfetto has two modes for configuring the tracing session (i.e. what and how to collect):</p>
<dl> 
<dt><b>lightweight mode</b></dt> 
<dd>all config options are supplied as commandline flags, but the available data sources are restricted to ftrace and atrace. This mode is similar to <a href="https://developer.android.com/topic/performance/tracing/command-line">systrace</a>.</dd> 
<dt><b>normal mode</b></dt> 
<dd>the configuration is specified in a protocol buffer. This allows for full customisation of collected traces.</dd>
</dl> <h2>GENERAL OPTIONS</h2>
<p>The following table lists the available options when using perfetto in either mode.</p>
<dl> 
<dt>-d, --background</dt> 
<dd>Perfetto immediately exits the command-line interface and continues recording your trace in background.</dd> 
<dt>-D, --background-wait</dt> 
<dd>Like --background, but waits (up to 30s) for all data sources to be started before exiting.</dd> 
<dt>--notify-fd <i>FD</i></dt> 
<dd>Like --background-wait, but instead of daemonizing and waiting before exiting, writes one status byte and closes the given file descriptor. Writes 0 on success, non-zero on timeout/error. Not supported on Windows.</dd> 
<dt>-o, --out <i>OUT_FILE</i></dt> 
<dd>Specifies the desired path to the output trace file, or - for stdout. perfetto writes the output to the file described in the flags above. The output format compiles with the format defined in AOSP trace.proto.</dd> 
<dt>--no-clobber</dt> 
<dd>Do not overwrite an existing output file.</dd> 
<dt>--clone <i>TSID</i></dt> 
<dd>Creates a read-only clone of an existing tracing session identified by session id (see --query).</dd> 
<dt>--clone-by-name <i>NAME</i></dt> 
<dd>Creates a read-only clone of an existing tracing session identified by unique_session_name.</dd> 
<dt>--clone-for-bugreport</dt> 
<dd>Can only be used with --clone or --clone-by-name. Disables trace_filter on the cloned session.</dd> 
<dt>--add-note <i>key[=value]</i></dt> 
<dd>Adds a user note to the trace config. If =value is omitted, value is an empty string.</dd> 
<dt>--version</dt> 
<dd>Prints the perfetto version string and exits.</dd> 
<dt>--dropbox <i>TAG</i></dt> 
<dd><b>Deprecated.</b> Uploads your trace via the <a href="https://developer.android.com/reference/android/os/DropBoxManager.html">DropBoxManager API</a> using the tag you specify. Android only. Use --upload instead.</dd> 
<dt>--upload</dt> 
<dd>Uploads trace output to Android framework reporting paths configured in TraceConfig (android_report_config). Android only.</dd> 
<dt>--alert-id <i>ID</i></dt> 
<dd>Statsd metadata. ID of the alert that triggered this trace.</dd> 
<dt>--config-id <i>ID</i></dt> 
<dd>Statsd metadata. ID of the triggering config.</dd> 
<dt>--config-uid <i>UID</i></dt> 
<dd>Statsd metadata. UID of app which registered the triggering config.</dd> 
<dt>--subscription-id <i>ID</i></dt> 
<dd>Statsd metadata. ID of the subscription that triggered this trace.</dd> 
<dt>--save-for-bugreport</dt> 
<dd>If a trace with bugreport_score &gt; 0 is running, saves it into a file and outputs the path when done.</dd> 
<dt>--save-all-for-bugreport</dt> 
<dd>Clones all eligible bugreport sessions and saves them into bugreport output files.</dd> 
<dt>--no-guardrails</dt> 

<dd> <pre>Disables protections against excessive resource usage when using
`--upload` (testing only).
    </pre> </dd></dl>
<dl> 
<dt>--reset-guardrails</dt> 

<dd> <pre>Compatibility option. Guardrails no longer exist in `perfetto_cmd`; this
option remains for backwards compatibility.
    </pre> </dd></dl>
<dl> 
<dt>--query</dt> 

<dd> <pre>Queries the service state and prints it as human-readable text.
    </pre> </dd></dl>
<dl> 
<dt>--long</dt> 

<dd> <pre>Expands some fields in `--query` output (for example category lists).
    </pre> </dd></dl>
<p>Can only be used with --query.</p>
<dl> 
<dt>--query-raw</dt> 

<dd> <pre>Similar to `--query`, but prints raw proto-encoded bytes of
`tracing_service_state.proto`.
    </pre> </dd></dl>
<dl> 
<dt>--detach <i>KEY</i></dt> 

<dd> <pre>Detach from tracing session using the given key.
    </pre> </dd></dl>
<dl> 
<dt>--attach <i>KEY</i></dt> 

<dd> <pre>Re-attach to a detached tracing session using the given key.
    </pre> </dd></dl>
<dl> 
<dt>--stop</dt> 

<dd> <pre>Stop tracing once re-attached. Supported only with `--attach`.
    </pre> </dd></dl>
<dl> 
<dt>--is_detached <i>KEY</i></dt> 

<dd> <pre>Checks whether the session can be re-attached. Exit code semantics:
`0` yes, `2` no, `1` error.
    </pre> </dd></dl>
<dl> 
<dt>-h, --help</dt> 

<dd> <pre>Prints out help text for the `perfetto` tool.
    </pre> </dd></dl> <h2>SIMPLE MODE</h2>
<p>For ease of use, the perfetto command includes support for a subset of configurations via command line arguments. On-device, these configurations behave equivalently to the same configurations provided by a <i>CONFIG_FILE</i> (see below).</p>
<p>The general syntax for using perfetto in <i>simple</i> <i>mode</i> is as follows:</p>
<dl> 
 
<dd> <pre> adb shell perfetto [ --time TIMESPEC ] [ --buffer SIZE ] [ --size SIZE ]
     [ --app APP_NAME ]
    [ ATRACE_CAT | FTRACE_GROUP/FTRACE_NAME]...
    </pre> </dd>
</dl>
<p>The following table lists the available options when using perfetto in <i>simple mode</i>.</p>
<dl> 
<dt>-t, --time <i>TIME[s|m|h]</i></dt> 
<dd>Specifies the trace duration in seconds, minutes, or hours. For example, --time 1m specifies a trace duration of 1 minute. The default duration is 10 seconds.</dd> 
<dt>-b, --buffer <i>SIZE[mb|gb]</i></dt> 
<dd>Specifies the ring buffer size in megabytes (mb) or gigabytes (gb). The default parameter is --buffer 32mb.</dd> 
<dt>-s, --size <i>SIZE[mb|gb]</i></dt> 
<dd>Specifies the max file size in megabytes (mb) or gigabytes (gb). By default perfetto uses only in-memory ring-buffer.</dd> 
<dt>-a, --app <i>APP_NAME</i></dt> 
<dd>Specifies an Android app name for atrace app-level tracing.</dd>
</dl>
<p>This is followed by a list of event specifiers:</p>
<dl> 
<dt>ATRACE_CAT</dt> 
<dd>Specifies the atrace categories you want to record a trace for. For example, the following command traces Window Manager using atrace: adb shell perfetto --out FILE wm. To record other categories, see the <a href="https://cs.android.com/android/platform/superproject/main/+/main:frameworks/native/cmds/atrace/atrace.cpp">list of atrace categories</a>. Note: Available categories are Android version dependent.</dd> 
<dt>FTRACE_GROUP/FTRACE_NAME</dt> 
<dd>Specifies the ftrace events you want to record a trace for. For example, the following command traces sched/sched_switch events: adb shell perfetto --out FILE sched/sched_switch</dd>
</dl> <h2>NORMAL MODE</h2>
<p>The general syntax for using perfetto in <i>normal</i> <i>mode</i> is as follows:</p>
<dl> 
 
<dd> <pre> adb shell perfetto [ --txt ] --config CONFIG_FILE
    </pre> </dd>
</dl>
<p>The following table lists the available options when using perfetto in <i>normal</i> mode.</p>
<dl> 
<dt>-c, --config <i>CONFIG_FILE</i></dt> 
<dd>Specifies the path to a configuration file. In normal mode, some configurations may be encoded in a configuration protocol buffer. This file must comply with the protocol buffer schema defined in AOSP trace_config.proto. You select and configure the data sources using the DataSourceConfig member of the TraceConfig, as defined in AOSP data_source_config.proto. Use - to read config bytes from stdin.</dd> 
<dt>--txt</dt> 
<dd>Instructs perfetto to parse the config file as pbtxt. This flag is not a stable API and is not recommended for production.</dd>
</dl>

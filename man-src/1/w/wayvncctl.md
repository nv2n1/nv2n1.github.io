---
title: "wayvncctl(1)"
name: "wayvncctl"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wayvncctl/"
description: "wayvncctl – A command line control client for wayvnc(1)"
---

<p>wayvncctl – A command line control client for wayvnc(1)</p> <h2>SYNOPSIS</h2>
<pre><code>wayvncctl [options] [command [--parameter value ...]]</code></pre><h2>OPTIONS</h2>
<p><b>-S, --socket=&lt;path&gt;</b></p>
<p>Set wayvnc control socket path. Default: $XDG_RUNTIME_DIR/wayvncctl or /tmp/wayvncctl-$UID</p>
<p><b>-w, --wait</b></p>
<p>Wait for wayvnc to start up if it's not already running. Default: Exit immediately with an error if wayvnc is not running.</p>
<p><b>-r, --reconnect</b></p>
<p>If disconnected while waiting for events, wait for wayvnc to restart and re-register for events. Default: Exit when wayvnc exits.</p>
<p><b>-j, --json</b></p>
<p>Produce JSON output to stdout.</p>
<p><b>-V, --version</b></p>
<p>Show version info.</p>
<p><b>-v, --verbose</b></p>
<p>Be more verbose.</p>
<p><b>-h, --help</b></p>
<p>Get help about the wayvncctl command itself (lists these options). Does not connect to the wayvncctl control socket.</p> <h2>DESCRIPTION</h2>
<p><b>wayvnc(1)</b> allows runtime interaction via a unix socket json-ipc mechanism. This command line utility provides easy interaction with those commands.</p>
<p>This command is largely self-documenting:</p>

<ul> <li>Running <b>wayvncctl --help</b> lists all supported IPC commands.</li> <li>Running <b>wayvncctl command-name --help</b> returns a description of the given command and its available parameters.</li> <li>Running <b>wayvncctl event-receive --help</b> includes a list of all supported event names.</li> <li>Running <b>wayvncctl event-receive --show=event-name</b> returns a description of the given event and expected data fields.</li>
</ul> <h2>ASYNCHRONOUS EVENTS</h2>
<p>While <b>wayvncctl</b> normally terminates after sending one request and receiving the corresponding reply, the <b>event-receive</b> command acts differently. Instead of exiting immediately, <b>wayvncctl</b> waits for any events from the server, printing each to stdout as they arrive. This mode of operation will block until either it receives a signal to terminate, or until the wayvnc server terminates.</p>
<p>In <i>--json</i> mode, each event is printed on one line, with a newline character at the end, for ease in scripting:</p>
 <pre>$ wayvncctl --json event-receive
{&quot;method&quot;:&quot;client-connected&quot;,&quot;params&quot;:{&quot;id&quot;:&quot;0x10ef670&quot;,&quot;address&quot;:null,&quot;username&quot;:null,&quot;connection_count&quot;:1}}
{&quot;method&quot;:&quot;client-disconnected&quot;,&quot;params&quot;:{&quot;id&quot;:&quot;0x10ef670&quot;,&quot;address&quot;:null,&quot;username&quot;:null,&quot;connection_count&quot;:0}}</pre> <p>The default human-readable output is a multi-line YAML-like format, with two newline characters between each event:</p>
 <pre>$ wayvncctl event-receive
client-connected:
  id: 0x10ef670
  address: 192.168.1.18
  connection_count: 1
client-disconnected:
  id: 0x10ef670
  address: 192.168.1.18
  connection_count: 0
</pre> <h3>SPECIAL LOCAL EVENT TYPES</h3>
<p>Especially useful when using <i>--wait</i> or <i>--reconnect</i> mode, wayvncctl will generate 2 additional events not documented in <b>wayvnc(1)</b>:</p>
<p><b>wayvnc-startup</b></p>
<p>Sent when a successful wayvnc control connection is established and event registration has succeeded, both upon initial startup and on subsequent registrations with <i>--reconnect</i>.</p><p>No parameters.</p> <p><b>wayvnc-shutdown</b></p>
<p>Sent when the wayvnc control connection is dropped, usually due to wayvnc exiting.</p><p>No parameters.</p> <h2>EXAMPLES</h2>
<p>Get help on the &quot;output-set&quot; IPC command:</p>
 <pre>$ wayvncctl output-set --help
Usage: wayvncctl [options] output-set &lt;output-name&gt; [params]
...</pre> <p>Cycle to the next active output:</p>
 <pre>$ wayvncctl output-cycle</pre> <p>Get JSON-formatted version information:</p>
 <pre>$ wayvncctl --json version
{&quot;wayvnc&quot;:&quot;v0.5.0&quot;,&quot;neatvnc&quot;:&quot;v0.5.1&quot;,&quot;aml&quot;:&quot;v0.2.2&quot;}</pre> <p>A script that takes an action for each client connect and disconnect event:</p>
 <pre>#!/bin/bash
connection_count_now() {
    echo &quot;Total clients: $1&quot;
}
while IFS= read -r EVT; do
    case &quot;$(jq -r '.method' &lt;&lt;&lt;&quot;$EVT&quot;)&quot; in
        client-*onnected)
            count=$(jq -r '.params.connection_count' &lt;&lt;&lt;&quot;$EVT&quot;)
            connection_count_now &quot;$count&quot;
            ;;
        wayvnc-shutdown)
            connection_count_now 0
            ;;
    esac
done &lt; &lt;(wayvncctl --wait --reconnect --json event-receive)</pre> <h2>ENVIRONMENT</h2>
<p>The following environment variables have an effect on wayvncctl:</p>
<p><i>XDG_RUNTIME_DIR</i></p>
<p>Specifies the default location for the wayvncctl control socket.</p> <h2>SEE ALSO</h2>
<p><b>wayvnc(1)</b></p>

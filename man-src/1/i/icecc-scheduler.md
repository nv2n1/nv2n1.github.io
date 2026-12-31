---

title: "icecc-scheduler(1)"
name: "icecc-scheduler"
section: "1"
letter: "i"
url: "/docs/linux/man/1-icecc-scheduler/"
description: "icecc-scheduler – Icecream scheduler"
---

<p>icecc-scheduler – Icecream scheduler</p> <h2>SYNOPSIS</h2>
<pre><code>icecc-scheduler
[-d] [-r] [-l log-file] [-n net-name] [-p port] [-u user] [-v[v[v]]]</code></pre><h2>DESCRIPTION</h2>
<p>The Icecream scheduler is the central instance of an Icecream compile network. It distributes the compile jobs and provides the data for the monitors.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--daemonize</b></dt> 
<dd>Detach daemon from shell.</dd> 
<dt><b>-r</b>, <b>--persistent-client-connection</b></dt> 
<dd>Client connections are not disconnected from the scheduler even if there is a better scheduler available.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help message and exit.</dd> 
<dt><b>-l</b>, <b>--log-file</b> log-file</dt> 
<dd>Name of file where log output is written to.</dd> 
<dt><b>-n</b>, <b>--netname</b> net-name</dt> 
<dd>The name of the Icecream network the scheduler controls.</dd> 
<dt><b>-p</b>, <b>--port</b> port</dt> 
<dd>IP port the scheduler uses.</dd> 
<dt><b>-u</b>, <b>--user-uid</b> user</dt> 
<dd>Specify the system user used by the daemon, which must be different than ‘root’. If not specified, the daemon defaults to the ‘icecc’ system user if available, or ‘nobody’ if not.</dd> 
<dt><b>-v</b>, <b>-vv</b>, <b>-vvv</b></dt> 
<dd>Control verbosity of daemon. The more v the more verbose.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-icecream/">icecream</a>(7), <a href="/docs/linux/man/1-iceccd/">iceccd</a>(1), icemon(1)</p> <h2>AUTHOR</h2>
<p>Cornelius Schumacher</p>

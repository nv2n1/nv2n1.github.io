---

title: "iceccd(1)"
name: "iceccd"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iceccd/"
description: "iceccd – Icecream daemon"
---

<p>iceccd – Icecream daemon</p> <h2>SYNOPSIS</h2>
<pre><code>iceccd
[-b env-basedir] [--cache-limit MB] [-d] [-l log-file] [-m max-processes] [-N hostname] [-n node-name] [--nice level] [--no-remote] [-s scheduler-host] [-u user] [-v[v[v]]]</code></pre><h2>DESCRIPTION</h2>
<p>The Icecream daemon has to run on all nodes being part of the Icecream compile cluster. It receives compile jobs and executes them in a chroot environment. The compile clients send their compile environment the first time they send a job to a particular daemon, so that the environment of the daemon does not have to match the one of the client.</p>
<p>The daemon also has to run on clients sending compile jobs to the Icecream network. If a node should be able to send compile jobs, but never receive any, start the daemon with the option <b>-m 0</b>.</p>
<p>All Icecream daemons need to have contact to the Icecream scheduler which controls the distribution of data between compile nodes. Normally the daemon will automatically find the right scheduler. If this is not the case you can explicitly specify the name of the Icecream network and the host running the scheduler.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--env-basedir</b> env-basedir</dt> 
<dd>Base directory for storing compile environments sent to the daemon by the compile clients.</dd> 
<dt><b>--cache-limit</b> MB</dt> 
<dd>Maximum size in Mega Bytes of cache used to store compile environments of compile clients.</dd> 
<dt><b>-d</b>, <b>--daemonize</b></dt> 
<dd>Detach daemon from shell.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help message and exit.</dd> 
<dt><b>-l</b>, <b>--log-file</b> log-file</dt> 
<dd>Name of file where log output is written to.</dd> 
<dt><b>-m</b>, <b>--max-processes</b> max-processes</dt> 
<dd>Maximum number of compile jobs started in parallel on machine running the daemon.</dd> 
<dt><b>-N</b> hostname</dt> 
<dd>The name of the icecream host on the network.</dd> 
<dt><b>-n</b>, <b>--name</b>, <b>--netname</b> net-name</dt> 
<dd>The name of the icecream network the daemon should connect to. There has to be a scheduler running for the network under the same network name.</dd> 
<dt><b>--nice</b> level</dt> 
<dd>The level of niceness to use. Default is 5.</dd> 
<dt><b>--no-remote</b></dt> 
<dd>Prevents jobs from other nodes being scheduled on this one.</dd> 
<dt><b>-s</b>, <b>--scheduler-host</b> scheduler-host</dt> 
<dd>Name of host running the scheduler for the network the daemon should connect to. This option might help if the scheduler cannot broadcast its presence to the clients due to firewall settings or similar reasons, when this is enabled scheduler should use --persistent-client-connection.</dd> 
<dt><b>-u</b>, <b>--user-uid</b> user</dt> 
<dd>Specify the system user used by the daemon, which must be different than ‘root’. If not specified, the daemon defaults to the ‘icecc’ system user if available, or ‘nobody’ if not.</dd> 
<dt><b>-v</b>, <b>-vv</b>, <b>-vvv</b></dt> 
<dd>Control verbosity of daemon. The more v the more verbose.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-icecream/">icecream</a>(7), <a href="/docs/linux/man/1-icecc-scheduler/">icecc-scheduler</a>(1), icemon(1)</p> <h2>AUTHOR</h2>
<p>Cornelius Schumacher</p>

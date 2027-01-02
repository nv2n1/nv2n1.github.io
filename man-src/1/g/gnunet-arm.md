---
title: "gnunet-arm(1)"
name: "gnunet-arm"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-arm/"
description: "gnunet-arm – control GNUnet services"
---

<p><code>gnunet-arm</code> – control GNUnet services</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-arm</code></td> <td>[<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-d</code> | <code>--delete</code>] [<code>-e</code> | <code>--end</code>] [<code>-E</code> | <code>--no-stderr</code>] [<code>-h</code> | <code>--help</code>] [<code>-i</code> <var>SERVICE</var> | <code>--init=</code><var>SERVICE</var>] [<code>-I</code> | <code>--info</code>] [<code>-k</code> <var>SERVICE</var> | <code>--kill=</code><var>SERVICE</var>] [<code>-l</code> <var>FILENAME</var> | <code>--logfile=</code><var>FILENAME</var>] [<code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var>] [<code>-m</code> | <code>--monitor</code>] [<code>-O</code> | <code>--no-stdout</code>] [<code>-q</code> | <code>--quiet</code>] [<code>-r</code> | <code>--restart</code>] [<code>-s</code> | <code>--start</code>] [<code>-T</code> <code>-DELAY</code> | <code>--timeout=</code><var>TIMEOUT</var>] [<code>-v</code> | <code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-arm</code> can be used to start or stop GNUnet services, including the ARM service itself. The ARM service is a supervisor for GNUnet's service processes. ARM starts services on-demand or as configured and restarts them if they crash.</p>
<dl> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Use the configuration file FILENAME.</dd> 
<dt><code>-d</code> | <code>--delete</code></dt> 
<dd>Delete configuration file and directory on exit.</dd> 
<dt><code>-e</code> | <code>--end</code></dt> 
<dd>Shutdown all GNUnet services (including ARM itself). Running &quot;gnunet-arm -e&quot; is the usual way to shutdown a GNUnet peer.</dd> 
<dt><code>-E</code> | <code>--no-stderr</code></dt> 
<dd>Don't let gnunet-arm inherit stderr (standard error).</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print short help on options.</dd> 
<dt><code>-i</code> <var>SERVICE</var> | <code>--init=</code><var>SERVICE</var></dt> 
<dd>Starts the specified <var>SERVICE</var> if it is not already running. More specifically, this makes the service behave as if it were in the default services list.</dd> 
<dt><code>-I</code> | <code>--info</code></dt> 
<dd>List all running services.</dd> 
<dt><code>-k</code> <var>SERVICE</var> | <code>--kill=</code><var>SERVICE</var></dt> 
<dd>Stop <var>SERVICE</var> if it is running. While this will kill the service right now, the service may be restarted immediately if other services depend on it (the service is then started 'on-demand'). If the service used to be a 'default' service, its default-service status will be revoked. If the service was not a default service, it will just be (temporarily) stopped, but could be re-started on-demand at any time.</dd> 
<dt><code>-l</code> <var>FILENAME</var> | <code>--logfile=</code><var>FILENAME</var></dt> 
<dd>Write logs to FILENAME.</dd> 
<dt><code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var></dt> 
<dd>Use <var>LOGLEVEL</var> for logging. Valid values are DEBUG, INFO, WARNING and ERROR.</dd> 
<dt><code>-m</code> | <code>--monitor</code></dt> 
<dd>Monitor service activity of ARM. In this mode, the command will not terminate until the user presses CTRL-C (thus sending SIGTERM or SIGINT).</dd> 
<dt><code>-O</code> | <code>--no-stdout</code></dt> 
<dd>Don't let gnunet-arm inherit standard output</dd> 
<dt><code>-q</code> | <code>--quiet</code></dt> 
<dd>Don't print status messages.</dd> 
<dt><code>-r</code> | <code>--restart</code></dt> 
<dd>Stop and start all GNUnet default services.</dd> 
<dt><code>-s</code> | <code>--start</code></dt> 
<dd>Start all GNUnet default services on this system (and also ARM). Naturally, if a service is demanded by a default service, it will then also be started. Running &quot;gnunet-arm -s&quot; is the usual way to start a GNUnet peer.</dd> 
<dt><code>-T</code> <code>-DELAY</code> | <code>--timeout=</code><var>DELAY</var></dt> 
<dd>Exit with error status if operation does not finish after <var>DELAY</var>, provided in number of microseconds.</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Print GNUnet version number.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Start the gnunet-arm for the user:</p>

<p><code>gnunet-arm -s</code></p>
<p>Stop the gnunet-arm for the user:</p>

<p><code>$ gnunet-arm -e</code></p> <h2>SEE ALSO</h2>
<p>gnunet-config(1), gnunet-setup(1)</p>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>

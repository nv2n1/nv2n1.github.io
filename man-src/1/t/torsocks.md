---

title: "torsocks(1)"
name: "torsocks"
section: "1"
letter: "t"
url: "/docs/linux/man/1-torsocks/"
description: "torsocks – Shell wrapper to simplify the use of the torsocks(8) library to transparently torify an application."
---

<p>torsocks – Shell wrapper to simplify the use of the <a href="/docs/linux/man/8-torsocks/">torsocks</a>(8) library to transparently torify an application.</p>
 <h2>SYNOPSIS</h2>
<pre><code>torsocks [OPTIONS] [COMMAND [ARG ...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>torsocks</b> is a wrapper between the torsocks library and the application in order to make every Internet communication go through the Tor network.</p>
<p>By default, torsocks will assume that it should connect to the Tor SOCKS proxy running at 127.0.0.1 on port 9050 being the defaults of the Tor daemon.</p>
<p>In order to use a configuration file, torsocks tries to read the <b>/etc/tor/torsocks.conf</b> file or look for the environment variable TORSOCKS_CONF_FILE with the location of the file. If that file cannot be read, torsocks will use sensible defaults for most Tor installations.</p>
<p>For further information on configuration, see <b>torsocks.conf(5).</b></p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of possible options and commands.</dd> 
<dt><b>--shell</b></dt> 
<dd>Create a new shell with LD_PRELOAD including <b><a href="/docs/linux/man/8-torsocks/">torsocks</a>(8)</b>.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version.</dd> 
<dt><b>-u, --user</b></dt> 
<dd>Set username for the SOCKS5 authentication. Use for circuit isolation in Tor. Note that you MUST have a password set either by the command line, environment variable or configuration file (torsocks.conf(5).</dd> 
<dt><b>-p, --pass</b></dt> 
<dd>Set password for the SOCKS5 authentication. Use for circuit isolation in Tor. Note that you MUST have a username set either by the command line, environment variable or configuration file (torsocks.conf(5)).</dd> 
<dt><b>-a, --address</b></dt> 
<dd>Set Tor address. Accepts only numeric addresses.</dd> 
<dt><b>-P, --port</b></dt> 
<dd>Set Tor port.</dd> 
<dt><b>-i, --isolate</b></dt> 
<dd>Automatic tor isolation. Set the username and password for the SOCKS5 authentication method to a PID/current time based value automatically. Username and Password MUST NOT be set.</dd> 
<dt><b>-6, --ipv6</b></dt> 
<dd>Enable creation of ipv6 sockets.</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>Activate the debug mode. Output will be written on stderr.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Suppress every log messages (even errors).</dd> 
<dt><b>on | off</b></dt> 
<dd>This option adds or removes <b><a href="/docs/linux/man/8-torsocks/">torsocks</a>(8)</b> from the LD_PRELOAD environment variable for the current shell. If you want to use this option, you HAVE to source torsocks from your shell.  <pre>Add the torsocks library to LD_PRELOAD
$ . torsocks on
Remove the torsocks library from LD_PRELOAD
$ . torsocks off</pre> </dd> 
<dt><b>show | sh</b></dt> 
<dd>Show the current value of the LD_PRELOAD environment variable.  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>Please see <b><a href="/docs/linux/man/8-torsocks/">torsocks</a>(8)</b> for more detail on possible environment variables.</p> <h2>SEE ALSO</h2>
<p><b>torsocks(8),</b> <b>torsocks.conf(5)</b></p>
 <h2>CREDITS</h2>
<p>torsocks is distributed under the GNU General Public License version 2.</p>
<p>A Web site is available at https://www.torproject.org for more information.</p>
<p>You can also find the source code at https://git.torproject.org.</p>
<p>Mailing list for help is &lt;tor-talk@lists.torproject.org&gt; and for development use &lt;tor-dev@lists.torproject.org&gt;. You can find the project also on IRC server irc.oftc.net (OFTC) in #tor and #tor-dev.</p> <h2>AUTHOR</h2>
<p>torsocks was originally written by Robert Hogan and has been rewritten by David Goulet &lt;dgoulet@torproject.org&gt; in 2013.</p>

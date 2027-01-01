---
title: "lttng-create(1)"
name: "lttng-create"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lttng-create/"
description: "lttng-create – Create an LTTng recording session"
---

<p>lttng-create – Create an LTTng recording session</p> <h2>SYNOPSIS</h2>
<p>Create a local mode recording session:</p><pre><code>lttng [GENERAL OPTIONS] create [SESSION] [--shm-path=DIR]
      [--no-output | --output=DIR | --set-url=file://DIR]
      [--trace-format=(default | ctf-1.8 | ctf-2)]</code></pre><p>Create a network streaming mode recording session:</p><pre><code>lttng [GENERAL OPTIONS] create [SESSION] [--shm-path=DIR]
      (--set-url=URL | --ctrl-url=URL --data-url=URL)
      [--trace-format=(default | ctf-1.8 | ctf-2)]</code></pre><p>Create a snapshot mode recording session:</p><pre><code>lttng [GENERAL OPTIONS] create [SESSION] --snapshot [--shm-path=DIR]
      [--no-output | --output=DIR | --set-url=URL |
       --ctrl-url=URL --data-url=URL]
      [--trace-format=(default | ctf-1.8 | ctf-2)]</code></pre><p>Create a live mode recording session:</p><pre><code>lttng [GENERAL OPTIONS] create [SESSION] --live[=DELAYUS]
      [--shm-path=DIR] [--set-url=URL | --ctrl-url=URL --data-url=URL]
      [--trace-format=(default | ctf-1.8 | ctf-2)]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>lttng create</b> command creates a new recording session for your Unix user within the connected session daemon (see the “Session daemon connection” section of <b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1) to learn how a user application connects to a session daemon).</p>
<p>See <b>lttng-concepts</b>(7) to learn more about recording sessions.</p>
<p>Without the <i>SESSION</i> argument, LTTng automatically generates a recording session name having the <b>auto-</b><i>YYYYmmdd</i><b>-</b><i>HHMMSS</i> form, where <i>YYYYmmdd</i> and <i>HHMMSS</i> are the creation date and time. <i>SESSION</i> may NOT contain the character <b>/</b>.</p>
<p>Specify the path of the directory containing the shared memory files holding the channel ring buffers with the <b>--shm-path</b> option. Specifying a location on an NVRAM file system makes it possible to recover the latest recorded trace data when the system reboots after a crash with the <b>lttng-crash</b>(1) utility. Note that, as of LTTng 2.15.1, this feature is only available for user space channels.</p>
<p>By default, the <b>create</b> command automatically spawns:</p>

<p>•A session daemon for your Unix user if none is currently running.</p><p>Override the path of the session daemon binary to spawn with the general <b>--sessiond-path</b> option.</p>
<p>Avoid automatically spawning a session daemon with the general <b>--no-sessiond</b> option.</p> 
<p>•A relay daemon (see <b><a href="/docs/linux/man/8-lttng-relayd/">lttng-relayd</a></b>(8)) if all the following statements are true:</p>
<p>•You specify the <b>--live</b> option.</p>

<p>•You don’t specify any of the <b>--set-url</b>, <b>--ctrl-url</b>, or <b>--data-url</b> options.</p>

<p>•No relay daemon is currently listening for TCP connections on <b>127.0.0.1:5344</b> (default LTTng live reader connection address and port).</p>
<p>In this case, the <b>create</b> command spawns a relay daemon as such:</p>
 <pre><b>lttng-relayd</b> <b>--live-port</b>=<b>tcp://localhost:5344</b>
 </pre>
<p>Override the path of the relay daemon binary to spawn with the general <b>--relayd-path</b> option.</p>
<p>By default, the <b>create</b> command creates a recording session for which LTTng will write traces using the configured default format of <b><a href="/docs/linux/man/8-lttng-sessiond/">lttng-sessiond</a></b>(8) (see its <b>--default-trace-format</b> option). Use the a specific format with the <b>--trace-format</b> option.</p>
<p>On success, the <b>create</b> command sets the current recording session (see <b>lttng-concepts</b>(7) to learn more) to the created recording session.</p>
<p>See the “EXAMPLES” section below for usage examples.</p>
<p>Show the status of the current recording session with the <b>lttng-status</b>(1) command.</p>
<p>List the recording sessions of your Unix user, or of all users if your Unix user is <b>root</b>, within the connected session daemon with the <b>lttng-list</b>(1) command.</p>
<p>Start and stop one or more recording sessions with the <b>lttng-start</b>(1) and <b>lttng-stop</b>(1) commands.</p>
<p>Save and load a recording session with the <b>lttng-save</b>(1) and <b>lttng-load</b>(1) commands.</p>
<p>Allow and disallow specific processes to record events with the <b>lttng-track</b>(1) and <b>lttng-untrack</b>(1) commands.</p>
<p>Archive the current trace chunk of (rotate) a recording session with the <b>lttng-rotate</b>(1) command.</p>
<p>Destroy one or more recording session with the <b>lttng-destroy</b>(1) command.</p> <h3>Recording session modes</h3>
<p>As documented in <b>lttng-concepts</b>(7), LTTng offers four recording session modes:</p>
<p>Local mode</p>
<p>Write the trace data to the local file system.</p><p>The trace data output directory is:</p>
<p>With the <b>--no-output</b> option</p>
<p>None: the file system output is disabled.</p>
<p>With the <b>--output</b>=<i>DIR</i> or <b>--set-url</b>=<b>file://</b><i>DIR</i> option</p>
<p>The directory <i>DIR</i>.</p>
<p>Otherwise</p>
<p>A subdirectory, under the <b>$LTTNG_HOME/lttng-traces</b> (<b>$LTTNG_HOME</b> defaults to <b>$HOME</b>) directory, of which the name contains the recording session name and the date/time.</p> <p>Network streaming mode</p>
<p>Send the trace data over the network to a listening relay daemon (see <b><a href="/docs/linux/man/8-lttng-relayd/">lttng-relayd</a></b>(8)).</p><p>Set the trace output destination with the <b>--set-url</b> option, or with the <b>--ctrl-url</b> and <b>--data-url</b> options (see the “URL format” section below).</p> <p>Snapshot mode (<b>--snapshot</b> option)</p>
<p>Only write the trace data to the local file system or send it to a listening relay daemon (<b><a href="/docs/linux/man/8-lttng-relayd/">lttng-relayd</a></b>(8)) when LTTng takes a snapshot (see the <b>lttng-snapshot</b>(1) command).</p><p>With this mode, LTTng:</p>
<p>With the <b>--no-output</b> option</p>
<p>Does NOT add any snapshot output to the created recording session.</p>
<p>With the <b>--output</b> option, the <b>--set-url</b> option, or the <b>--ctrl-url</b> and <b>--data-url</b> options</p>
<p>Adds a snapshot output named <b>snapshot-1</b> using the provided path or URL(s) to the created recording session.</p>
<p>Otherwise</p>
<p>Adds an automatic snapshot output named <b>snapshot-1</b> to the created recording session.</p><p>The automatic snapshot output is a subdirectory, under the <b>$LTTNG_HOME/lttng-traces</b> (<b>$LTTNG_HOME</b> defaults to <b>$HOME</b>) directory, of which the name contains the recording session name and the date/time.</p> <p>Live mode (<b>--live</b> option)</p>
<p>Send the trace data over the network to a listening relay daemon (see <b><a href="/docs/linux/man/8-lttng-relayd/">lttng-relayd</a></b>(8)) for live reading.</p><p>Set the trace output destination with the <b>--set-url</b>=<i>URL</i> option, or with the <b>--ctrl-url</b>=<i>URL</i> and <b>--data-url</b>=<i>URL</i> options (see the “URL format” section below). <i>URL</i> may NOT start with <b>file://</b>.</p> <h3>URL format</h3>
<p>The argument of the <b>--set-url</b>=<i>URL</i>, <b>--ctrl-url</b>=<i>URL</i>, and <b>--data-url</b>=<i>URL</i> options is an URL.</p>
<p>There are two available <i>URL</i> formats.</p>
<p>Local format</p>  <pre>file://<i>TRACEDIR</i>
 </pre>
<p>The <b>file://</b> protocol targets the <b>local file system</b>: you may only use such an URL with the <b>--set-url</b> option when you create the recording session in local or snapshot mode (see the “Recording session modes” section above).</p><p><i>TRACEDIR</i></p>
<p>Absolute path to the directory containing the trace data on the local file system.</p> <p>Network format</p>  <pre><i>NETPROTO</i>://(<i>HOST</i> | <i>IPADDR</i>)[:<i>CTRLPORT</i>[:<i>DATAPORT</i>]][/<i>TRACEDIR</i>]
 </pre>
<p>This format is only available when you create the recording session in network streaming, snapshot (<b>--snapshot</b>), or live (<b>--live</b>) mode (see the “Recording session modes” section above).</p><p><i>NETPROTO</i></p>
<p>Network protocol, amongst:</p><p><b>net</b></p>
<p>TCP over IPv4.</p><p>The default values of <i>CTRLPORT</i> and <i>DATAPORT</i> are respectively 5342 and 5343.</p> <p><b>net6</b></p>
<p>TCP over IPv6.</p><p>The default values of <i>CTRLPORT</i> and <i>DATAPORT</i> are respectively 5342 and 5343.</p> <p><b>tcp</b></p>
<p>Same as the <b>net</b> protocol.</p><p>You may only use this with the <b>--ctrl-url</b> and <b>--data-url</b> options together.</p> <p><b>tcp6</b></p>
<p>Same as the <b>net6</b> protocol.</p><p>You can only be use this with the <b>--ctrl-url</b> and <b>--data-url</b> options together.</p> <p>(<i>HOST</i> | <i>IPADDR</i>)</p>
<p>Hostname or IP address.</p><p>IPv6 address must be enclosed in square brackets (<b>[</b> and <b>]</b>); see RFC 2732 &lt;https://www.ietf.org/rfc/rfc2732.txt&gt;.</p> <p><i>CTRLPORT</i></p>
<p>Control TCP port.</p>
<p><i>DATAPORT</i></p>
<p>Data TCP port.</p>
<p><i>TRACEDIR</i></p>
<p>Path of the directory containing the trace data on the remote file system.</p><p>This path is relative to the base output directory of the LTTng relay daemon (see the <b>--output</b> option of <b><a href="/docs/linux/man/8-lttng-relayd/">lttng-relayd</a></b>(8)).</p> <h2>OPTIONS</h2>
<p>See <b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1) for <i>GENERAL OPTIONS</i>.</p> <h3>Mode selection</h3>
<p>See the “Recording session modes” section above.</p>
<p>At most one of:</p>
<p><b>--live</b>[=<i>DELAYUS</i>]</p>
<p>Create the recording session in live mode.</p><p>The optional <i>DELAYUS</i> argument is the maximum time (in µs) you can wait for the data to be flushed (sent to the connected LTTng relay daemon). The default value of <i>DELAYUS</i> is 1000000.</p>
<p>Set the URL of the relay daemon to connect to with the <b>--set-url</b> option, or with the <b>--ctrl-url</b> and <b>--data-url</b> options, instead of using <b>net://127.0.0.1</b>.</p>
<p>The session daemon must be able to connect to a listening relay daemon (see <b><a href="/docs/linux/man/8-lttng-relayd/">lttng-relayd</a></b>(8)).</p> <p><b>--snapshot</b></p>
<p>Create the recording session in snapshot mode.</p><p>This is equivalent to:</p>

<p>•One of:</p><p>With the <b>--no-output</b> option</p>
<p>Not adding any snapshot output after LTTng creates the recording session.</p>
<p>With the <b>--output</b> option, the <b>--set-url</b> option, or the <b>--ctrl-url</b> and <b>--data-url</b> options</p>
<p>Adding a snapshot output named <b>snapshot-1</b> using the provided path or URL(s) immediately after LTTng creates the recording session.</p>
<p>Otherwise</p>
<p>Adding an automatic snapshot output named <b>snapshot-1</b> immediately after LTTng creates the recording session.</p><p>The automatic snapshot output is a subdirectory, under the <b>$LTTNG_HOME/lttng-traces</b> (<b>$LTTNG_HOME</b> defaults to <b>$HOME</b>) directory, of which the name contains the recording session name and the date/time.</p> 
<p>•Forcing all the channels to be created for the recording session to be configured with the <b>--override</b> and <b>--output</b>=<b>mmap</b> options (see <b>lttng-enable-channel</b>(1)).</p> <h3>Output</h3>
<p><b>--no-output</b></p>
<p>Depending on the recording session mode (see the “Recording session modes” section above):</p><p>Local mode</p>
<p>Disable the file system output.</p>
<p>Snapshot mode (<b>--snapshot</b> option)</p>
<p>Do NOT add a snapshot output after creating the recording session.</p> <p><b>-o</b> <i>DIR</i>, <b>--output</b>=<i>DIR</i></p>
<p>Equivalent to <b>--set-url</b>=<b>file://</b><i>DIR</i>.</p>
<p><b>--shm-path</b>=<i>DIR</i></p>
<p>Set the path of the directory containing the shared memory files holding the channel ring buffers to <i>DIR</i> on the local file sytem.</p><p><b>Note</b> <br/>
</p>
<p>As of LTTng 2.15.1, LTTng only considers this option for user space (including Java and Python) channels, but this may change in the future.</p> <p><b>-F</b> <i>FORMAT</i>, <b>--trace-format</b>=<i>FORMAT</i></p>
<p>Set the output format of the created recording session to <i>FORMAT</i>.</p><p><i>FORMAT</i> is one of:</p>
<p><b>default</b></p>
<p>Use the configured default format of <b><a href="/docs/linux/man/8-lttng-sessiond/">lttng-sessiond</a></b>(8) (see its <b>--default-trace-format</b> option).</p>
<p><b>ctf-1.8</b></p>
<p>CTF 1.8 &lt;https://diamon.org/ctf/v1.8.3/&gt; (legacy).</p>
<p><b>ctf-2</b></p>
<p>CTF 2 &lt;https://diamon.org/ctf/&gt; (preferred).</p>
<p>Default: <b>default</b>.</p> <h3>URL</h3>
<p>See the “URL format” section above to learn more about the syntax of the <i>URL</i> argument of the following options.</p>
<p><b>-C</b> <i>URL</i>, <b>--ctrl-url</b>=<i>URL</i></p>
<p>Set the control path URL to <i>URL</i>.</p><p>You must also use the <b>--data-url</b> option.</p>
<p>Not available in local mode (see the “Recording session modes” section above).</p>
<p>In snapshot mode, this is equivalent to using the <b>--ctrl-url</b> option of the <b>add-output</b> action of the <b>lttng-snapshot</b>(1) command immediately after creating the recording session.</p> <p><b>-D</b> <i>URL</i>, <b>--data-url</b>=<i>URL</i></p>
<p>Set the trace data path URL to <i>URL</i>.</p><p>You must also use the <b>--ctrl-url</b> option.</p>
<p>Not available in local mode (see the “Recording session modes” section above).</p>
<p>In snapshot mode, this is equivalent to using the <b>--data-url</b> option of the <b>add-output</b> action of the <b>lttng-snapshot</b>(1) command immediately after creating the recording session.</p> <p><b>-U</b> <i>URL</i>, <b>--set-url</b>=<i>URL</i></p>
<p>Set the destination URL of the control path and trace data to <i>URL</i>.</p><p>This URL remains unchanged as long as the recording session exists.</p>
<p>Depending on the recording session mode (see the “Recording session modes” section above):</p>
<p>Local mode</p>
<p><i>URL</i> must start with <b>file://</b>, followed with the destination directory path on the local file system.</p>
<p>Network streaming and live modes</p>
<p>Equivalent to using both the <b>--ctrl-url</b> and <b>--data-url</b> options.</p>
<p>Snapshot mode (<b>--snapshot</b> option)</p>
<p>Equivalent to using the <i>URL</i> non-option argument of the <b>add-output</b> action of the <b>lttng-snapshot</b>(1) command immediately after creating the recording session.</p> <h3>Program information</h3>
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
<p><b>Example 1. Create a normal mode recording session with a generated name.</b></p>  <pre>$ lttng create</pre> <p><b>Example 2. Create a normal mode recording session with a custom name.</b></p>  <pre>$ lttng create my-session</pre> <p><b>Example 3. Create a normal mode recording session with a specific output directory.</b></p> <p>See the <b>--output</b> option.</p>
 <pre>$ lttng create --output=/path/to/traces</pre> <p><b>Example 4. Create a network streaming mode recording session.</b></p> <p>See the “Output directory” section of <b><a href="/docs/linux/man/8-lttng-relayd/">lttng-relayd</a></b>(8) to understand where the relay daemon to connect to (<b>10.0.0.242</b>) writes the received traces.</p>
<p>See the <b>--set-url</b> option.</p>
 <pre>$ lttng create --set-url=net://10.0.0.242/inv4</pre> <p><b>Example 5. Create a snapshot mode recording session with a default snapshot output.</b></p> <p>See the <b>--snapshot</b> option.</p>
 <pre>$ lttng create --snapshot</pre> <p><b>Example 6. Create a snapshot mode recording session with a custom snapshot output.</b></p> <p>See the <b>--snapshot</b> and <b>--set-url</b> options.</p>
 <pre>$ lttng create --snapshot \
        --set-url=tcp://192.168.1.102:1234:5678/my-snapshots</pre> <p><b>Example 7. Create a snapshot mode recording session with no snapshot output.</b></p> <p>See the <b>--snapshot</b> and <b>--no-output</b> options.</p>
 <pre>$ lttng create --snapshot --no-output</pre> <p><b>Example 8. Create an LTTng live mode recording session with a default relay daemon URL.</b></p> <p>See the <b>--live</b> option.</p>
 <pre>$ lttng create --live</pre> <p><b>Example 9. Create an LTTng live mode recording session with a custom live timer period and relay daemon URL.</b></p> <p>See the <b>--live</b> and <b>--set-url</b> options.</p>
 <pre>$ lttng create --live=250000 \
               --set-url=tcp://relayd34:4885:4886</pre> <p><b>Example 10. Create a normal mode recording session with a custom directory containing the ring buffer shared memory files.</b></p> <p>See the <b>--shm-path</b> option.</p>
 <pre>$ lttng create my-session --shm-path=/mnt/nvram2/lttng</pre> <h2>RESOURCES</h2>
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
<p><b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1), <b>lttng-destroy</b>(1), <b>lttng-enable-channel</b>(1), <b>lttng-list</b>(1), <b>lttng-rotate</b>(1), <b>lttng-save</b>(1), <b>lttng-set-session</b>(1), <b>lttng-start</b>(1), <b>lttng-status</b>(1), <b>lttng-track</b>(1), <b>lttng-concepts</b>(7), <b><a href="/docs/linux/man/8-lttng-relayd/">lttng-relayd</a></b>(8), <b><a href="/docs/linux/man/8-lttng-sessiond/">lttng-sessiond</a></b>(8)</p>

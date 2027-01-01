---
title: "lttng-snapshot(1)"
name: "lttng-snapshot"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lttng-snapshot/"
description: "lttng-snapshot – Take a snapshot of an LTTng recording session"
---

<p>lttng-snapshot – Take a snapshot of an LTTng recording session</p> <h2>SYNOPSIS</h2>
<p>Take a recording session snapshot:</p><pre><code>lttng [GENERAL OPTIONS] snapshot record [--max-size=SIZE]
      [--name=NAME] [--session=SESSION]
      [--ctrl-url=URL --data-url=URL | URL]</code></pre><p>Add a snapshot output to a recording session:</p><pre><code>lttng [GENERAL OPTIONS] snapshot add-output [--max-size=SIZE]
      [--name=NAME] [--session=SESSION]
      (--ctrl-url=URL --data-url=URL | URL)</code></pre><p>Show the snapshot output of a recording session:</p><pre><code>lttng [GENERAL OPTIONS] snapshot list-output [--session=SESSION]</code></pre><p>Remove the snapshot output from a recording session:</p><pre><code>lttng [GENERAL OPTIONS] snapshot del-output [--session=SESSION] 1</code></pre><h2>DESCRIPTION</h2>
<p>The <b>lttng snapshot</b> command can take a snapshot of, add or remove a snapshot output, and show the snapshot output of:</p>
<p>With the <b>--session</b>=<i>SESSION</i> option</p>
<p>The recording session named <i>SESSION</i>.</p>
<p>Without the <b>--session</b> option</p>
<p>The current recording session (see <b>lttng-concepts</b>(7) to learn more about the current recording session).</p>
<p>See <b>lttng-concepts</b>(7) to learn more about recording sessions.</p>
<p>A <i>snapshot</i> is a dump of the current sub-buffers of all the channels of the selected recording session.</p>
<p>When LTTng takes a snapshot, it sends the sub-buffer dump of the selected recording session to the local file system or over the network to a listening relay daemon (<b><a href="/docs/linux/man/8-lttng-relayd/">lttng-relayd</a></b>(8)). See the “Snapshot output” section below to learn more.</p>
<p>When LTTng takes a snapshot, it does NOT clear the sub-buffers of the selected recording session. In other words, different snapshots of the selected recording session can contain the same event records.</p>
<p>You must have created the selected recording session in snapshot mode (see the <b>--snapshot</b> option of the <b>lttng-create</b>(1) command as well as <b>lttng-concepts</b>(7) to learn more about recording session modes) to use the <b>snapshot</b> command.</p>
<p>A <b>snapshot-session</b> trigger action can also take a recording session snapshot (see <b>lttng-add-trigger</b>(1)).</p>
<p>See the “EXAMPLES” section below for usage examples.</p>
<p>If you want, instead, to keep all the trace data, but divide it into archived chunks which are then, like snapshots, ready to be processed, see the recording session rotation feature in <b>lttng-concepts</b>(7). Trace chunk archives do NOT overlap like snapshots can.</p>
<p><b>Note</b> <br/>
</p> <p>Before you take a snapshot on a system with a high event throughput, the LTTng project recommends that you first run the <b>lttng-stop</b>(1) command. Otherwise, the snapshot could contain “holes”, the result of the tracers overwriting unconsumed trace packets during the snapshot operation.</p>
<p>After LTTng writes the snapshot trace data, you can restart the recording session with the <b>lttng-start</b>(1) command.</p>
 <h3>Snapshot output</h3>
<p>When you take a recording session snapshot with the <b>record</b> action, LTTng writes the snapshot trace files to:</p>
<p>If you specify the <i>URL</i> non-option argument or the <b>--ctrl-url</b> and <b>--data-url</b> options</p>
<p>The output defined by the <i>URL</i> non-option argument or by the arguments of the options.</p><p>See <b>lttng-create</b>(1) for the format of <i>URL</i>.</p> <p>Otherwise</p>
<p>The snapshot output of the selected recording session.</p><p>Add a snapshot output to a recording session with the <b>add-output</b> action. As of LTTng 2.15.1, you may only add one snapshot output to a given recording session.</p>
<p>When you create a snapshot mode recording session with the <b>--snapshot</b> option of the <b>lttng-create</b>(1) command, and without its <b>--no-output</b> option, the <b>create</b> command automatically adds a snapshot output named <b>snapshot-1</b> to the created recording session:</p>
<p>With its <b>--output</b>, <b>--set-url</b>, <b>--ctrl-url</b>, or <b>--data-url</b> options</p>
<p>Equivalent to using the <b>add-output</b> action with the provided or equivalent URL(s) immediately after creating the recording session.</p>
<p>Otherwise</p>
<p>A subdirectory, under the <b>$LTTNG_HOME/lttng-traces</b> (<b>$LTTNG_HOME</b> defaults to <b>$HOME</b>) directory, of which the name contains the recording session name and the date/time.</p>
<p>Show the current snapshot output of a recording session with the <b>list-output</b> action.</p>
<p>Remove the snapshot output of a recording session with the <b>del-output</b> action.</p> <p>For both the <b>record</b> and <b>add-output</b> actions:</p>

<p>•Assign a name to a snapshot output with the <b>--name</b>=<i>NAME</i> option.</p><p><i>NAME</i> becomes part of the snapshot trace file names which LTTng sends to this output.</p> 
<p>•By default, the snapshot files can be as big as the sum of the sizes of all the sub-buffers of all the channels of the selected recording session.</p><p>Set the maximum total size of all the snapshot trace files LTTng writes with the <b>--max-size</b> option.</p> <h2>OPTIONS</h2>
<p>See <b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1) for <i>GENERAL OPTIONS</i>.</p> <h3>Recording target</h3>
<p><b>-s</b> <i>SESSION</i>, <b>--session</b>=<i>SESSION</i></p>
<p>Take a snapshot of the sub-buffers of the recording session named <i>SESSION</i> instead of the current recording session.</p> <h3>Output</h3>
<p>See the “Snapshot output” section above.</p>
<p><b>-C</b> <i>URL</i>, <b>--ctrl-url</b>=<i>URL</i></p>
<p>Set the control path URL to <i>URL</i>.</p><p>You must also use the <b>--data-url</b> option.</p>
<p>See <b>lttng-create</b>(1) for the format of <i>URL</i>.</p> <p><b>-D</b> <i>URL</i>, <b>--data-url</b>=<i>URL</i></p>
<p>Set the trace data path URL to <i>URL</i>.</p><p>You must also use the <b>--ctrl-url</b> option.</p>
<p>See <b>lttng-create</b>(1) for the format of <i>URL</i>.</p> <p><b>-m</b> <i>SIZE</i>, <b>--max-size</b>=<i>SIZE</i></p>
<p>Set the maximum total size of all the snapshot trace files LTTng writes when taking a snapshot to <i>SIZE</i> bytes.</p><p>The <b>k</b> (KiB), <b>M</b> (MiB), and <b>G</b> (GiB) suffixes are supported.</p> <p><b>-n</b> <i>NAME</i>, <b>--name</b>=<i>NAME</i></p>
<p>Assign the name <i>NAME</i> to the snapshot output.</p> <h3>Program information</h3>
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
<p><b>Example 1. Take a snapshot of the current recording session, sending the trace files to its snapshot output.</b></p>  <pre>$ lttng snapshot record</pre> <p><b>Example 2. Take a snapshot of a specific recording session, giving it a custom name.</b></p> <p>See the <b>--session</b> and <b>--name</b> options.</p>
 <pre>$ lttng snapshot record --session=my-session --name=SNAP</pre> <p><b>Example 3. Take a snapshot of the current recording session, sending the trace files to a custom location.</b></p> <p>See the “Output directory” section of <b><a href="/docs/linux/man/8-lttng-relayd/">lttng-relayd</a></b>(8) to understand where the relay daemon to connect to (<b>3.96.87.215</b>) writes the received traces.</p>
 <pre>$ lttng snapshot record net://3.96.87.215</pre> <p><b>Example 4. Replace the snapshot output of a specific recording session with a local file system path.</b></p> <p>See the <b>--session</b> option.</p>
 <pre>$ lttng snapshot del-output --session=monk 1
$ lttng snapshot add-output --session=monk \
                 file:///path/to/snapshots</pre> <p><b>Example 5. Take a snapshot of the current recording session, making sure its size is not over 4 MiB.</b></p> <p>See the <b>--max-size</b> option.</p>
 <pre>$ lttng snapshot record --max-size=4M</pre> <h2>RESOURCES</h2>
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
<p><b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1), <b>lttng-create</b>(1), <b>lttng-concepts</b>(7)</p>

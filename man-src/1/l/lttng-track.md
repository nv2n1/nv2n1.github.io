---
title: "lttng-track(1)"
name: "lttng-track"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lttng-track/"
description: "lttng-track – Allow specific processes to record LTTng events"
---

<p>lttng-track – Allow specific processes to record LTTng events</p> <h2>SYNOPSIS</h2>
<p>Allow specific processes to record Linux kernel events:</p><pre><code>lttng [GENERAL OPTIONS] track --kernel [--session=SESSION]
      (--pid=PID[,PID]... | --vpid=VPID[,VPID]... |
       --uid=UID[,UID]... | --vuid=VUSER[,VUSER]... |
       --gid=GID[,GID]... | --vgid=VGROUP[,VGROUP]...)...
lttng [GENERAL OPTIONS] track --kernel [--session=SESSION]
      --all (--pid | --vpid | --uid | --vuid | --gid | --vgid)...</code></pre><p>Allow specific processes to record user space events:</p><pre><code>lttng [GENERAL OPTIONS] track --userspace [--session=SESSION]
      (--vpid=VPID[,VPID]... | --vuid=VUSER[,VUSER]... |
       --vgid=VGROUP[,VGROUP]...)...
lttng [GENERAL OPTIONS] track --userspace [--session=SESSION]
      --all (--vpid | --vgid | --vuid)...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>lttng track</b> command allows one or more processes to record LTTng events based on their attributes within:</p>
<p>With the <b>--session</b>=<i>SESSION</i> option</p>
<p>The recording session named <i>SESSION</i>.</p>
<p>Without the <b>--session</b> option</p>
<p>The current recording session (see <b>lttng-concepts</b>(7) to learn more about the current recording session).</p>
<p>See <b>lttng-concepts</b>(7) to learn more about recording sessions and recording event rules.</p>
<p>The <b>track</b> command adds values to <i>inclusion sets</i> of process attributes. The available inclusion sets are, for a given recording session:</p>
<p>With the <b>--kernel</b> option</p> 
<p>•Process ID (PID).</p>

<p>•Virtual process ID (VPID).</p><p>This is the PID as seen by the application.</p> 
<p>•Unix user ID (UID).</p>

<p>•Virtual Unix user ID (VUID).</p><p>This is the UID as seen by the application.</p> 
<p>•Unix group ID (GID).</p>

<p>•Virtual Unix group ID (VGID).</p><p>This is the GID as seen by the application.</p> <p>With the <b>--userspace</b> option</p> 
<p>•VPID</p>

<p>•VUID</p>

<p>•VGID</p> <p>When an event <i>E</i> satisfies all the other explicit and implicit conditions of an event rule <i>ER</i>, <i>ER</i> matches <i>E</i> if the attributes of the process for which LTTng creates <i>E</i> are <b>all</b> part of the inclusion sets of the recording session and domain of <i>ER</i>.</p>
<p>By default, on recording session creation (see <b>lttng-create</b>(1)), all processes are allowed to record events. In other words, all the inclusion sets of the recording session contain all the possible process attribute values.</p>
<p>If a given inclusion set <i>IS</i> contains all the possible values (<b>--all</b> option), then using the <b>track</b> command to add one or more values <i>V</i> to <i>IS</i>:</p>

<p>1.Removes all the values from <i>IS</i>.</p><p>This effectively makes <i>IS</i> empty.</p> 
<p>2.Adds <i>V</i> to <i>IS</i>.</p>
<p>Example: with the PID inclusion set, you can record all the system calls of a given process:</p>
 <pre>$ lttng enable-event --kernel --all --syscall
$ lttng track --kernel --pid=2345
$ lttng start</pre> <p>See the “EXAMPLES” section below for usage examples.</p>
<p>Remove values from an inclusion set with the <b>lttng-untrack</b>(1) command.</p> <h3>Inclusion set example</h3>
<p>This example operates on the Linux kernel process ID (PID) inclusion set of the current recording session to show how an inclusion set works.</p>
<p>Assume the maximum system PID is 7 for this example.</p>

<p>1.Initial inclusion set:</p> <pre>[0] [1] [2] [3] [4] [5] [6] [7]</pre> 
<p>2.Command:</p> <pre>$ lttng track --kernel --pid=3,6,7</pre> <p>Inclusion set is now:</p>
 <pre>[ ] [ ] [ ] [3] [ ] [ ] [6] [7]</pre> 
<p>3.Command:</p> <pre>$ lttng untrack --kernel --pid=7</pre> <p>Inclusion set is now:</p>
 <pre>[ ] [ ] [ ] [3] [ ] [ ] [6] [ ]</pre> 
<p>4.Command:</p> <pre>$ lttng track --kernel --pid=1,5</pre> <p>Inclusion set is now:</p>
 <pre>[ ] [1] [ ] [3] [ ] [5] [6] [ ]</pre> <p>Remove values from an inclusion set with the <b>lttng-untrack</b>(1) command.</p> <h2>OPTIONS</h2>
<p>See <b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1) for <i>GENERAL OPTIONS</i>.</p> <h3>Tracing domain</h3>
<p>One of:</p>
<p><b>-k</b>, <b>--kernel</b></p>
<p>Add values to one or more Linux kernel inclusion sets.</p>
<p><b>-u</b>, <b>--userspace</b></p>
<p>Add values to one or more user space inclusion sets.</p> <h3>Recording target</h3>
<p><b>-s</b> <i>SESSION</i>, <b>--session</b>=<i>SESSION</i></p>
<p>Add values to one or more inclusion sets of the recording session named <i>SESSION</i> instead of the current recording session.</p> <h3>Inclusion set selection</h3>
<p><b>-p</b> [<i>PID</i>[,<i>PID</i>]...], <b>--pid</b>[=<i>PID</i>[,<i>PID</i>]...]</p>
<p>For each <i>PID</i> argument, add <i>PID</i> to the process ID inclusion set of the selected recording session and domain.</p><p><i>PID</i> is the process ID attribute of a process as seen from the root PID namespace (see <b><a href="/docs/linux/man/7-pid_namespaces/">pid_namespaces</a></b>(7)).</p>
<p>Only available with <b>--kernel</b> option.</p> <p><b>--vpid</b>[=<i>VPID</i>[,<i>VPID</i>]...]</p>
<p>For each <i>VPID</i> argument, add <i>VPID</i> to the virtual process ID inclusion set of the selected recording session and domain.</p><p><i>VPID</i> is the virtual process ID attribute of a process as seen from the PID namespace of the process (see <b><a href="/docs/linux/man/7-pid_namespaces/">pid_namespaces</a></b>(7)).</p> <p><b>--uid</b>[=<i>USER</i>[,<i>USER</i>]...]</p>
<p>For each <i>USER</i> argument, add <i>USER</i> to the user ID inclusion set of the selected recording session and domain.</p><p><i>USER</i> is either:</p>

<p>•The real user ID (see <b><a href="/docs/linux/man/3-getuid/">getuid</a></b>(3)) of a process as seen from the root user namespace (see <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7)).</p>

<p>•A user name.</p><p>The connected LTTng session daemon (see <b><a href="/docs/linux/man/8-lttng-sessiond/">lttng-sessiond</a></b>(8)) performs the user name resolution on addition to the user ID inclusion set.</p> <p>Only available with <b>--kernel</b> option.</p> <p><b>--vuid</b>[=<i>VUSER</i>[,<i>VUSER</i>]...]</p>
<p>For each <i>VUSER</i> argument, add <i>VUSER</i> to the virtual user ID inclusion set of the selected recording session and domain.</p><p><i>VUSER</i> is either:</p>

<p>•The real user ID (see <b><a href="/docs/linux/man/3-getuid/">getuid</a></b>(3)) of a process as seen from the user namespace (see <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7)).</p>

<p>•A user name.</p><p>The connected LTTng session daemon (see <b><a href="/docs/linux/man/8-lttng-sessiond/">lttng-sessiond</a></b>(8)) performs the user name resolution on addition to the virtual user ID inclusion set.</p> <p><b>--gid</b>[=<i>GROUP</i>[,<i>GROUP</i>]...]</p>
<p>For each <i>GROUP</i> argument, add <i>GROUP</i> to the group ID inclusion set of the selected recording session and domain.</p><p><i>GROUP</i> is either:</p>

<p>•The real group ID (see <b><a href="/docs/linux/man/3-getgid/">getgid</a></b>(3)) of a process as seen from the root user namespace (see <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7)).</p>

<p>•A group name.</p><p>The connected LTTng session daemon (see <b><a href="/docs/linux/man/8-lttng-sessiond/">lttng-sessiond</a></b>(8)) performs the group name resolution on addition to the group ID inclusion set.</p> <p>Only available with <b>--kernel</b> option.</p> <p><b>--vgid</b>[=<i>VGROUP</i>[,<i>VGROUP</i>]...]</p>
<p>For each <i>VGROUP</i> argument, add <i>VGROUP</i> to the virtual group ID inclusion set of the selected recording session and domain.</p><p><i>VGROUP</i> is either:</p>

<p>•The real group ID (see <b><a href="/docs/linux/man/3-getgid/">getgid</a></b>(3)) of a process as seen from the user namespace (see <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7)).</p>

<p>•A group name.</p><p>The connected LTTng session daemon (see <b><a href="/docs/linux/man/8-lttng-sessiond/">lttng-sessiond</a></b>(8)) performs the group name resolution on addition to the virtual group ID inclusion set.</p> <h3>Inclusion set operation</h3>
<p><b>-a</b>, <b>--all</b></p>
<p>With one or more empty <b>--pid</b>, <b>--vpid</b>, <b>--uid</b>, <b>--vuid</b>, <b>--gid</b>, and <b>--vgid</b> options: add <b>all</b> the possible values to the selected inclusion sets.</p> <h3>Program information</h3>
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
<p><b>Example 1. Add the PIDs 1728 and 3775 to the Linux kernel process ID inclusion set of the current recording session.</b></p> <p>See the <b>--pid</b> option.</p>
 <pre>$ lttng track --kernel --pid=1728,3775</pre> <p><b>Example 2. Add the ID of a specific user to the user space virtual user ID inclusion set of a specific recording session.</b></p> <p>See the <b>--vuid</b> and <b>--session</b> options.</p>
 <pre>$ lttng track --userspace --session=my-session --vuid=http</pre> <p><b>Example 3. Add all the possible group IDs to the Linux kernel group ID inclusion set of the current recording session.</b></p> <p>See the <b>--all</b> and <b>--gid</b> options.</p>
 <pre>$ lttng track --kernel --all --gid</pre> <h2>RESOURCES</h2>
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
<p><b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1), <b>lttng-untrack</b>(1), <b>lttng-concepts</b>(7)</p>

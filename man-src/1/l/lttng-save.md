---
title: "lttng-save(1)"
name: "lttng-save"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lttng-save/"
description: "lttng-save – Save LTTng recording session configurations"
---

<p>lttng-save – Save LTTng recording session configurations</p> <h2>SYNOPSIS</h2>
<pre><code>lttng [GENERAL OPTIONS] save [--force] [--output-path=DIR]
      [--all | SESSION]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>lttng save</b> command saves to files the configurations of:</p>
<p>With the <i>SESSION</i> argument</p>
<p>The recording session named <i>SESSION</i>.</p>
<p>Without the <i>SESSION</i> argument</p>
<p>Implicit <b>--all</b> option: <b>all</b> the recording sessions of the connected session daemon for your Unix user, or for all users if your Unix user is <b>root</b>, as listed in the output of <b>lttng list</b> (see <b>lttng-list</b>(1)).</p><p>See the “Session daemon connection” section of <b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1) to learn how a user application connects to a session daemon.</p> <p>See <b>lttng-concepts</b>(7) to learn more about recording sessions.</p>
<p>Use the <b>save</b> command in conjunction with the <b>lttng-load</b>(1) command to save and restore the complete configurations of recording sessions.</p>
<p>The <b>save</b> command does NOT save tracing data, only the recording session parameters, including the channel and recording event rule configurations.</p>
<p>The default output directory path is <b>$LTTNG_HOME/.lttng/sessions</b> (<b>$LTTNG_HOME</b> defaults to <b>$HOME</b>). Override the default output directory path with the <b>--output-path</b> option. Each recording session configuration file is named <i>SNAME</i><b>.lttng</b>, where <i>SNAME</i> is the original recording session name.</p>
<p>By default, the <b>save</b> command does NOT overwrite existing recording session configuration files: the command fails. Allow the <b>save</b> command to overwrite existing recording session configuration files with the <b>--force</b> option.</p>
<p>See the “EXAMPLES” section below for usage examples.</p> <h2>OPTIONS</h2>
<p>See <b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1) for <i>GENERAL OPTIONS</i>.</p>
<p><b>-a</b>, <b>--all</b></p>
<p>Save all the recording session configurations of your Unix user, or of all users if your Unix user is <b>root</b>, as listed in the output of <b>lttng-list</b>(1), instead of the current recording session or the recording session named <i>SESSION</i>.</p>
<p><b>-f</b>, <b>--force</b></p>
<p>Overwrite existing recording session configuration files when saving.</p>
<p><b>-o</b> <i>DIR</i>, <b>--output-path</b>=<i>DIR</i></p>
<p>Save recording session configuration files to the directory <i>DIR</i> instead of <b>$LTTNG_HOME/.lttng/sessions</b> (<b>$LTTNG_HOME</b> defaults to <b>$HOME</b>).</p> <h3>Program information</h3>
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
<p><b>Example 1. Save all the recording session configurations to the default output directory.</b></p>  <pre>$ lttng save</pre> <p><b>Example 2. Save a specific recording session configuration to a specific output directory.</b></p> <p>See the <b>--output-path</b> option.</p>
 <pre>$ lttng save my-session --output-path=/path/to/sessions</pre> <p><b>Example 3. Allow LTTng to overwrite existing recording session configuration files when saving.</b></p> <p>See the <b>--force</b> option.</p>
 <pre>$ lttng save --force</pre> <h2>RESOURCES</h2>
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
<p><b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1), <b>lttng-load</b>(1), <b>lttng-concepts</b>(7)</p>

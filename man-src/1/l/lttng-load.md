---
title: "lttng-load(1)"
name: "lttng-load"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lttng-load/"
description: "lttng-load – Load LTTng recording session configurations"
---

<p>lttng-load – Load LTTng recording session configurations</p> <h2>SYNOPSIS</h2>
<pre><code>lttng [GENERAL OPTIONS] load [--force] [--input-path=PATH]
      [--override-url=URL] [--all | SESSION [--override-name=NAME]]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>lttng load</b> command loads the configurations of one or more recording sessions from files.</p>
<p>See <b>lttng-concepts</b>(7) to learn more about recording sessions.</p>
<p>Use the <b>load</b> command in conjunction with the <b>lttng-save</b>(1) command to save and restore the complete configurations of recording sessions. A recording session configuration includes the enabled channels and recording event rules, the context fields to be recorded, the recording activity, and more.</p>
<p>Once LTTng loads one or more recording session configurations, they appear exactly as they were saved from the user’s point of view.</p>
<p>LTTng searches the following directories, non-recursively, in this order for recording session configuration files:</p>

<p>1.<b>$LTTNG_HOME/.lttng/sessions</b> (<b>$LTTNG_HOME</b> defaults to <b>$HOME</b>)</p>

<p>2.<b>/etc/lttng/sessions</b></p>
<p>Override the input path with the <b>--input-path</b>=<i>PATH</i> option. With this option, LTTng does NOT search the default directories above. <i>PATH</i> can be the path of one of:</p>
<p>A directory</p> <p>With the <i>SESSION</i> argument</p>
<p>LTTng searches for the recording session configuration named <i>SESSION</i> in all the files of the directory <i>PATH</i> and loads it if found.</p>
<p>Without the <i>SESSION</i> argument</p>
<p>The <b>--all</b> option is implicit: LTTng loads all the recording session configurations found in all the files in the directory <i>PATH</i>.</p> <p>A file</p> <p>With the <i>SESSION</i> argument</p>
<p>LTTng searches for the recording session configuration named <i>SESSION</i> in the file <i>PATH</i> and loads it if found.</p>
<p>Without the <i>SESSION</i> argument</p>
<p>The <b>--all</b> option is implicit: LTTng loads all the recording session configurations found in the file <i>PATH</i>.</p> <p>Override the output URL of the loaded recording session configurations with the <b>--override-url</b> option.</p>
<p>With the <i>SESSION</i> argument, override the name of the loaded recording session configuration with the <b>--override-name</b> option.</p>
<p>By default, the <b>load</b> command does NOT overwrite existing recording sessions: the command fails. Allow the <b>load</b> command to overwrite existing recording sessions with the <b>--force</b> option.</p>
<p>See the “EXAMPLES” section below for usage examples.</p> <h2>OPTIONS</h2>
<p>See <b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1) for <i>GENERAL OPTIONS</i>.</p>
<p><b>-a</b>, <b>--all</b></p>
<p>Load all the recording session configurations (default).</p>
<p><b>-f</b>, <b>--force</b></p>
<p>Overwrite existing recording sessions when loading.</p>
<p><b>-i</b> <i>PATH</i>, <b>--input-path</b>=<i>PATH</i></p>
<p>Load recording session configurations from <i>PATH</i>, either a directory or a file, instead of loading them from the default search directories.</p>
<p><b>--override-name</b>=<i>NAME</i></p>
<p>Override the name of the loaded recording session configuration, <i>SESSION</i>, with <i>NAME</i>.</p>
<p><b>--override-url</b>=<i>URL</i></p>
<p>Override the output URL of the loaded recording session configurations with <i>URL</i>.</p><p>This is the equivalent of the <b>--set-url</b> option of <b>lttng-create</b>(1). The validity of the URL override depends on the type of recording session configurations to load. This option applies to <i>all</i> the loaded recording session configurations.</p> <h3>Program information</h3>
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
<p><b>Example 1. Load all the recording session configurations from the default search directories.</b></p>  <pre>$ lttng load</pre> <p><b>Example 2. Load all the recording session configurations from a specific directory.</b></p> <p>See the <b>--input-path</b> option.</p>
 <pre>$ lttng load --input-path=/path/to/sessions</pre> <p><b>Example 3. Load a specific recording session configuration from the default search directories.</b></p>  <pre>$ lttng load my-session</pre> <p><b>Example 4. Allow LTTng to overwrite existing recording sessions when loading.</b></p> <p>See the <b>--force</b> option.</p>
 <pre>$ lttng load --force</pre> <p><b>Example 5. Load a specific recording session configuration from a specific file, overriding its name.</b></p> <p>See the <b>--input-path</b> and <b>--override-name</b> options.</p>
 <pre>$ lttng load my-session --input-path=/path/to/sessions.lttng \
             --override-name=new-test</pre> <h2>RESOURCES</h2>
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
<p><b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1), <b>lttng-save</b>(1), <b>lttng-concepts</b>(7)</p>

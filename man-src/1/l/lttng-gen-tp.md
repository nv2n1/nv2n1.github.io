---

title: "lttng-gen-tp(1)"
name: "lttng-gen-tp"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lttng-gen-tp/"
description: "lttng-gen-tp – Generate LTTng-UST tracepoint provider code"
---

<p>lttng-gen-tp – Generate LTTng-UST tracepoint provider code</p> <h2>SYNOPSIS</h2>
<pre><code>lttng-gen-tp [--verbose] [--output=FILE.c]
             [--output=FILE.h] [--output=FILE.o] TEMPLATE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>lttng-gen-tp</b> tool simplifies the generation of LTTng-UST tracepoint provider files. It takes a simple template file, <i>TEMPLATE</i>, and generates the necessary C code to use the defined tracepoints in your application. See the <i>Template file format</i> section below for more information about the format of <i>TEMPLATE</i>.</p>
<p>Currently, <b>lttng-gen-tp</b> can generate the <b>.h</b>, <b>.c</b>, and <b>.o</b> files associated with your tracepoint provider. The generated <b>.h</b> file can be included directly in your application. You can let <b>lttng-gen-tp</b> generate the <b>.o</b> file or compile the <b>.c</b> file yourself. See <b><a href="/docs/linux/man/3-lttng-ust/">lttng-ust</a></b>(3) for more information about compiling LTTng-UST tracepoint providers.</p>
<p>By default, <b>lttng-gen-tp</b> generates the <b>.h</b>, <b>.c</b>, and <b>.o</b> files, their basename being the basename of <i>TEMPLATE</i>. You can generate one or more specific file types with the <b>--output</b> option, repeated if needed.</p> <h3>Template file format</h3>
<p>The template file, which usually has the <b>.tp</b> extension, contains a list of <b>LTTNG_UST_TRACEPOINT_EVENT()</b> definitions and other optional definition entries, like <b>LTTNG_UST_TRACEPOINT_LOGLEVEL()</b>. See <b><a href="/docs/linux/man/3-lttng-ust/">lttng-ust</a></b>(3) for the complete list of available definitions.</p>
<p>The <b>LTTNG_UST_TRACEPOINT_EVENT()</b> definitions are written as you would write them in an LTTng-UST template provider header file. C comments are supported (<b>/* */</b> and <b>//</b>), as well as lines starting with <b>#</b>.</p>

<p><br/>
<b>Note</b></p><p>The provider name (the first argument of <b>LTTNG_UST_TRACEPOINT_EVENT()</b>) must be the same in all the <b>LTTNG_UST_TRACEPOINT_EVENT()</b> macros of <i>TEMPLATE</i>.</p>
 <p>Here’s an example:</p>
 <pre>LTTNG_UST_TRACEPOINT_EVENT(
    // Tracepoint provider name
    my_provider,
    // Tracepoint/event name
    my_event,
    // Tracepoint arguments (input)
    LTTNG_UST_TP_ARGS(char *, text),
    // Tracepoint/event fields (output)
    LTTNG_UST_TP_FIELDS(
        lttng_ust_field_string(message, text)
    )
)</pre> <h2>OPTIONS</h2>
<p><b>-o</b>, <b>--output</b>=<i>FILE</i></p>
<p>Do not generate default files: generate <i>FILE</i>.</p><p>The extension of <i>FILE</i> determines what is generated, amongst <b>.h</b>, <b>.c</b>, and <b>.o</b>. This option can be used more than one time to generate different file types.</p> <p><b>-v</b>, <b>--verbose</b></p>
<p>Increase verbosity.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show command help.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>CC</b></p>
<p>C compiler to use. Default: <b>cc</b>, then <b>gcc</b> if <b>cc</b> is not found. This option is only relevant when generating the <b>.o</b> file.</p>
<p><b>CFLAGS</b></p>
<p>Flags and options passed directly to the compiler (<b>$CC</b>). This option is only relevant when generating the <b>.o</b> file.</p> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>Success</p>
<p><b>Non-zero</b></p>
<p>Error</p> <h2>BUGS</h2>
<p>If you encounter any issue or usability problem, please report it on the LTTng bug tracker &lt;https://bugs.lttng.org/projects/lttng-ust&gt;.</p> <h2>RESOURCES</h2>
<p>•LTTng project website &lt;http://lttng.org&gt;</p>

<p>•LTTng documentation &lt;http://lttng.org/docs&gt;</p>

<p>•Git repositories &lt;http://git.lttng.org&gt;</p>

<p>•GitHub organization &lt;http://github.com/lttng&gt;</p>

<p>•Continuous integration &lt;http://ci.lttng.org/&gt;</p>

<p>•Mailing list &lt;http://lists.lttng.org&gt; for support and development: <b>lttng-dev@lists.lttng.org</b></p>

<p>•IRC channel &lt;irc://irc.oftc.net/lttng&gt;: <b>#lttng</b> on <b>irc.oftc.net</b></p> <h2>COPYRIGHTS</h2>
<p><b>lttng-gen-tp</b> is part of the LTTng-UST project.</p>
<p><b>lttng-gen-tp</b> is distributed under the GNU General Public License, version 2 &lt;http://www.gnu.org/licenses/old-licenses/gpl-2.0.en.html&gt;. See the <b>COPYING</b> &lt;https://github.com/lttng/lttng-ust/blob/v2.15/COPYING&gt; file for more details.</p> <h2>AUTHOR</h2>
<p><b>lttng-gen-tp</b> was originally written by Yannick Brosseau &lt;mailto:yannick.brosseau@gmail.com&gt;. It is currently maintained by Mathieu Desnoyers &lt;mailto:mathieu.desnoyers@efficios.com&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-lttng-ust/">lttng-ust</a></b>(3)</p>

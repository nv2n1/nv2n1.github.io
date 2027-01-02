---
title: "fcft_init(3)"
name: "fcft_init"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcft_init/"
description: "fcft_init – initialize the library"
---

<p>fcft_init – initialize the library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcft/fcft.h&gt;</code></pre><p>bool fcft_init(</p><pre><code>enum fcft_log_colorize colorize, bool do_syslog, enum fcft_log_class log_level);</code></pre><h2>DESCRIPTION</h2>
<p><b>fcft_init</b>() initializes the fcft library, and must be called before instantiating any fonts.</p>
<p>Since it also initializes logging, you may also want to ensure it is called before any other functions affecting the library state. For example, <b>fcft_set_scaling_filter</b>().</p>
<p><i>colorize</i> is one of:</p>
 <pre>enum fcft_log_colorize {
    FCFT_LOG_COLORIZE_NEVER,
    FCFT_LOG_COLORIZE_ALWAYS,
    FCFT_LOG_COLORIZE_AUTO
};</pre> <p><b>FCFT_LOG_COLORIZE_AUTO</b> enables colors if stderr is a TTY.</p>
<p>if <i>do_syslog</i> is set, fcft will log to syslog, in addition to the regular logging on stderr.</p>
<p>Note that fcft does not call <b>openlog</b>(), even if <i>do_syslog</i> is set. Do this from the calling application. Before, or after calling <b>fcft_init</b>() does not matter, as long as it is done before calling any other fcft API functions.</p>
<p>Finally, <i>log_level</i> configures which types of log messages that will be shown.</p> <pre>enum fcft_log_class {
    FCFT_LOG_CLASS_NONE,
    FCFT_LOG_CLASS_ERROR,
    FCFT_LOG_CLASS_WARNING,
    FCFT_LOG_CLASS_INFO,
    FCFT_LOG_CLASS_DEBUG
};</pre> <p>Note that this is not a bitmask; setting <b>FCFT_LOG_CLASS_INFO</b>, also enables <b>FCFT_LOG_CLASS_WARNING</b> and <b>FCFT_LOG_CLASS_ERROR</b>.</p> <h2>RETURN VALUE</h2>
<p>True if initialization was successful, otherwise false.</p> <h2>SEE ALSO</h2>
<p><b>fcft_fini</b>()</p>

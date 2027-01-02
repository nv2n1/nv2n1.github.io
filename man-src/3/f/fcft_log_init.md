---
title: "fcft_log_init(3)"
name: "fcft_log_init"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcft_log_init/"
description: "fcft_log_init – configure logging in fcft"
---

<p>fcft_log_init – configure logging in fcft</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcft/fcft.h&gt;</code></pre><p>void fcft_log_init(</p><pre><code>enum fcft_log_colorize colorize, bool do_syslog, enum fcft_log_class log_level);</code></pre><h2>DESCRIPTION</h2>
<p>By default, fcft does not log anything; use <b>fcft_log_init</b>() to enable, and configure logging in fcft.</p>
<p><b>fcft_log_init</b>() is typically called early, at program startup.</p>
<p><i>colorize</i> is one of:</p>
 <pre>enum fcft_log_colorize {
    FCFT_LOG_COLORIZE_NEVER,
    FCFT_LOG_COLORIZE_ALWAYS,
    FCFT_LOG_COLORIZE_AUTO
};</pre> <p><b>FCFT_LOG_COLORIZE_AUTO</b> enables colors if stderr is a TTY.</p>
<p>if <i>do_syslog</i> is set, fcft will log to syslog, in addition to the regular logging on stderr.</p>
<p>Note that fcft does not call <b>openlog</b>(), even if <i>do_syslog</i> is set. Do this from the calling application. Before, or after calling <b>fcft_log_init</b>() does not matter, as long as it is done before calling any other fcft API functions.</p>
<p>Finally, <i>log_level</i> configures which types of log messages that will be shown.</p> <pre>enum fcft_log_class {
    FCFT_LOG_CLASS_NONE,
    FCFT_LOG_CLASS_ERROR,
    FCFT_LOG_CLASS_WARNING,
    FCFT_LOG_CLASS_INFO,
    FCFT_LOG_CLASS_DEBUG
};</pre> <p>Note that this is not a bitmask; setting <b>FCFT_LOG_CLASS_INFO</b>, also enables <b>FCFT_LOG_CLASS_WARNING</b> and <b>FCFT_LOG_CLASS_ERROR</b>.</p>

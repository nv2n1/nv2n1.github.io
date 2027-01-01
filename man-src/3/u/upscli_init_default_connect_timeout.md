---
title: "upscli_init_default_connect_timeout(3)"
name: "upscli_init_default_connect_timeout"
section: "3"
letter: "u"
url: "/docs/linux/man/3-upscli_init_default_connect_timeout/"
description: "upscli_init_default_connect_timeout – Initialize upsclient module aspect of default timeout for initial connections."
---

<p>upscli_init_default_connect_timeout – Initialize upsclient module aspect of default timeout for initial connections.</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;upsclient.h&gt;
        int upscli_init_default_connect_timeout(
                const char *cli_secs,
                const char *config_secs,
                const char *default_secs);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>upscli_init_default_connect_timeout()</b> function initializes upsclient module aspect of default connection timeout for <b><a href="/docs/linux/man/3-upscli_connect/">upscli_connect</a></b>(3), which may be important when e.g. <b><a href="/docs/linux/man/8-upsc/">upsc</a></b>(8) scripting or <b><a href="/docs/linux/man/8-upsmon/">upsmon</a></b>(8) configuration refers to unresponsive hosts, or when the host name resolution lags, etc. By default, <b><a href="/docs/linux/man/3-upscli_connect/">upscli_connect</a></b>(3) blocks indefinitely in its attempts to connect (or until the system transport layer interrupts such an attempt).</p>
<p>It populates the value from different sources, mostly C strings which represent a floating-point non-negative number (invalid parsing is logged and may impact the return value), any or all of them may be NULL to skip, and in specific order (last valid hit wins):</p>

<p>•built-in <i>0</i> meaning indefinitely blocking (NUT default for this method over at least 20 years);</p>

<p>•the number from default_secs as a particular NUT or third-party client program’s built-in preferred (low-priority) default;</p>

<p>•the number from NUT_DEFAULT_CONNECT_TIMEOUT environment variable as a site-local preference (generally pre-set in <b><a href="/docs/linux/man/5-nut-conf/">nut.conf</a></b>(5));</p>

<p>•the number from config_secs as a particular NUT or third-party client program’s configuration file default;</p>

<p>•the number from cli_secs as a particular NUT or third-party client program’s setting from command line (highest priority).</p>
<p>Internally, calls <b>upscli_set_default_connect_timeout</b>(3) for most of the string related processing.</p>
<p>The upsclient module tracks if <b>upscli_init_default_connect_timeout()</b> function was called and succeeded, in order to call it once (if never used) from the <b><a href="/docs/linux/man/3-upscli_connect/">upscli_connect</a></b>(3) or <b><a href="/docs/linux/man/3-upscli_init/">upscli_init</a></b>(3) methods. This allows unmodified (legacy) NUT clients to consistently benefit from presence of the NUT_DEFAULT_CONNECT_TIMEOUT environment variable.</p>
<p>This tracking does not preclude programs from explicitly calling the method any amount of times.</p> <h2>RETURN VALUE</h2>
<p>The <b>upscli_init_default_connect_timeout()</b> function returns <i>0</i> on success (either if all strings were NULL so the built-in default is applied, or at least one of those strings that were set was valid and its value got applied), or <i>-1</i> if an error occurs (at least one string was not NULL, and none of the strings was valid).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-upscli_connect/">upscli_connect</a></b>(3), <b>upscli_tryconnect</b>(3), <b>upscli_set_default_connect_timeout</b>(3), <b>upscli_get_default_connect_timeout</b>(3), <b><a href="/docs/linux/man/3-upscli_init/">upscli_init</a></b>(3)</p>

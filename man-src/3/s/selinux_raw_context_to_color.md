---
title: "selinux_raw_context_to_color(3)"
name: "selinux_raw_context_to_color"
section: "3"
letter: "s"
url: "/docs/linux/man/3-selinux_raw_context_to_color/"
description: "selinux_raw_context_to_color – Return RGB color string for an SELinux security context"
---

<p>selinux_raw_context_to_color – Return RGB color string for an SELinux security context</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;</code></pre><p>int selinux_raw_context_to_color(const char *raw,</p><pre><code>char **color_str);</code></pre><h2>DESCRIPTION</h2>
<p><b>selinux_raw_context_to_color</b>() returns a <i>color_str</i> associated to the raw context <i>raw</i> provided that the <b><a href="/docs/linux/man/8-mcstransd/">mcstransd</a></b>(8) daemon is running, the policy is an MLS type policy (MCS or MLS) and there is a color configuration file <b><a href="/docs/linux/man/5-secolor-conf/">secolor.conf</a></b>(5) (see the <b>FILES</b> section).</p>
<p>The <i>color_str</i> string is a space separated list of eight hexadecimal RGB triples, each prefixed by a hash character (#). These represent the user:role:type:range components of the foreground and background colors. An example string is shown in the <b>EXAMPLE</b> section.</p>
<p>The returned <i>color_str</i> string must be freed with <b><a href="/docs/linux/man/3-free/">free</a></b>(3).</p>
<p>If a color has not been configured for a specific user, role, type and/or range component of context <i>raw</i>, then <b>selinux_raw_context_to_color</b>() will select the color returned in <i>color_str</i> in order of precedence as follows:</p>
<p>role, type, range
<br/>
user, type, range
<br/>
user, role, range
<br/>
user, role, type
</p>
<p>If there are no entries in the <b><a href="/docs/linux/man/5-secolor-conf/">secolor.conf</a></b>(5) file for any of the components of context <i>raw</i> (or the file is not present), then the default string returned in <i>color_str</i> is:</p>

<p>----- user ---- ---- role ---- ---- type ---- ---- range ----
<br/>
#000000 #ffffff #000000 #ffffff #000000 #ffffff #000000 #ffffff</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. <br/> On failure, -1 is returned with <i>errno</i> set appropriately.</p> <h2>ERRORS</h2>
<p><b>ENOENT</b> If the <b><a href="/docs/linux/man/8-mcstransd/">mcstransd</a></b>(8) daemon is not running.</p> <h2>FILES</h2>
<p><b>selinux_raw_context_to_color</b>() obtains the translated entry from the active policy <b><a href="/docs/linux/man/5-secolor-conf/">secolor.conf</a></b>(5) file as returned by <b><a href="/docs/linux/man/3-selinux_colors_path/">selinux_colors_path</a></b>(3). The file format is described in <b><a href="/docs/linux/man/5-secolor-conf/">secolor.conf</a></b>(5).</p> <h2>NOTES</h2>
<p>1. The primary use of <b>selinux_raw_context_to_color</b>() is to return a color that corresponds to a range, that can then be used to highlight information at different MLS levels.</p>
<p>2. The <b><a href="/docs/linux/man/8-mcstransd/">mcstransd</a></b>(8) daemon process security level must dominate the <i>raw</i> security level passed to it by the <b>selinux_raw_context_to_color</b>() function. If not, the range color selected will be as defined by the order of precedence.</p> <h2>EXAMPLE</h2>
<p><b>selinux_raw_context_to_color</b>() returns the foreground and background colors of the context string components (user:role:type:range) as RGB triples as follows:</p>

<p> <br/> user : role : type : range <br/> fg bg : fg bg : fg bg : fg bg <br/> #000000 #ffffff #ffffff #000000 #d2b48c #ffa500 #000000 #008000 <br/> black white : white black : tan orange : black green</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/3-selinux_colors_path/">selinux_colors_path</a></b>(3), <b><a href="/docs/linux/man/8-mcstransd/">mcstransd</a></b>(8), <b><a href="/docs/linux/man/5-secolor-conf/">secolor.conf</a></b>(5), <b>selinux_raw_to_trans_context</b>(3), <b>selinux_trans_to_raw_context</b>(3), <b><a href="/docs/linux/man/3-free/">free</a></b>(3)</p>

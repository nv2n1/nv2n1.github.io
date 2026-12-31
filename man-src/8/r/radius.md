---
title: "radius(8)"
name: "radius"
section: "8"
letter: "r"
url: "/docs/linux/man/8-radius/"
description: "radius – nnrpd RADIUS password authenticator"
---

<p>radius – nnrpd RADIUS password authenticator</p> <h2>SYNOPSIS</h2>
<pre><code>radius [-h] [-f config]</code></pre><h2>DESCRIPTION</h2>
<p><b>radius</b> is an <b>nnrpd</b> authenticator, accepting a username and password from <b>nnrpd</b> (given to <b>nnrpd</b> by a reader connection) and attempting to authenticate that username and password against a RADIUS server. See <a href="/docs/linux/man/5-readers-conf/">readers.conf</a>(5) for more information on how to configure an <b>nnrpd</b> authenticator. It is useful for a site that already does user authentication via RADIUS and wants to authenticate news reading connections as well.</p>
<p>By default, <b>radius</b> reads <i>pathetc</i>/inn-radius.conf for configuration information, but a different configuration file can be specified with <b>-f</b>. See <a href="/docs/linux/man/5-inn-radius-conf/">inn-radius.conf</a>(5) for a description of the configuration file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b> <i>config</i></dt> 
<dd>Read <i>config</i> instead of <i>pathetc</i>/inn-radius.conf for configuration information.</dd> 
<dt><b>-h</b></dt> 
<dd>Print out a usage message and exit.</dd>
</dl> <h2>EXAMPLE</h2>
<p>The following <a href="/docs/linux/man/5-readers-conf/">readers.conf</a>(5) fragment tells <b>nnrpd</b> to authenticate all connections using this authenticator:</p>

<pre>    auth radius {
        auth: radius
        default: &lt;FAIL&gt;
        default-domain: example.com
    }
</pre>
<p>&quot;@example.com&quot; will be appended to the user-supplied identity, and if RADIUS authentication fails, the user will be assigned an identity of &quot;&lt;FAIL&gt;@example.com&quot;.</p> <h2>BUGS</h2>
<p>It has been reported that this authenticator doesn't work with Ascend RADIUS servers, but does work with Cistron RADIUS servers. It's also believed to work with Livingston's RADIUS server. Contributions to make it work better with different types of RADIUS servers would be gratefully accepted.</p>
<p>This code has not been audited against the RADIUS protocol and may not implement it correctly.</p> <h2>HISTORY</h2>
<p>The RADIUS authenticator was originally written by Aidan Cully. This documentation was written by Russ Allbery &lt;eagle@eyrie.org&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-inn-radius-conf/">inn-radius.conf</a>(5), <a href="/docs/linux/man/8-nnrpd/">nnrpd</a>(8), <a href="/docs/linux/man/5-readers-conf/">readers.conf</a>(5).</p>

---
title: "cupsctl(8)"
name: "cupsctl"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cupsctl/"
description: "cupsctl – configure cupsd.conf options"
---

<p>cupsctl – configure cupsd.conf options</p> <h2>SYNOPSIS</h2>
<pre><code>cupsctl [ -h server[:port] ] [
    -E ] [ -U username ] [
    --[no-]debug-logging ] [
    --[no-]remote-admin ] [
    --[no-]remote-any ] [
    --[no-]share-printers ] [
    --[no-]user-cancel-any ] [ name=value ]</code></pre><h2>DESCRIPTION</h2>
<p><b>cupsctl</b> updates or queries the <i>cupsd.conf</i> file for a server. When no changes are requested, the current configuration values are written to the standard output in the format &quot;name=value&quot;, one per line.</p> <h2>OPTIONS</h2>
<p>The following options are recognized:</p>
<dl> 
<dt><b>-E</b></dt> 
<dd>Enables encryption on the connection to the scheduler.</dd> 
<dt><b>-U </b><i>username</i></dt> 
<dd>Specifies an alternate username to use when authenticating with the scheduler.</dd> 
<dt><b>-h </b><i>server</i>[<b>:</b><i>port</i>]</dt> 
<dd>Specifies the server address. Note: This option must occur before all others.</dd> 
<dt><b>--</b>[<b>no-</b>]<b>debug-logging</b></dt> 
<dd>Enables (disables) debug logging to the <i>error_log</i> file.</dd> 
<dt><b>--</b>[<b>no-</b>]<b>remote-admin</b></dt> 
<dd>Enables (disables) remote administration.</dd> 
<dt><b>--</b>[<b>no-</b>]<b>remote-any</b></dt> 
<dd>Enables (disables) printing from any address, e.g., the Internet.</dd> 
<dt><b>--</b>[<b>no-</b>]<b>share-printers</b></dt> 
<dd>Enables (disables) sharing of local printers with other computers.</dd> 
<dt><b>--</b>[<b>no-</b>]<b>user-cancel-any</b></dt> 
<dd>Allows (prevents) users to cancel jobs owned by others.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Display the current settings:</p>
<pre>    cupsctl
</pre>
<p>Enable debug logging:</p>
<pre>    cupsctl --debug-logging
</pre>
<p>Get the current debug logging state:</p>
<pre>    cupsctl | grep '^_debug_logging' | awk -F= '{print $2}'
</pre>
<p>Disable printer sharing:</p>
<pre>    cupsctl --no-share-printers</pre> <h2>KNOWN ISSUES</h2>
<p>You cannot set the Listen or Port directives using <b>cupsctl</b>.</p> <h2>SEE ALSO</h2>
<p><b>cupsd.conf</b>(5), <b><a href="/docs/linux/man/8-cupsd/">cupsd</a></b>(8), <br/> CUPS Online Help (http://localhost:631/help)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020-2024 by OpenPrinting.</p>

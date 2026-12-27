---
title: "brlapi_connectionsettings_t(3)"
name: "brlapi_connectionsettings_t"
section: "3"
letter: "b"
url: "/docs/linux/man/3-brlapi_connectionsettings_t/"
description: "brlapi_connectionSettings_t – Settings structure for BrlAPI connection."
---

<p>brlapi_connectionSettings_t – Settings structure for <i>BrlAPI</i> connection.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;brlapi.h&gt;</code></pre><h3>Data Fields</h3><p>const char * auth const char * host</p><h2>Detailed Description</h2>
<p>This structure holds every parameter needed to connect to <i>BrlAPI:</i> which file the authorization key can be found in and which computer to connect to.</p>

<p><b>Examples:</b></p> 

<pre>brlapi_connectionSettings_t settings;
settings.auth=&quot;/etc/brlapi.key&quot;;
settings.host=&quot;foo&quot;;
</pre> <p><i>libbrlapi</i> will read authorization key from file /etc/brlapi.key and connect to the machine called &quot;foo&quot;, on the default TCP port.</p>

<pre>settings.host=&quot;10.1.0.2&quot;;</pre>
<p>lets directly enter an IP address instead of a machine name.</p>

<pre>settings.host=&quot;:1&quot;;</pre>
<p>lets <i>libbrlapi</i> connect to the local computer, on port BRLAPI_SOCKETPORTNUM+1</p>

<p><b>See also</b></p>
<p><b>brlapi_openConnection()</b></p> <h2>Field Documentation</h2> <h3>const char* brlapi_connectionSettings_t::auth</h3>
<p>For security reasons, <i>libbrlapi</i> has to get authorized to connect to the <i>BrlAPI</i> server. This can be done via a secret key, for instance. This is the path to the file which holds it; it will hence have to be readable by the application.</p>

<p>Setting NULL defaults it to local installation setup or to the content of the BRLAPI_AUTH environment variable, if it exists.</p> <h3>const char* brlapi_connectionSettings_t::host</h3>
<p>This tells where the <i>BrlAPI</i> server resides: it might be listening on another computer, on any TCP port. It should look like &quot;foo:1&quot;, which means TCP port number BRLAPI_SOCKETPORTNUM+1 on computer called &quot;foo&quot;.</p>
<p><b>Note</b></p>
<p>Please check that resolving this name works before complaining</p>
<p>Settings NULL defaults it to localhost, using the local installation's default TCP port, or to the content of the BRLAPI_HOST environment variable, if it exists.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for BrlAPI from the source code.</p>

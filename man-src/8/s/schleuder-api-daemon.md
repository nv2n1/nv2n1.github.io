---
title: "schleuder-api-daemon(8)"
name: "schleuder-api-daemon"
section: "8"
letter: "s"
url: "/docs/linux/man/8-schleuder-api-daemon/"
description: "schleuder-api-daemon – provides the API of schleuder(8)"
---

<p><b>schleuder-api-daemon</b> - provides the API of schleuder(8)</p> <h2>SYNOPSIS</h2>
<pre><code>schleuder-api-daemon</code></pre><h2>DESCRIPTION</h2>
<p>schleuder-api-daemon provides the HTTP-API of <b>schleuder(8)</b> to clients.</p> <h2>ENVIRONMENT</h2> <h3>Configuration</h3>
<p><b>schleuder-api-daemon</b> reads configuration out of the <b>api</b> section of <b>schleuder</b>´s configuration. Please see <b>schleuder</b>(8) for details about the configuration file.</p>
<p>The available options are:</p>
<dl> 
<dt><b>host</b></dt> 
<dd>The hostname/IP to listen at.</dd> 
<dt><b>port</b></dt> 
<dd>The port to listen at. Default: 4443.</dd> 
<dt><b>tls_cert_file</b></dt> 
<dd>Path to the file that contains the TLS-certificate to use. You can generate a new one with <b>schleuder cert generate</b>.</dd> 
<dt><b>tls_key_file</b></dt> 
<dd>Path to the file that contains the TLS-key to use.</dd> 
<dt><b>valid_api_keys</b></dt> 
<dd>List of api_keys to allow access to the API.</dd>
</dl> <h3>Clients</h3>
<p>Available clients using the API are <b>schleuder-cli</b>(8) and <b>schleuder-web</b>. URLs to their websites are listed below (<i>SEE ALSO</i>).</p> <h2>BUGS</h2>
<p>Known bugs are listed on the Schleuder bugtracker at <i>https://0xacab.org/schleuder/schleuder</i></p> <h2>SEE ALSO</h2>
<p><b>schleuder</b>(8), <b>schleuder-cli</b>(8)</p>
<dl> 
<dt>Website of <b>schleuder</b></dt> 
<dd><i>https://schleuder.org/</i></dd> 
<dt>More extensive documentation for <b>schleuder</b></dt> 
<dd><i>https://schleuder.org/docs/</i></dd> 
<dt><b>schleuder-cli</b>, the command line interface for list-management</dt> 
<dd><i>https://0xacab.org/schleuder/schleuder-cli/</i></dd> 
<dt><b>schleuder-web</b>, the web interface for list-management</dt> 
<dd><i>https://0xacab.org/schleuder/schleuder-web/</i>  </dd>
</dl>

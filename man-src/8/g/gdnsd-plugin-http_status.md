---
title: "gdnsd-plugin-http_status(8)"
name: "gdnsd-plugin-http_status"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gdnsd-plugin-http_status/"
description: "gdnsd-plugin-http_status – gdnsd HTTP monitoring plugin"
---

<p>gdnsd-plugin-http_status – gdnsd HTTP monitoring plugin</p> <h2>SYNOPSIS</h2>
<p>Example http_status service_types config:</p><pre><code>  service_types =&gt; {
    webcheck =&gt; {
      plugin =&gt; http_status,
      port =&gt; 8080,             # default 80
      url_path =&gt; /checkme      # default '/'
      vhost =&gt; www.example.com  # default none
      ok_codes =&gt; [ 200, 301 ], # default [ 200 ]
      up_thresh =&gt; 20,
      ok_thresh =&gt; 10,
      down_thresh =&gt; 10,
      interval =&gt; 10,
      timeout =&gt; 3,
    }
  }</code></pre><h2>DESCRIPTION</h2>
<p><b>gdnsd-plugin-http_status</b> is a monitoring plugin that checks basic HTTP service.</p> <h2>PARAMETERS</h2>
<dl> 
<dt>port</dt> 
<dd>The numeric port number to connect on, default 80.</dd> 
<dt>url_path</dt> 
<dd>The string URL to GET from the remote service, default &quot;/&quot;</dd> 
<dt>vhost</dt> 
<dd>The string hostname to supply as a &quot;Host:&quot; header with the request. No default. If unspecified, no &quot;Host:&quot; header is sent at all.</dd> 
<dt>ok_codes</dt> 
<dd>An array of integer HTTP status codes which are acceptable as positive responses. The default is &quot;[ 200 ]&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gdnsd.config</b>(5), <b>gdnsd.zonefile</b>(5), <b>gdnsd</b>(8)</p>
<p>The gdnsd manual.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2014 Brandon L Black &lt;blblack@gmail.com&gt;</p>
<p>This file is part of gdnsd.</p>
<p>gdnsd is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>gdnsd is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with gdnsd. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>

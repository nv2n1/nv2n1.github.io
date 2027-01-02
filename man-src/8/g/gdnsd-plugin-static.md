---
title: "gdnsd-plugin-static(8)"
name: "gdnsd-plugin-static"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gdnsd-plugin-static/"
description: "gdnsd-plugin-static – gdnsd static plugin"
---

<p>gdnsd-plugin-static – gdnsd static plugin</p> <h2>SYNOPSIS</h2>
<p>Example static resources config for resolution:</p><pre><code>  plugins =&gt; {
    static =&gt; {
      foo =&gt; 192.0.2.1
      bar =&gt; 2001:db8::1
      baz =&gt; something.example.org.
    }
  }</code></pre><p>Example static service_types config for monitoring:</p><pre><code>  service_types =&gt; {
    my_static_mon =&gt; {
      plugin =&gt; static,
      ttl =&gt; 123,
      state =&gt; UP,
      # ... other generic service_type params (ignored)
    }
  }</code></pre><p>Zonefile RRs using static plugin resolution, in zone example.com:</p><pre><code>  foo 300 DYNA static!foo
  bar 300 DYNC static!bar
  baz 300 DYNC static!baz</code></pre><h2>DESCRIPTION</h2>
<p><b>gdnsd-plugin-static</b> is a combined monitoring and resolution plugin that returns static data. It is generally useless in real scenarios, and mostly serves only as an example/test plugin.</p>
<p>For resolution, the configuration is a simple key/value hash where the keys are resource names and the values can be a single IP address (v4 or v6) or a domainname. The domainname form can only be used with &quot;DYNC&quot;, while the address form can be used with either &quot;DYNA&quot; or &quot;DYNC&quot;.</p>
<p>For monitoring configuration as a service_type, the only two useful parameters are &quot;ttl&quot; and &quot;state&quot;, which set a fixed TTL and state for this static monitor result. The other standard monitoring parameters (e.g. interval, timeout) are ignored, as static sets its states once at startup and never runs again.</p> <h2>SEE ALSO</h2>
<p><b>gdnsd.config</b>(5), <b>gdnsd.zonefile</b>(5), <b>gdnsd</b>(8)</p>
<p>The gdnsd manual.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2014 Brandon L Black &lt;blblack@gmail.com&gt;</p>
<p>This file is part of gdnsd.</p>
<p>gdnsd is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>gdnsd is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with gdnsd. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>

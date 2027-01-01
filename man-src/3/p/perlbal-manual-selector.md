---
title: "Perlbal::Manual::Selector(3)"
name: "perlbal-manual-selector"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlbal-manual-selector/"
description: "Perlbal::Manual::Selector – Configuring Perlbal as a virtual service that maps onto other services"
---

<p>Perlbal::Manual::Selector – Configuring Perlbal as a virtual service that maps onto other services</p> <h3>VERSION</h3>
<p>Perlbal 1.78.</p> <h3>DESCRIPTION</h3>
<p>How to configure a Perlbal &quot;selector&quot; service.</p> <h3>READ ME FIRST</h3>
<p>Please read Perlbal::Manual::Configuration first for a better explanation on how to configure Perlbal. This document will make much more sense after reading that.</p> <h3>Configuring Perlbal as a Selector</h3>
<p>The &quot;selector&quot; role allows you to create a service that selects to which other service a request should be sent to.</p>
<p>Here's an example of how to do that with the help of Perlbal::Plugin::VHosts:</p>

<pre>    LOAD vhosts
    CREATE SERVICE selector_service
      SET listen         = 0.0.0.0:80
      SET role           = selector
      SET plugins        = vhosts
      VHOST *.site1.com  = service1
      VHOST *.site2.com  = service2
    ENABLE selector_service
</pre>
<p>In this case, requests to both &quot;site1&quot; and &quot;site2&quot; are received by &quot;selector_service&quot;, which then sends requests for &quot;site1&quot; to &quot;service1&quot; and requests for &quot;site2&quot; to &quot;service2&quot;.</p>
<p>Depending on your needs, you may want to use an existing plugin (e.g., Perlbal::Plugin::Vhosts, Perlbal::Plugin::VPaths) or create your own (see &quot;selector&quot; under Perlbal::Manual::Plugins).</p> <h3>SEE ALSO</h3>
<p>Perlbal::Manual::Configuration, Perlbal::Manual::Management, Perlbal::Manual::Plugins, Perlbal::Plugin::Vhosts, Perlbal::Plugin::VPaths.</p>

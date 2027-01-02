---
title: "org.nvmexpress.stac.debug(5)"
name: "org-nvmexpress-stac-debug"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-nvmexpress-stac-debug/"
description: "org.nvmexpress.stac.debug – DBus interface"
---

<p>org.nvmexpress.stac.debug – DBus interface</p> <h2>METHODS</h2>
<pre>process_info    (OUT s info_json);
controller_info (IN  s transport,
                 IN  s traddr,
                 IN  s trsvcid,
                 IN  s subsysnqn,
                 IN  s host_traddr,
                 IN  s host_iface,
                 IN  s host_nqn,
                 OUT s info_json);</pre> <h2>PROPERTIES</h2> <pre>tron       readwrite  b
log_level  readable   s</pre>  <h2>METHOD DETAILS</h2> <h3>The process_info() method</h3> <pre>process_info (OUT s info_json);</pre> <p>OUT s <i>info_json</i>:</p>  <h3>The controller_info() method</h3> <pre>controller_info (IN  s transport,
                 IN  s traddr,
                 IN  s trsvcid,
                 IN  s subsysnqn,
                 IN  s host_traddr,
                 IN  s host_iface,
                 IN  s host_nqn,
                 OUT s info_json);</pre> <p>IN s <i>transport</i>:</p>  <p>IN s <i>traddr</i>:</p>  <p>IN s <i>trsvcid</i>:</p>  <p>IN s <i>subsysnqn</i>:</p>  <p>IN s <i>host_traddr</i>:</p>  <p>IN s <i>host_iface</i>:</p>  <p>IN s <i>host_nqn</i>:</p>  <p>OUT s <i>info_json</i>:</p>  <h2>PROPERTY DETAILS</h2> <h3>The tron&quot; property&quot;</h3> <pre>tron  readwrite  b</pre> <h3>The log_level&quot; property&quot;</h3> <pre>log_level  readable   s</pre>

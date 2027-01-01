---
title: "pcp_pool_status(1)"
name: "pcp_pool_status"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp_pool_status/"
description: "pcp_pool_status – displays the parameter values as defined in pgpool.conf"
---

<p>pcp_pool_status – displays the parameter values as defined in pgpool.conf</p> <h2>SYNOPSIS</h2>
<pre><code>pcp_pool_status [options...]</code></pre><h2>DESCRIPTION</h2>
<p><b>pcp_pool_status</b> displays the parameter values as defined in pgpool.conf.</p> <h2>OPTIONS</h2>
<p>See <b>pcp_common_options</b>(1).</p> <h2>EXAMPLE</h2>
<p>Here is an example output:</p>
 <pre>    $ pcp_pool_status -h localhost -U postgres
    name : listen_addresses
    value: localhost
    desc : host name(s) or IP address(es) to listen to
    name : port
    value: 9999
    desc : pgpool accepting port number
    name : socket_dir
    value: /tmp
    desc : pgpool socket directory
    name : pcp_port
    value: 9898
    desc : PCP port # to bind
   </pre>

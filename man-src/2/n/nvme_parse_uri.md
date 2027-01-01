---
title: "nvme_parse_uri(2)"
name: "nvme_parse_uri"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_parse_uri/"
description: "nvme_parse_uri – Parse the URI string"
---

<p>nvme_parse_uri – Parse the URI string</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_fabrics_uri * nvme_parse_uri (const char *str );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>str</dt> 
<dd>URI string</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Parse the URI string as defined in the NVM Express Boot Specification. Supported URI elements looks as follows:</p>
<p>nvme+tcp://user<i>host</i>:port/subsys_nqn/nid?query=val#fragment</p> <h2>RETURN</h2>
<p><i>nvme_fabrics_uri</i> structure on success; NULL on failure with errno set.</p>

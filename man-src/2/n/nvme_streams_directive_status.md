---
title: "nvme_streams_directive_status(2)"
name: "nvme_streams_directive_status"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_streams_directive_status/"
description: "struct nvme_streams_directive_status – Streams Directive – Get Status Data Structure"
---

<p>struct nvme_streams_directive_status – Streams Directive - Get Status Data Structure</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_streams_directive_status {
__le16 osc;
__le16 sid[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>osc</dt> 
<dd>Open Stream Count</dd> 
<dt>sid</dt> 
<dd>Stream Identifier</dd>
</dl>

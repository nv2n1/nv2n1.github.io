---
title: "nbft_heap_obj(2)"
name: "nbft_heap_obj"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nbft_heap_obj/"
description: "struct nbft_heap_obj – NBFT Header Driver Signature"
---

<p>struct nbft_heap_obj – NBFT Header Driver Signature</p> <h2>SYNOPSIS</h2>
<pre><code>struct nbft_heap_obj {
__le32 offset;
__le16 length;
};</code></pre><h2>Members</h2>
<dl> 
<dt>offset</dt> 
<dd>Offset in bytes of the heap object, if any, from byte offset 0h of the NBFT Table Header.</dd> 
<dt>length</dt> 
<dd>Length in bytes of the heap object, if any.</dd>
</dl>

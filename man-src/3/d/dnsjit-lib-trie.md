---
title: "dnsjit.lib.trie(3)"
name: "dnsjit-lib-trie"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-lib-trie/"
description: "dnsjit.lib.trie – Prefix-tree data structure which addresses values by strings or byte arrays"
---

<p>dnsjit.lib.trie – Prefix-tree data structure which addresses values by strings or byte arrays</p> <h2>SYNOPSIS</h2>
<h3>Binary-key trie with integer values</h3><p>local trie = require("dnsjit.lib.trie").new("uint64_t", true, 4) -- assume we have a bunch of dnsjit.core.object.ip packets to process for _, pkt in pairs(pkts) do local node = trie:get_ins(pkt.src) local value = node:get() -- new nodes' values are initialized to 0 node:set(value + 1) end -- iterate over unique IPs and print number of packets received from each local iter = trie:iter() local node = iter:node() local p = require("dnsjit.lib.ip") while node ~= nil do local ip_bytes = node:key() local npkts = tonumber(node:get()) print(ip.tostring(ip_bytes).." sent "..npkts.." packets") iter:next() node = iter:node() end</p><h3>String-key trie with cdata values</h3><pre><code>local trie = require("dnsjit.lib.trie").new("core_object_t*")
local obj1 -- assume this contains cdata of type core_object_t*
local node = trie:get_ins("obj1")
node:set(obj1)
node = trie:get_try("obj1")
assert(node:get() == obj1)</code></pre><h2>DESCRIPTION</h2>
<p>Prefix-tree data structure that stores values indexed by strings or byte arrays, such as IP addresses. Values of size up to sizeof(size_t) can be stored directly, otherwise a pointer must be used.</p> <h3>Functions</h3>
<dl> 
<dt><b>Trie.new</b>(ctype, binary, keylen)</dt> 
<dd>Create a new Trie that stores <i>ctype</i> values as data. By default, keys are handled as strings. To use trie with byte arrays, set <i>binary</i> to true. Optionally, <i>keylen</i> may be specified as a default keylen for binary keys. For string keys, their string length is used by default.</dd> 
<dt><b>Trie:log</b>()</dt> 
<dd>Return the Log object to control logging of this instance or module.</dd> 
<dt><b>Trie:clear</b>()</dt> 
<dd>Clear the trie instance (make it empty).</dd> 
<dt><b>Trie:weight</b>()</dt> 
<dd>Return the number of keys in the trie.</dd> 
<dt><b>Trie:get_try</b>(key, keylen)</dt> 
<dd>Search the trie and return nil of failure.</dd> 
<dt><b>Trie:get_ins</b>(key, keylen)</dt> 
<dd>Search the trie and insert an empty node (with value set to 0) on failure.</dd> 
<dt><b>Trie:get_first</b>()</dt> 
<dd>Return the first node (minimum).</dd> 
<dt><b>Trie:iter</b>()</dt> 
<dd>Return a trie iterator. It is only valid as long as the key-set remains unchanged.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dnsjit.lib.trie.node</b>(3),<b>dnsjit.lib.trie.iter</b>(3)</p> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>

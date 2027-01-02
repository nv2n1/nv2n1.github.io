---
title: "dnsjit.lib.trie.iter(3)"
name: "dnsjit-lib-trie-iter"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-lib-trie-iter/"
description: "dnsjit.lib.trie.iter – Iterator of the trie."
---

<p>dnsjit.lib.trie.iter – Iterator of the trie.</p> <h2>SYNOPSIS</h2>
<h3>Iterate over all trie's key-value pairs</h3><p>local trie = require("dnsjit.lib.trie").new("uint64_t") local iter = trie:iter() local node = iter:node() while node ~= nil do local key = node:key() local value = tonumber(node:get()) print(key..": "..value) iter:next() node = iter:node() end</p><h2>DESCRIPTION</h2>
<p>Beware that iterator is only valid as long as the trie's key-set remains unchanged.</p> <h3>Functions</h3>
<dl> 
<dt><b>TrieIter.new</b>(trie)</dt> 
<dd>Create a new iterator pointing to the first element (if any).</dd> 
<dt><b>TrieIter:log</b>()</dt> 
<dd>Return the Log object to control logging of this instance or module.</dd> 
<dt><b>TrieIter:node</b>()</dt> 
<dd>Return the node pointer to by the iterator. Returns nil when iterator has gone past the last element.</dd> 
<dt><b>TrieIter:next</b>()</dt> 
<dd>Advance the iterator to the next element. <p>Iteration is in ascending lexicographical order. Empty string would be considered as the very first.</p> <p>You may not use this function if the trie's key-set has been modified during the lifetime of the iterator (modifying only values is OK).</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dnsjit.lib.trie</b>(3),<b>dnsjit.lib.trie.node</b>(3)</p> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>

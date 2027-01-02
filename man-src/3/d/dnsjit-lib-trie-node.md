---
title: "dnsjit.lib.trie.node(3)"
name: "dnsjit-lib-trie-node"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-lib-trie-node/"
description: "dnsjit.lib.trie.node – Node of trie, which contains the value and key."
---

<p>dnsjit.lib.trie.node – Node of trie, which contains the value and key.</p> <h2>SYNOPSIS</h2>
<h3>Set a node's value.</h3><pre><code>node:set(42)</code></pre><h3>Get a node's key and value.</h3><pre><code>local key = node:key()
local val = node:get()</code></pre><h2>DESCRIPTION</h2> <h3>Functions</h3>
<dl> 
<dt><b>TrieNode.new</b>(trie, val, key, keylen)</dt> 
<dd>Create a new node object.</dd> 
<dt><b>TrieNode:key</b>()</dt> 
<dd>Return key and keylen of this node. Key is string or byte array if the trie's <i>binary</i> setting is set to true.</dd> 
<dt><b>TrieNode:log</b>()</dt> 
<dd>Return the Log object to control logging of this instance or module.</dd> 
<dt><b>TrieNode:get</b>()</dt> 
<dd>Get the value of this node.</dd> 
<dt><b>TrieNode:set</b>(value)</dt> 
<dd>Set the value of this node.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dnsjit.lib.trie</b>(3)</p> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>

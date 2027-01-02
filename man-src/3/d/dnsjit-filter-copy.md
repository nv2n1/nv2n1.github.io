---
title: "dnsjit.filter.copy(3)"
name: "dnsjit-filter-copy"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-filter-copy/"
description: "dnsjit.filter.copy – Creates a copy of an object chain with selected object types."
---

<p>dnsjit.filter.copy – Creates a copy of an object chain with selected object types.</p> <h2>SYNOPSIS</h2>
<pre><code>local copy = require("dnsjit.filter.copy").new()
local object = require("dnsjit.core.objects")
copy:obj_type(object.PAYLOAD)
copy:obj_type(object.IP6)
channel:receiver(copy)</code></pre><h2>DESCRIPTION</h2>
<p>Filter to create a copy of the object chain with selected object types. The user is responsible for manually freeing the created object chain.</p> <h3>Functions</h3>
<dl> 
<dt><b>Copy.new</b>()</dt> 
<dd>Create a new Copy filter.</dd> 
<dt><b>Copy:log</b>()</dt> 
<dd>Return the Log object to control logging of this instance or module.</dd> 
<dt><b>Copy:obj_type</b>(obj_type)</dt> 
<dd>Set the object type to be copied. Can be called multiple times to copy multiple object types from the object chain.</dd> 
<dt><b>Copy:receive</b>()</dt> 
<dd>Return the C functions and context for receiving objects.</dd> 
<dt><b>Copy:receiver</b>(o)</dt> 
<dd>Set the receiver to pass objects to.</dd>
</dl> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>

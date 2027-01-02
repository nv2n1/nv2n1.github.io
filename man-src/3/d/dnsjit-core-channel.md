---
title: "dnsjit.core.channel(3)"
name: "dnsjit-core-channel"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-core-channel/"
description: "dnsjit.core.channel – Send data to another thread"
---

<p>dnsjit.core.channel – Send data to another thread</p> <h2>SYNOPSIS</h2>
<pre><code>local chan = require("dnsjit.core.channel").new()
local thr = require("dnsjit.core.thread").new()
thr:start(function(thr)
local chan = thr:pop()
local obj = chan:get()
...
end)
thr:push(chan)
chan:put(...)
chan:close()
thr:stop()</code></pre><h2>DESCRIPTION</h2>
<p>A channel can be used to send data to another thread, this is done by putting a pointer to the data into a wait-free and lock-free ring buffer (concurrency kit). The channel uses the single producer, single consumer model (SPSC) so there can only be one writer and one reader.</p> <h3>Attributes</h3>
<dl> 
<dt>int closed</dt> 
<dd>Is 1 if the channel has been closed.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt><b>Channel.new</b>(capacity)</dt> 
<dd>Create a new Channel, use the optional <i>capacity</i> to specify the capacity of the channel (buffer). Capacity must be a power-of-two greater than or equal to 4. Default capacity is 2048.</dd> 
<dt><b>Channel:log</b>()</dt> 
<dd>Return the Log object to control logging of this instance or module.</dd> 
<dt><b>Channel:share</b>()</dt> 
<dd>Return information to use when sharing this object between threads.</dd> 
<dt><b>Channel:put</b>(obj)</dt> 
<dd>Put an object into the channel, if the channel is full then it will stall and wait until space becomes available. Object may be nil.</dd> 
<dt><b>Channel:put</b>(obj)</dt> 
<dd>Try and put an object into the channel. Returns 0 on success.</dd> 
<dt><b>Channel:get</b>()</dt> 
<dd>Get an object from the channel, if the channel is empty it will wait until an object is available. Returns nil if the channel is closed or if a nil object was explicitly put into the channel.</dd> 
<dt><b>Channel:try_get</b>()</dt> 
<dd>Try and get an object from the channel. Returns nil if there was no objects to get.</dd> 
<dt><b>Channel:size</b>()</dt> 
<dd>Return number of enqueued objects.</dd> 
<dt><b>Channel:full</b>()</dt> 
<dd>Returns true when channel is full.</dd> 
<dt><b>Channel:close</b>()</dt> 
<dd>Close the channel.</dd> 
<dt><b>Channel:receive</b>()</dt> 
<dd>Return the C functions and context for receiving objects.</dd> 
<dt><b>Channel:receiver</b>(o)</dt> 
<dd>Set the receiver to pass objects to. NOTE; The channel keeps no reference of the receiver, it needs to live as long as the channel does.</dd> 
<dt><b>Channel:run</b>()</dt> 
<dd>Retrieve all objects from the channel and send it to the receiver.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dnsjit.core.thread</b>(3)</p> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>

---
title: "dnsjit.core.compat(3)"
name: "dnsjit-core-compat"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-core-compat/"
description: "dnsjit.core.compat – Cross platform compatibility support"
---

<p>dnsjit.core.compat – Cross platform compatibility support</p> <h2>SYNOPSIS</h2>
<pre><code>require("dnsjit.core.compat_h")</code></pre><h2>DESCRIPTION</h2>
<p>This module defines various system structures so they can be exposed into Lua but not really used. The size is generated at compile time to match that of the structures on the platform.</p> <h3>Structures</h3>
<dl> 
<dt>pthread_t</dt> 
 
<dt>pthread_cond_t</dt> 
 
<dt>pthread_mutex_t</dt> 
 
<dt>struct sockaddr_storage</dt> 
 
<dt>ck_ring_t</dt> 
 
<dt>ck_ring_buffer_t</dt> 

</dl> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>

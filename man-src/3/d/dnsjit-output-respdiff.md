---
title: "dnsjit.output.respdiff(3)"
name: "dnsjit-output-respdiff"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-output-respdiff/"
description: "dnsjit.output.respdiff – Output to respdiff LMDB"
---

<p>dnsjit.output.respdiff – Output to respdiff LMDB</p> <h2>SYNOPSIS</h2>
<pre><code>local output = require("dnsjit.output.respdiff").new("/path/to/lmdb")</code></pre><h2>DESCRIPTION</h2>
<p>Output to an LMDB database (format 2018-05-21) that can be used by respdiff to compare the responses found in the input data with the responses received. The receive function expects to get a chain of 2 or 3 <i>core.object.payload</i>. For a completed query; The top of the chain is the query, after it the original response and then the received response. For a timed out query; The top of the chain is the query, after it the original response.</p> <h3>Functions</h3>
<dl> 
<dt><b>Respdiff.new</b>(path, origname, recvname, mapsize)</dt> 
<dd>Create a new Respdiff output and created the LMDB database in the directory <i>path</i>. The <i>origname</i> and <i>recvname</i> are used to populate the meta table, these names should be the same as what is configured in <i>respdiff.cfg</i>. Optional <i>mapsize</i> can be given to increase the database size beyond the default size of 10MB.</dd> 
<dt><b>Respdiff:log</b>()</dt> 
<dd>Return the Log object to control logging of this instance or module.</dd> 
<dt><b>Respdiff:receive</b>()</dt> 
<dd>Return the C functions and context for receiving objects.</dd> 
<dt><b>Respdiff:commit</b>(start_time, end_time)</dt> 
<dd>Commit the LMDB transactions, can not store any more objects after this call. The given <i>start_time</i> and <i>end_time</i> are used to fill the meta table.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>respdiff</b> https://gitlab.nic.cz/knot/respdiff</p> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>

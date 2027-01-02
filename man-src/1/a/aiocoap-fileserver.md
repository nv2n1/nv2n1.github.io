---
title: "aiocoap-fileserver(1)"
name: "aiocoap-fileserver"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aiocoap-fileserver/"
description: "aiocoap-fileserver – File server for CoAP"
---

<p>aiocoap-fileserver – File server for CoAP</p>
<p>A simple file server that serves the contents of a given directory in a read-only fashion via CoAP. It provides directory listings, and guesses the media type of files it serves.</p>
<p>It follows the conventions set out for the kitchen-sink fileserver &lt;https://www.ietf.org/archive/id/draft-amsuess-core-coap-kitchensink-06.html#name-coap-file-service&gt;, optionally with write support, with some caveats:</p> <ul> <li>There are some time-of-check / time-of-use race conditions around the handling of ETags, which could probably only be resolved if heavy file system locking were used. Some of these races are a consequence of this server implementing atomic writes through renames. <p>As long as no other processes access the working area, and aiocoap is run single threaded, the races should not be visible to CoAP users.</p> </li> <li>ETags are constructed based on information in the file's (or directory's) <i>stat</i> output -- this avoids reaing the whole file on overwrites etc. <p>This means that forcing the MTime to stay constant across a change would confuse clients.</p> </li> <li>While GET requests on files are served block by block (reading only what is being requested), PUT operations are spooled in memory rather than on the file system.</li> <li>Directory creation and deletion is not supported at the moment.</li>
</ul> 
<pre>usage: aiocoap-fileserver [-h] [--version] [-v] [--register [RD-URI]]
                          [--etag-length LENGTH] [--write] [--bind BIND]
                          [--credentials CREDENTIALS]
                          [--tls-server-certificate CRT]
                          [--tls-server-key KEY]
                          [path]
</pre>
<h2>POSITIONAL ARGUMENTS</h2> <dl> 
<dt><b>path</b></dt> 
<dd>Root directory of the server <p>Default: <b>.</b></p> </dd>
</dl><h2>NAMED ARGUMENTS</h2> <dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Be more verbose (repeat to debug) <p>Default: <b>0</b></p> </dd> 
<dt><b>--register</b></dt> 
<dd>Register with a Resource directory <p>Default: <b>False</b></p> </dd> 
<dt><b>--etag-length</b></dt> 
<dd>Possible choices: 0, 1, 2, 3, 4, 5, 6, 7 <p>Control length of ETag, 0-8 (0 disables, for servers where files are never modified)</p> <p>Default: <b>8</b></p> </dd> 
<dt><b>--write</b></dt> 
<dd>Allow writes by any user <p>Default: <b>False</b></p> </dd> 
<dt><b>--bind</b></dt> 
<dd>Host and/or port to bind to (see --help-bind for details)</dd> 
<dt><b>--credentials</b></dt> 
<dd>JSON file pointing to credentials for the server's identity/ies.</dd> 
<dt><b>--tls-server-certificate</b></dt> 
<dd>TLS certificate (chain) to present to connecting clients (in PEM format)</dd> 
<dt><b>--tls-server-key</b></dt> 
<dd>TLS key to load that supports the server certificate</dd>
</dl><h2>Copyright</h2>
<p>Christian Amsüss and the aiocoap contributors</p>

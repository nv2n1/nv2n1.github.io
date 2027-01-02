---
title: "pfsextractchannels(1)"
name: "pfsextractchannels"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfsextractchannels/"
description: "pfsextractchannels – Extract selected channels from the stream"
---

<p>pfsextractchannels – Extract selected channels from the stream</p> <h2>SYNOPSIS</h2>
<pre><code>pfsextractchannels &lt;channel_name&gt; [&lt;channel_name&gt; ...]</code></pre><h2>DESCRIPTION</h2>
<p>Removes all channels from the pfs stream that are not listed in arguments.</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt>pfsin memorial.hdr | pfsextractchannels Y | pfsview</dt> 
<dd> <p>View luminance channel of the memorial image.</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pfsin</b>(1) <b>pfsout</b>(1)</p> <h2>BUGS</h2>
<p>Please report bugs and comments to Rafal Mantiuk &lt;mantiuk@mpi-sb.mpg.de&gt;.</p>

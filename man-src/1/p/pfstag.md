---
title: "pfstag(1)"
name: "pfstag"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfstag/"
description: "pfstag – Set or remove tags to/from pfs stream"
---

<p>pfstag – Set or remove tags to/from pfs stream</p> <h2>SYNOPSIS</h2>
<pre><code>pfstag [--set [channel:]name=value] [--remove [channel:]name]</code></pre><h2>DESCRIPTION</h2>
<p>Use this command to set or remove tags from the pfs-stream. Tags are used to add additional information to pfs frames and they are in the format: 'name=value'. To learn more about tags, read 'Specification of the PFS File Format'.</p>
<p>Tags are set/removed to/from all pfs frames in the stream.</p>
<p>Note that currently only OpenEXR file format supports tags.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--set [channel:]name=value], -s [channel:]name=value], --add [channel:]name=value]</dt> 
<dd>Change existing or add a new tag of the given name. If no channel is given, tags are added to the frame.  </dd> 
<dt>--remove [channel:]name], -r [channel:]name]</dt> 
<dd>Remove tag of the given name. Ignore if the tag does not exist. If no channel is given, tags are removed from the frame.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>pfsin memorial.hdr | pfstag --add &quot;EXTRA_INFO=foo&quot; | pfsout memorial_ei.exr</dt> 
<dd> <p>Add tag &quot;EXTRA_INFO=foo&quot; to the memorial image and save it as memorial_ei.exr.</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pfsin</b>(1) <b>pfsout</b>(1)</p> <h2>BUGS</h2>
<p>Please report bugs and comments to Rafal Mantiuk &lt;mantiuk@mpi-sb.mpg.de&gt;.</p>

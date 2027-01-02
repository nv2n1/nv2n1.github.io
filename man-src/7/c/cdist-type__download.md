---
title: "cdist-type__download(7)"
name: "cdist-type__download"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__download/"
description: "cdist-type__download – Download a file"
---

<p>cdist-type__download – Download a file</p> <h2>DESCRIPTION</h2>
<p>By default type will try to use <b>curl</b>, <b>fetch</b> or <b>wget</b>. If download happens in target (see <b>--download</b>) then type will fallback to (and install) <b>wget</b>.</p>
<p>If download happens in local machine, then environment variables like <b>{http,https,ftp}_proxy</b> etc can be used on cdist execution (<b>http_proxy=foo cdist config ...</b>).</p>
<p>To change downloaded file's owner, group or permissions, use <b>require='__download/path/to/file' __file ...</b>.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>url</b></dt> 
<dd>File's URL.</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>destination</b></dt> 
<dd>Downloaded file's destination in target. If unset, <b>$__object_id</b> is used.</dd> 
<dt><b>sum</b></dt> 
<dd>Supported formats: <b>cksum</b> output without file name, MD5, SHA1 and SHA256. <p>Type tries to detect hash format with regexes, but prefixes <b>cksum:</b>, <b>md5:</b>, <b>sha1:</b> and <b>sha256:</b> are also supported.</p> <p>Checksum have two purposes - state check and post-download verification. In state check, if destination checksum mismatches, then content of URL will be downloaded to temporary file. If downloaded temporary file's checksum matches, then it will be moved to destination (overwritten).</p> <p>For local downloads it is expected that usable utilities for checksum calculation exist in the system.</p> </dd> 
<dt><b>download</b></dt> 
<dd>If <b>local</b> (default), then file is downloaded to local storage and copied to target host. If <b>remote</b>, then download happens in target. <p>For local downloads it is expected that usable utilities for downloading exist in the system. Type will try to use <b>curl</b>, <b>fetch</b> or <b>wget</b>.</p> </dd> 
<dt><b>cmd-get</b></dt> 
<dd>Command used for downloading. Command must output to <b>stdout</b>. Parameter will be used for <b>printf</b> and must include only one format specification <b>%s</b> which will become URL. For example: <b>wget -O - '%s'</b>.</dd> 
<dt><b>cmd-sum</b></dt> 
<dd>Command used for checksum calculation. Command output and <b>--sum</b> parameter must match. Parameter will be used for <b>printf</b> and must include only one format specification <b>%s</b> which will become destination. For example: <b>md5sum '%s' | awk '{print $1}'</b>.</dd> 
<dt><b>onchange</b></dt> 
<dd>Execute this command after download.</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__directory /opt/cpma
require='__directory/opt/cpma' \
    __download /opt/cpma/cnq3.zip \
        --url https://cdn.playmorepromode.com/files/cnq3/cnq3-1.51.zip \
        --sum 46da3021ca9eace277115ec9106c5b46
require='__download/opt/cpma/cnq3.zip' \
    __unpack /opt/cpma/cnq3.zip \
        --backup-destination \
        --preserve-archive \
        --destination /opt/cpma/server
</pre>
<h2>AUTHORS</h2>
<p>Ander Punnar &lt;ander-at-kvlt-dot-ee&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2021 Ander Punnar. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>

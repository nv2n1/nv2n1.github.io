---
title: "cdist-type__unpack(7)"
name: "cdist-type__unpack"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__unpack/"
description: "cdist-type__unpack – Unpack archives"
---

<p>cdist-type__unpack – Unpack archives</p> <h2>DESCRIPTION</h2>
<p>Unpack <b>.tar</b>, <b>.tgz</b>, <b>.tar.*</b>, <b>.7z</b>, <b>.bz2</b>, <b>.gz</b>, <b>.lzma</b>, <b>.xz</b>, <b>.rar</b> and <b>.zip</b> archives. Archive type is detected by extension.</p>
<p>To achieve idempotency, checksum file will be created in target. See <b>--sum-file</b> parameter for details.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>destination</b></dt> 
<dd>Depending on archive format file or directory to where archive contents will be written.</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>sum-file</b></dt> 
<dd>Override archive's checksum file in target. By default <b>XXX.cdist__unpack_sum</b> will be used, where <b>XXX</b> is source archive path. This file must be kept in target's persistent storage.</dd> 
<dt><b>tar-strip</b></dt> 
<dd>Tarball specific. See <b>man tar</b> for <b>--strip-components</b>.</dd> 
<dt><b>tar-extra-args</b></dt> 
<dd>Tarball sepcific. Append additional arguments to <b>tar</b> command. See <b>man tar</b> for possible arguments.</dd>
</dl><h2>OPTIONAL BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>backup-destination</b></dt> 
<dd>By default destination file will be overwritten. In case destination is directory, files from archive will be added to or overwritten in directory. This parameter moves existing destination to <b>XXX.cdist__unpack_backup_YYY</b>, where <b>XXX</b> is destination and <b>YYY</b> current UNIX timestamp.</dd> 
<dt><b>preserve-archive</b></dt> 
<dd>Don't delete archive after unpacking.</dd> 
<dt><b>onchange</b></dt> 
<dd>Execute this command after unpack.</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__directory /opt/cpma
require='__directory/opt/cpma' \
    __download /opt/cpma/cnq3.zip \
        --url https://cdn.playmorepromode.com/files/cnq3/cnq3-1.51.zip \
        --sum md5:46da3021ca9eace277115ec9106c5b46
require='__download/opt/cpma/cnq3.zip' \
    __unpack /opt/cpma/cnq3.zip \
        --backup-destination \
        --preserve-archive \
        --destination /opt/cpma/server
# example usecase for --tar-* args
__unpack /root/strelaysrv.tar.gz \
    --preserve-archive \
    --destination /usr/local/bin \
    --tar-strip 1 \
    --tar-extra-args '--wildcards &quot;*/strelaysrv&quot;'
</pre>
<h2>AUTHORS</h2>
<p>Ander Punnar &lt;ander-at-kvlt-dot-ee&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2020 Ander Punnar. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>

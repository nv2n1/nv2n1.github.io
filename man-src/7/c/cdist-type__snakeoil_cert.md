---
title: "cdist-type__snakeoil_cert(7)"
name: "cdist-type__snakeoil_cert"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__snakeoil_cert/"
description: "cdist-type__snakeoil_cert – Generate self-signed certificate"
---

<p>cdist-type__snakeoil_cert – Generate self-signed certificate</p> <h2>DESCRIPTION</h2>
<p>The purpose of this type is to generate <b>self-signed</b> certificate and private key for <b>testing purposes</b>. Certificate will expire in 3650 days.</p>
<p>Certificate's and key's access bits will be <b>644</b> and <b>640</b> respectively. If target system has <b>ssl-cert</b> group, then it will be used as key's group. Use <b>require='__snakeoil_cert/...' __file ...</b> to override.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>common-name</b></dt> 
<dd>Defaults to <b>$__object_id</b>.</dd> 
<dt><b>key-path</b></dt> 
<dd><b>%s</b> in path will be replaced with <b>$__object_id</b>. Defaults to <b>/etc/ssl/private/%s.pem</b>.</dd> 
<dt><b>key-type</b></dt> 
<dd>Possible values are <b>rsa:$bits</b> and <b>ec:$name</b>. For possible EC names see <b>openssl ecparam -list_curves</b>. Defaults to <b>rsa:2048</b>.</dd> 
<dt><b>cert-path</b></dt> 
<dd><b>%s</b> in path will be replaced with <b>$__object_id</b>. Defaults to <b>/etc/ssl/certs/%s.pem</b>.</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__snakeoil_cert localhost-rsa \
    --common-name localhost \
    --key-type rsa:4096
__snakeoil_cert localhost-ec \
    --common-name localhost \
    --key-type ec:prime256v1
</pre>
<h2>AUTHORS</h2>
<p>Ander Punnar &lt;ander-at-kvlt-dot-ee&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2021 Ander Punnar. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>

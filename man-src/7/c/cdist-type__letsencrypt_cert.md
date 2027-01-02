---
title: "cdist-type__letsencrypt_cert(7)"
name: "cdist-type__letsencrypt_cert"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__letsencrypt_cert/"
description: "cdist-type__letsencrypt_cert – Get an SSL certificate from Let's Encrypt"
---

<p>cdist-type__letsencrypt_cert – Get an SSL certificate from Let's Encrypt</p> <h2>DESCRIPTION</h2>
<p>Automatically obtain a Let's Encrypt SSL certificate using Certbot.</p>
<p>This type attempts to setup automatic renewals always. In many Linux distributions, that is the case out of the box, see: &lt;https://certbot.eff.org/docs/using.html#automated-renewals&gt;</p>
<p>For Alpine Linux and Arch Linux, we setup a system-wide cronjob that attempts to renew certificates daily.</p>
<p>If you are using FreeBSD, we configure periodic(8) as recommended by the port mantainer, so there will be a weekly attempt at renewal.</p>
<p>If your OS is not mentioned here or on Certbot's docs as having support for automated renewals, please make sure you check your OS and possibly patch this type so the system-wide cronjob is installed.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>object id</b></dt> 
<dd>A cert name. If domain parameter is not specified then it is used as a domain to be included in the certificate.</dd> 
<dt><b>admin-email</b></dt> 
<dd>Where to send Let's Encrypt emails like &quot;certificate needs renewal&quot;.</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>'present' or 'absent', defaults to 'present' where:</dd>
</dl> <dl> 
<dt><b>present</b></dt> 
<dd>if the certificate does not exist, it will be obtained</dd> 
<dt><b>absent</b></dt> 
<dd>the certificate will be removed</dd>
</dl>
<dl> 
<dt><b>webroot</b></dt> 
<dd>The path to your webroot, as set up in your webserver config. If this parameter is not present, Certbot will be run in standalone mode.</dd>
</dl><h2>OPTIONAL MULTIPLE PARAMETERS</h2> <dl> 
<dt><b>domain</b></dt> 
<dd>Domains to be included in the certificate. When specified then object id is not used as a domain.</dd> 
<dt><b>deploy-hook</b></dt> 
<dd>Command to be executed only when the certificate associated with this <b>$__object_id</b> is issued or renewed. You can specify it multiple times, but any failure will prevent further commands from being executed. <p>For this command, the shell variable <b>$RENEWED_LINEAGE</b> will point to the config live subdirectory (for example, <b>/etc/letsencrypt/live/${__object_id}</b>) containing the new certificates and keys; the shell variable <b>$RENEWED_DOMAINS</b> will contain a space-delimited list of renewed certificate domains (for example, <b>example.com www.example.com</b>)</p> </dd> 
<dt><b>pre-hook</b></dt> 
<dd>Command to be run in a shell before obtaining any certificates. You can specify it multiple times, but any failure will prevent further commands from being executed. <p>Note these run regardless of which certificate is attempted, you may want to manage these system-wide hooks with <b>__file</b> in <b>/etc/letsencrypt/renewal-hooks/pre/</b>.</p> <p>Intended primarily for renewal, where it can be used to temporarily shut down a webserver that might conflict with the standalone plugin. This will only be called if a certificate is actually to be obtained/renewed.</p> </dd> 
<dt><b>post-hook</b></dt> 
<dd>Command to be run in a shell after attempting to obtain/renew certificates. You can specify it multiple times, but any failure will prevent further commands from being executed. <p>Note these run regardless of which certificate was attempted, you may want to manage these system-wide hooks with <b>__file</b> in <b>/etc/letsencrypt/renewal-hooks/post/</b>.</p> <p>Can be used to deploy renewed certificates, or to restart any servers that were stopped by --pre-hook. This is only run if an attempt was made to obtain/renew a certificate.</p> </dd>
</dl><h2>BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>staging</b></dt> 
<dd>Obtain a test certificate from a staging server.</dd>
</dl><h2>MESSAGES</h2> <dl> 
<dt><b>change</b></dt> 
<dd>Certificate was changed.</dd> 
<dt><b>create</b></dt> 
<dd>Certificate was created.</dd> 
<dt><b>remove</b></dt> 
<dd>Certificate was removed.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># use object id as domain
__letsencrypt_cert example.com \
    --admin-email root@example.com \
    --deploy-hook &quot;service nginx reload&quot; \
    --webroot /data/letsencrypt/root
</pre>

<pre># domain parameter is specified so object id is not used as domain
# and example.com needs to be included again with domain parameter
__letsencrypt_cert example.com \
    --admin-email root@example.com \
    --domain example.com \
    --domain foo.example.com \
    --domain bar.example.com \
    --deploy-hook &quot;service nginx reload&quot; \
    --webroot /data/letsencrypt/root
</pre>
<h2>AUTHORS</h2>
<pre>Nico Schottelius &lt;&lt;nico-cdist--@--schottelius.org&gt;&gt;
Kamila Součková &lt;&lt;kamila--@--ksp.sk&gt;&gt;
Darko Poljak &lt;&lt;darko.poljak--@--gmail.com&gt;&gt;
Ľubomír Kučera &lt;lubomir.kucera.jr at gmail.com&gt;
Evilham &lt;&lt;contact@evilham.com&gt;&gt;</pre>
 <h2>COPYING</h2>
<p>Copyright (C) 2017-2021 Nico Schottelius, Kamila Součková, Darko Poljak and Ľubomír Kučera. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>

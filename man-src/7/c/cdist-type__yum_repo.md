---
title: "cdist-type__yum_repo(7)"
name: "cdist-type__yum_repo"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__yum_repo/"
description: "cdist-type__yum_repo – Manage yum repositories"
---

<p>cdist-type__yum_repo – Manage yum repositories</p> <h2>DESCRIPTION</h2>
<p>For all undocumented parameters see yum.conf(5).</p> <h2>REQUIRED PARAMETERS</h2>
<p>None.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>'present' or 'absent'. Defaults to 'present'</dd> 
<dt><b>repositoryid</b></dt> 
<dd>Defaults to __object_id.</dd>
</dl><p>name</p> <dl> 
<dt><b>baseurl</b></dt> 
<dd>Can be specified multiple times.</dd>
</dl><p>metalink</p>
<p>mirrorlist</p> <dl> 
<dt><b>gpgkey</b></dt> 
<dd>Can be specified multiple times.</dd>
</dl><p>gpgcakey</p>
<p>gpgcheck</p>
<p>exclude</p>
<p>includepkgs</p>
<p>failovermethod</p>
<p>timeout</p>
<p>http_caching</p>
<p>retries</p>
<p>throttle</p>
<p>bandwidth</p>
<p>sslcacert</p>
<p>sslverify</p>
<p>sslclientcert</p>
<p>sslclientkey</p>
<p>ssl_check_cert_permissions</p>
<p>metadata_expire</p>
<p>mirrorlist_expire</p>
<p>proxy</p>
<p>proxy_username</p>
<p>proxy_password</p>
<p>username</p>
<p>password</p>
<p>cost</p> <h2>BOOLEAN PARAMETERS</h2>
<p>enabled</p>
<p>repo_gpgcheck</p> <dl> 
<dt><b>disablegroups</b></dt> 
<dd>! enablegroups</dd>
</dl><p>keepalive</p>
<p>skip_if_unavailable</p> <h2>EXAMPLES</h2> 
<pre>__yum_repo epel \
   --name 'Extra Packages for Enterprise Linux 6 - $basearch' \
   --mirrorlist 'https://mirrors.fedoraproject.org/metalink?repo=epel-$releasever&amp;arch=$basearch' \
   --failovermethod priority \
   --enabled \
   --gpgcheck 1 \
   --gpgkey https://fedoraproject.org/static/0608B895.txt
</pre>
<h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2014 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>

---
title: "cdist-type__apt_key(7)"
name: "cdist-type__apt_key"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__apt_key/"
description: "cdist-type__apt_key – Manage the list of keys used by apt"
---

<p>cdist-type__apt_key – Manage the list of keys used by apt</p> <h2>DESCRIPTION</h2>
<p>Manages the list of keys used by apt to authenticate packages.</p>
<p>This is done by placing the requested key in a file named <b>$__object_id.gpg</b> in the <b>keydir</b> directory.</p>
<p>This is supported by modern releases of Debian-based distributions.</p>
<p>In order of preference, exactly one of: <b>source</b>, <b>uri</b> or <b>keyid</b> must be specified.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>keydir</b></dt> 
<dd>keyring directory, defaults to <b>/etc/apt/trusted.pgp.d</b>, which is enabled system-wide by default.</dd> 
<dt><b>source</b></dt> 
<dd>path to a file containing the GPG key of the repository. Using this is recommended as it ensures that the manifest/type manintainer has validated the key. If <b>-</b>, the GPG key is read from the type's stdin.</dd> 
<dt><b>state</b></dt> 
<dd>'present' or 'absent'. Defaults to 'present'</dd> 
<dt><b>uri</b></dt> 
<dd>the URI from which to download the key. It is highly recommended that you only use protocols with TLS like HTTPS. This uses <b>__download</b> but does not use checksums, if you want to ensure that the key doesn't change, you are better off downloading it and using <b>--source</b>.</dd>
</dl><h2>DEPRECATED OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>keyid</b></dt> 
<dd>the id of the key to download from the <b>keyserver</b>. This is to be used in absence of <b>--source</b> and <b>--uri</b> or together with <b>--use-deprecated-apt-key</b> for key removal. Defaults to <b>$__object_id</b>.</dd> 
<dt><b>keyserver</b></dt> 
<dd>the keyserver from which to fetch the key. Defaults to <b>pool.sks-keyservers.net</b>.</dd>
</dl><h2>DEPRECATED BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>use-deprecated-apt-key</b></dt> 
<dd><b><a href="/docs/linux/man/8-apt-key/">apt-key</a>(8)</b> will last be available in Debian 11 and Ubuntu 22.04. You can use this parameter to force usage of <b><a href="/docs/linux/man/8-apt-key/">apt-key</a>(8)</b>. Please only use this parameter to <i>remove</i> keys from the keyring, in order to prepare for removal of <b>apt-key</b>. Adding keys should be done without this parameter. This parameter will be removed when Debian 11 stops being supported.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># add a key that has been verified by a type maintainer
__apt_key jitsi_meet_2021 \
   --source cdist-contrib/type/__jitsi_meet/files/apt_2021.gpg
# remove an old, deprecated or expired key
__apt_key jitsi_meet_2016 --state absent
# Get rid of a key that might have been added to
# /etc/apt/trusted.gpg with apt-key
__apt_key 0x40976EAF437D05B5 --use-deprecated-apt-key --state absent
# add a key that we define in-line
__apt_key jitsi_meet_2021 --source '-' &lt;&lt;EOF
-----BEGIN PGP PUBLIC KEY BLOCK-----
[...]
-----END PGP PUBLIC KEY BLOCK-----
EOF
# download or update key from the internet
__apt_key rabbitmq_2007 \
   --uri https://www.rabbitmq.com/rabbitmq-signing-key-public.asc
</pre>
<h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt; Ander Punnar &lt;ander-at-kvlt-dot-ee&gt; Evilham &lt;&lt;contact~~@~~evilham.com&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2011-2021 Steven Armstrong, Ander Punnar and Evilham. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>

---
title: "idmap-plugin(8)"
name: "idmap-plugin"
section: "8"
letter: "i"
url: "/docs/linux/man/8-idmap-plugin/"
description: "idmapwb.so – winbind ID mapping plugin for cifs-utils"
---

<p>idmapwb.so - winbind ID mapping plugin for cifs-utils</p> <h2>DESCRIPTION</h2>
<p>This plugin allows the utilities in cifs-utils to work in conjunction with the winbind facility of Samba suite. It handles several functions including mapping UID and GID to SIDs and vice versa.</p>
<p>Utilities are usually configured to use the correct plugin by creating a symlink at <i>/etc/cifs-utils/idmap-plugin</i> that points to the correct plugin that you wish to use.</p>
<p>This plugin requires that <a href="/docs/linux/man/8-winbindd/">winbindd</a>(8) be properly configured and running.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-getcifsacl/">getcifsacl</a>(1), <a href="/docs/linux/man/1-setcifsacl/">setcifsacl</a>(1), <a href="/docs/linux/man/8-cifs-idmap/">cifs.idmap</a>(8), <a href="/docs/linux/man/7-samba/">samba</a>(7), <a href="/docs/linux/man/5-smb-conf/">smb.conf</a>(5), <a href="/docs/linux/man/8-winbindd/">winbindd</a>(8)</p> <h2>AUTHOR</h2>
<p>idmapwb.so was written by Jeff Layton &lt;&lt;jlayton@samba.org&gt;&gt;</p>

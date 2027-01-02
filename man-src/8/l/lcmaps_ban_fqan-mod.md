---
title: "lcmaps_ban_fqan.mod(8)"
name: "lcmaps_ban_fqan-mod"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lcmaps_ban_fqan-mod/"
description: "lcmaps_ban_fqan.mod – LCMAPS plugin to ban a user based on any of its FQANs"
---

<p>lcmaps_ban_fqan.mod – LCMAPS plugin to ban a user based on any of its FQANs</p> <h2>SYNOPSIS</h2>
<pre><code>lcmaps_ban_fqan.mod [-banmapfile banning file] [-no_wildcard|-disablewildcard]</code></pre><h2>DESCRIPTION</h2>
<p>This plugin is a banning plugin and will provide the LCMAPS system with a credential banning feature based on VOMS FQANs. It will read a grid-mapfile and check whether any of the registered FQANs appears on it. If that is the case, the plug-in will fail with a <b>LCMAPS_MOD_FAIL.</b> If the plugin succeeds and no FQAN appears in the banning file the plugin will finish with a <b>LCMAPS_MOD_SUCCESS</b></p>
<p>When there are no FQANs (including in the case when the VOMS credentials have expired), the plugin also finishes with an LCMAPS_MOD_SUCCESS (versions before 1.6.2 would incorrectly fail in those cases).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-banmapfile </b><i>ban-mapfile</i></dt> 
<dd>This option sets the path to the banning file which contains the list of FQANs which must be banned by the plugin. It is strongly advised to set an absolute path to the ban-mapfile to avoid usage of the wrong file(path). In a (setuid-)root application, relative paths are taken with respect to <i>/etc/grid-security/</i>.  </dd> 
<dt><b>-no_wildcard,<b> -disablewildcard</b></b></dt> 
<dd>When this option is set the plug-in will only match exact FQANs, i.e. /dteam* will not match.  </dd>
</dl> <h2>RETURN VALUES</h2>
<dl> 
<dt><b>LCMAPS_MOD_SUCCESS</b></dt> 
<dd>Success.</dd> 
<dt><b>LCMAPS_MOD_FAIL</b></dt> 
<dd>Failure or banned.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any errors to the Nikhef Grid Middleware Security Team &lt;grid-mw-security-support@nikhef.nl&gt;.</p> <h2>SEE ALSO</h2>
<p><b>lcmaps.db</b>(5), <b><a href="/docs/linux/man/3-lcmaps/">lcmaps</a></b>(3).</p> <h2>AUTHORS</h2>
<p>LCMAPS and the LCMAPS plug-ins were written by the Grid Middleware Security Team &lt;grid-mw-security@nikhef.nl&gt;.</p>

---
title: "lcmaps_voms_localgroup.mod(8)"
name: "lcmaps_voms_localgroup-mod"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lcmaps_voms_localgroup-mod/"
description: "lcmaps_voms_localgroup.mod – LCMAPS plugin to switch user identity based on VOMS credentials by local groups"
---

<p>lcmaps_voms_localgroup.mod – LCMAPS plugin to switch user identity based on VOMS credentials by local groups</p> <h2>SYNOPSIS</h2>
<pre><code>lcmaps_voms_localgroup.mod [-groupmapfile group-mapfile] [--map-to-secondary-groups] [-mapall] [-mapmin number of minimal mappings]</code></pre><h2>DESCRIPTION</h2>
<p>The VOMS localgroup acquisition plugin is a 'VOMS-aware' plugin similar to the <b>lcmaps_voms_localaccount.mod.8</b> plugin, but for groups instead of accounts. The plugin tries to find local groups (more specifically GroupIDs) based on the VOMS information that is available from LCMAPS, in particular the Fully Qualified Attribute Names (FQANs). It tries to find FQAN to localgroup mapping using the so-called group-mapfile (similar to a grid-mapfile). The resulting list of groups will be looked up in the /etc/groups and/or LDAP directories to determine which Group IDs should be added as a mapping result.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-groupmapfile </b><i>group-mapfile</i></dt> 
<dd>This file must contain FQAN to local group name mappings, similar to the grid-mapfile. The same formatting rules of the grid-mapfile apply to the group-mapfile. It is strongly advised to set it to an absolute path to avoid usage of the wrong file(path). In a (setuid-)root application, relative paths are taken with respect to <i>/etc/grid-security/</i>. It is important to not mix the grid-mapfile and group-mapfile.   </dd> 
<dt><b>--map-to-secondary-groups</b></dt> 
<dd>When enabled, the plug-in will map also the first FQAN of the user to secondary Group IDs, hence there will be no primary Group ID set by this plug-in when enabled. Note that also if the first FQAN does not give a mapping, there will be no primary Group ID set by this plug-in.</dd> 
<dt><b>-mapall</b></dt> 
<dd>When enabled, a failure will be triggered if not all of the FQANs were successfully mapped to primary or secondary Group IDs.  </dd> 
<dt><b>-mapmin </b><i>minimum number of mappings</i></dt> 
<dd>This option will set a minimum amount of FQANs that have to be mapped for the plugin to succeed. Default is '0'. Note: if the minimum is unset or set to 0 the plugin will succeed (if no other errors occur) even if no pool-groups were found.  </dd>
</dl> <h2>RETURN VALUES</h2>
<dl> 
<dt><b>LCMAPS_MOD_SUCCESS</b></dt> 
<dd>Success.</dd> 
<dt><b>LCMAPS_MOD_FAIL</b></dt> 
<dd>Failure.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any errors to the Nikhef Grid Middleware Security Team &lt;grid-mw-security-support@nikhef.nl&gt;.</p> <h2>SEE ALSO</h2>
<p><b>lcmaps.db</b>(5), <b><a href="/docs/linux/man/3-lcmaps/">lcmaps</a></b>(3).</p> <h2>AUTHORS</h2>
<p>LCMAPS and the LCMAPS plug-ins were written by the Grid Middleware Security Team &lt;grid-mw-security@nikhef.nl&gt;.</p>

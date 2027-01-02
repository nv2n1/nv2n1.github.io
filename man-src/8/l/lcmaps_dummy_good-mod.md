---
title: "lcmaps_dummy_good.mod(8)"
name: "lcmaps_dummy_good-mod"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lcmaps_dummy_good-mod/"
description: "lcmaps_dummy_good.mod – dummy LCMAPS plugin that always returns success"
---

<p>lcmaps_dummy_good.mod – dummy LCMAPS plugin that always returns success</p> <h2>SYNOPSIS</h2>
<pre><code>lcmaps_dummy_good.mod [{--dummy-uid uid|--dummy-username user}] [{--dummy-gid gid|--dummy-group group}] [{--dummy-sec-gid gid|--dummy-sec-group group}]</code></pre><h2>DESCRIPTION</h2>
<p>LCMAPS plug-in that always returns successfully, optionally with a user and group mapping.</p> <h2>OPTIONS</h2>
<p>This plugin is configured in the <b>lcmaps.db</b>(5) file, following the specific syntax as described in the documentation.</p>
<dl> 
<dt><b>--dummy-uid </b><i>uid</i></dt> 
 
<dt><b>--dummy-username </b><i>user</i></dt> 
<dd>The user id or user name to return as part of a successful mapping. The user must exist on the system. The default is to return no user information. Use either of these options, not both.</dd> 
<dt><b>--dummy-gid </b><i>gid</i></dt> 
 
<dt><b>--dummy-group </b><i>group</i></dt> 
<dd>The group id or group name to return as part of a successful mapping. The group must exist on the system; the default is to return no group mapping. Use either of these options, not both.</dd> 
<dt><b>--dummy-sec-gid </b><i>gid</i></dt> 
 
<dt><b>--dummy-sec-group </b><i>group</i></dt> 
<dd>The secondary group mapping to return as part of a successful mapping. The group must exist on the system. Only one secondary group can be mapped by this plug-in. The default is to return no secondary group mapping. Use either of these options, not both.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>This plugin always returns LCMAPS_MOD_SUCCESS, but if the given user or group was not found on the system, the plugin returns LCMAPS_MOD_FAIL.</p> <h2>BUGS</h2>
<p>Please report any errors to the Nikhef Grid Middleware Security Team &lt;grid-mw-security-support@nikhef.nl&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-lcmaps/">lcmaps</a></b>(3), <b>lcmaps.db</b>(5). <br/> More information can be found on-line at <a href="https://wiki.nikhef.nl/grid/Site_Access_Control">the Nikhef Wiki on Site Access Control</a>.</p> <h2>AUTHOR</h2>
<p>LCMAPS and the LCMAPS plug-ins were written by the Grid Middleware Security Team &lt;grid-mw-security@nikhef.nl&gt;.</p>

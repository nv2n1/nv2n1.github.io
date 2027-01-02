---
title: "lcmaps_voms_localaccount.mod(8)"
name: "lcmaps_voms_localaccount-mod"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lcmaps_voms_localaccount-mod/"
description: "lcmaps_voms_localaccount.mod – LCMAPS plugin to switch user identity based on VOMS credentials by local accounts"
---

<p>lcmaps_voms_localaccount.mod – LCMAPS plugin to switch user identity based on VOMS credentials by local accounts</p> <h2>SYNOPSIS</h2>
<pre><code>lcmaps_voms_localaccount.mod [-gridmapfile grid-mapfile] [--do-not-add-primary-gid-from-mapped-account] [--add-primary-gid-from-mapped-account] [--add-primary-gid-as-secondary-gid-from-mapped-account] [--do-not-add-secondary-gids-from-mapped-account] [--add-secondary-gids-from-mapped-account] [--use-voms-gid|--use_voms_gid|-use_voms_gid] [--use-account-gid]</code></pre><h2>DESCRIPTION</h2>
<p>This VOMS localaccount acquisition plugin is a 'VOMS-aware' modification of the <b>lcmaps_localaccount.mod.8</b> plugin. The plugin tries to find a local account (more specifically a UserID) based on the VOMS information that is available from LCMAPS, in particular the Fully Qualified Attribute Names (FQANs).</p>
<p>It will try to find a FQAN to local account name mapping in the grid-mapfile. The plugin will resolve the UID, GID and all the secondary GIDs of the mapped local (system) account username.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-gridmapfile </b><i>grid-mapfile</i></dt> 
<dd>This file must contain FQANs to (local) user account name mappings. It is strongly advised to set this option and to set it to an absolute path to avoid usage of the wrong file(path). When unset, the plugin will try to obtain the value from one of the environment variables (see <b>ENVIRONMENT</b>). When those are also unset, the default depends on whether the plugin runs inside a (setuid-)root application. In the (setuid-)root case, the default is <i>/etc/grid-security/grid-mapfile</i>. In the non-(setuid-)root case, the default is <i>&lt;homedir&gt;/.gridmap</i>. In a (setuid-)root application, relative paths are taken with respect to <i>/etc/grid-security/</i>.  </dd> 
<dt><b>--do-not-add-primary-gid-from-mapped-account</b></dt> 
<dd>After the account is mapped, do <i>NOT</i> add the primary Group ID from the passwd-file/LDAP of the mapped account as a part of the mapping result. Default is to add the primary Group ID, unless <b>--use-voms-gid</b> is specified. See also <b>--add-primary-gid-from-mapped-account</b>, <b>--add-primary-gid-as-secondary-gid-from-mapped-account</b> and <b>--use-voms-gid</b>.  </dd> 
<dt><b>--add-primary-gid-from-mapped-account</b></dt> 
<dd>After the account is mapped, add the primary Group ID from the passwd-file/LDAP of the mapped account as a part of the mapping result. Default is to add the primary Group ID, unless <b>--use-voms-gid</b> is specified. See also <b>--do-not-add-primary-gid-from-mapped-account</b>, <b>--add-primary-gid-as-secondary-gid-from-mapped-account</b> and <b>--use-voms-gid</b>.  </dd> 
<dt><b>--add-primary-gid-as-secondary-gid-from-mapped-account</b></dt> 
<dd>After the account is mapped, add the primary Group ID from the passwd-file/LDAP of the mapped account as a secondary Group ID as a part of the mapping result (possibly in addition to adding it as a primary Group ID). Default is to add it only as primary Group ID. See also <b>--do-not-add-primary-gid-from-mapped-account</b>, <b>--add-primary-gid-from-mapped-account</b> and <b>--use-voms-gid</b>.  </dd> 
<dt><b>--do-not-add-secondary-gids-from-mapped-account</b></dt> 
<dd>After the account is mapped, do <i>NOT</i> add the secondary Group ID(s) from the groups-file/LDAP of the mapped account as secondary Group ID(s) as a part of the mapping result. Default is to add the sGIDs, unless <b>--use-voms-gid</b> is specified. See also <b>--add-secondary-gids-from-mapped-account</b> <b>--use-voms-gid</b>.  </dd> 
<dt><b>--add-secondary-gids-from-mapped-account</b></dt> 
<dd>After the account is mapped, add the secondary Group ID(s) from the groups-file/LDAP of the mapped account as secondary Group ID(s) as a part of the mapping result. Default is to add the secondary Group ID(s), unless <b>--use-voms-gid</b> is specified. See also <b>--do-not-add-secondary-gids-from-mapped-account</b> <b>--use-voms-gid</b>.  </dd> 
<dt><b>--use-voms-gid</b><i>|<i></i></i><b><i>--use_voms_gid</i></b><i><i></i>|<i></i></i><b><i>-use_voms_gid</i></b></dt> 
<dd>By default this plugin will add the primary and secondary Group ID(s) from the passwd-file/groups-file/LDAP of the mapped account as part of the mapping result. Specifying this option will override that default. Part or all of the group information can still be added by using the <b>--add-*</b> flags. We advise to switch this option <b>on</b> by default. See also <b>--use-account-gid</b>.  </dd> 
<dt><b>--use-account-gid</b></dt> 
<dd>This option has the opposite effect of the option <b>--use-voms-gid</b>, instructing the plugin to add the mapped account group information to the mapping result. This is currently already the default and hence this option has no effect. See also <b>--use-voms-gid</b>.  </dd>
</dl> <h2>RETURN VALUES</h2>
<dl> 
<dt><b>LCMAPS_MOD_SUCCESS</b></dt> 
<dd>Success.</dd> 
<dt><b>LCMAPS_MOD_FAIL</b></dt> 
<dd>Failure.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>GRIDMAP | GLOBUSMAP | globusmap | GlobusMap</dt> 
<dd>When no grid-mapfile is specified as option to the plugin, it will try to obtain the file location from one of these environment variables.  </dd>
</dl> <h2>NOTES</h2>
<p>Since version 1.6.0 the voms_localaccount plugin supports grid-mapfile entries with multiple usernames, separated by a comma without whitespace. This can be used in combination with specifying a <b>requested username</b> (such as by gsissh), to pick any of these accounts. When no <b>requested username</b> is specified, the first is used. This requires LCMAPS version 1.6.0 or newer.</p> <h2>BUGS</h2>
<p>Please report any errors to the Nikhef Grid Middleware Security Team &lt;grid-mw-security-support@nikhef.nl&gt;.</p> <h2>SEE ALSO</h2>
<p><b>lcmaps.db</b>(5), <b><a href="/docs/linux/man/3-lcmaps/">lcmaps</a></b>(3).</p> <h2>AUTHORS</h2>
<p>LCMAPS and the LCMAPS plug-ins were written by the Grid Middleware Security Team &lt;grid-mw-security@nikhef.nl&gt;.</p>

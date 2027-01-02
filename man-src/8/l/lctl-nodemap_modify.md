---
title: "lctl-nodemap_modify(8)"
name: "lctl-nodemap_modify"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-nodemap_modify/"
description: "lctl-nodemap_modify – modify a nodemap property"
---

<p>lctl-nodemap_modify – modify a nodemap property</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl nodemap_modify</code></td> <td>or</td> </tr>
</table><table> <tr> <td><code>lctl nodemap modify</code></td> <td><b>--name</b><i> NODEMAP_NAME</i> <b>--property</b> <i>PROPERTY_NAME</i>{<b>=</b><i><b>VALUE</b></i><b>|</b><b>--value</b><i><b> VALUE</b></i><b>}</b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>nodemap_modify</b> modifies a property of the given nodemap.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--name</b><i> NODEMAP_NAME</i></dt> 
<dd>The name of the nodemap to modify</dd> 
<dt><b>--property</b></dt> 
<dd><i>PROPERTY_NAME</i>{<b>=</b><i><b>VALUE</b></i><b>|</b><b>--value</b><i><b> VALUE</b></i><b>}</b></dd> 
<dt>One of the following properties:</dt> 

</dl> <dl> 
<dt><b>admin</b></dt> 
<dd>Defaults to 0. If set to 1, then root will NOT be squashed. By default, the root user is mapped to the value of squash_uid.</dd> 
<dt><b>trusted</b></dt> 
<dd>Defaults to 0. If set to 1, then user mapping will be disabled for all non-root users. This means that the identities provided by the client will be trusted to match the identities of the file system. By default, the client user identities are mapped to the file system identities based on the nodemap rules.</dd> 
<dt><b>squash_uid</b></dt> 
<dd>Defaults to <b>NODEMAP_NOBODY_UID</b> if not specified, which is 65534 to match the standard Linux <b>nobody</b> user ID. The user ID that unknown users (if not <b>trusted</b> ) and <b>root</b> (if not <b>admin</b>) should be mapped to. When offsets are defined on the nodemap, the squash value should be in the offset range [ 0, offset_limit-1 ], otherwise squashed UIDs would escape offsetting. Note squashing to UID 0 (root) is not permitted.</dd> 
<dt><b>squash_gid</b></dt> 
<dd>Defaults to <b>NODEMAP_NOBODY_UID</b> if not specified, which is 65534 to match the standard Linux <b>nobody</b> user ID. The group ID that unknown groups (if not trusted) and root (if not admin) should be mapped to. When offsets are defined on the nodemap, the squash value should be in the offset range [ 0, offset_limit-1 ], otherwise squashed GIDs would escape offsetting. Note squashing to GID 0 (root) is not permitted.</dd> 
<dt><b>squash_projid</b></dt> 
<dd>Defaults to <b>NODEMAP_NOBODY_UID</b> if not specified, which is 65534 to match the standard Linux <b>nobody</b> user ID. The project ID that unknown projects (if not trusted) should be mapped to. When offsets are defined on the nodemap, the squash value should be in the offset range [ 0, offset_limit-1 ], otherwise squashed PROJIDs would escape offsetting.</dd> 
<dt><b>deny_unknown</b></dt> 
<dd>Defaults to 0. If set to 1 then unknown (squashed) users will be denied access to the filesystem completely instead of just being squashed. Users are considered unknown by nodemap if the admin flag is off and the user is root, or trusted are set to off and the user is not mapped.</dd>
<dd>Note: directory entries cached by a Lustre client may be visible to unknown users located on the same client, though the contents of the files will not be.</dd></dl>
<dl> 
<dt><b>audit_mode</b></dt> 
<dd>Defaults to 1, which lets clients record file system access events to the Changelogs, if Changelogs are otherwise activated. If set to 0, events from these clients are not logged into the Changelogs, no matter if Changelogs are activated or not. The reason not to record file system events from given clients is to prevent some nodes (e.g. backup, HSM agent nodes) from flooding the Changelogs.</dd> 
<dt><b>map_mode</b></dt> 
<dd>Defaults to all, which means the nodemap maps UIDs, GIDs, and PROJIDs. Other possible values (multiple can be specified, comma separated) are uid to map UIDs, gid to map GIDs, both to map UIDs and GIDs, and projid to map PROJIDs.</dd> 
<dt><b>forbid_encryption</b></dt> 
<dd>Defaults to 0, which means encryption is allowed. Set to 1 to prevent clients from using encryption.</dd> 
<dt><b>child_raise_privileges</b></dt> 
<dd>Defaults to none, allowing child nodemaps to only lower privileges established by parent nodemap. Other possible values (multiple can be specified, comma separated) are the nodemap properties names that support privilege raise: <br/> - admin <br/> - trusted <br/> - deny_unknown <br/> - readonly_mount <br/> - forbid_encryption <br/> - child_raise_privs <br/> - caps <br/> - deny_mount <br/> It is also possible to specify any roles accepted by the <b>rbac</b> property (see below). <br/> Any privilege not explicitly specified cannot be raised. To allow all privileges to be raised, use 'all' value.</dd> 
<dt><b>readonly_mount</b></dt> 
<dd>Defaults to 0, which lets clients mount in read-write mode. If set to 1, clients are forced to a read-only mount if not specified explicitly.</dd> 
<dt><b>deny_mount</b></dt> 
<dd>Defaults to 0, accepting client mounts from nodes assigned to the nodemap. If set to 1, nodes assigned to the nodemap can no longer mount new Lustre clients. Existing clients remain operational until a remount is attempted.</dd> 
<dt><b>rbac</b></dt> 
<dd>Property available on regular nodemaps but also on the default nodemap. Defaults to '<b>all</b>', which means all roles are allowed. Other possible values (multiple can be specified, comma separated) are: <br/> -<b>byfid_ops</b>, allow operations by FID (e.g. <b><a href="/docs/linux/man/1-lfs-rmfid/">lfs-rmfid</a></b>(1), <b><a href="/docs/linux/man/1-lfs-fid2path/">lfs-fid2path</a></b>(1)). <br/> -<b>chlg_ops</b>, allow use of Changelogs (e.g. <b><a href="/docs/linux/man/1-lfs-changelog/">lfs-changelog</a></b>(1)). <br/> -<b>dne_ops</b>, allow client DNE operations (e.g. <b><a href="/docs/linux/man/1-lfs-setdirstripe/">lfs-setdirstripe</a></b>(1)). <br/> -<b>file_perms</b>, allow changing file permissions and owners (e.g. <b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1), <b><a href="/docs/linux/man/1-chown/">chown</a></b>(1)). <br/> -<b>foreign_ops</b>, create foreign dirs (e.g. '<b>lfs setdirstripe --foreign</b>'). <br/> -<b>fscrypt_admin</b>, allow fscrypt related admin tasks (create or modify protectors/policies). Note that even without this role, it is still possible to lock or unlock encrypted directories, as these operations only need read access to fscrypt metadata. <br/> -<b>hsm_ops</b>, allow client HSM operations (e.g. <b><a href="/docs/linux/man/1-lfs-hsm/">lfs-hsm</a></b>(1)). <br/> -<b>ignore_root_prjquota</b>, project quota not enforced for root user. <br/> -<b>immutable_flags</b>, allow setting and clearing the immutable and append-only flags on files (e.g. <b><a href="/docs/linux/man/1-chattr/">chattr</a></b>(1) <b>+/-i/a</b>). <br/> -<b>local_admin</b>, allow mapped root file operations, unless squashed (e.g. <b><a href="/docs/linux/man/1-chown/">chown</a></b>(1), <b><a href="/docs/linux/man/1-chgrp/">chgrp</a></b>(1)). Unavailable on default nodemap, as there are id mappings or offsets possible on the default nodemap. <br/> -<b>lqa_quota_ops</b>, to allow LQA quota modifications (e.g. <b>lctl-lqa</b>(8), '<b>lfs setquota --lqa</b>'). <br/> -<b>pool_quota_ops</b>, allow pool quota changes (e.g. '<b>lfs setquota --pool</b>'). <br/> -<b>projid_set</b>, to allow setting project ID on files and directories (e.g.. <b><a href="/docs/linux/man/1-lfs-project/">lfs-project</a></b>(1), <b><a href="/docs/linux/man/1-chattr/">chattr</a></b>(1)). <br/> -<b>quota_ops</b>, allow UID/GID/ProjID quota changes (e.g. <b><a href="/docs/linux/man/1-lfs-setquota/">lfs-setquota</a></b>(1)). <br/> -<b>server_upcall</b>, to define which identity upcall to use (see <b>mdt.identity_upcall</b>(4)). If set, identity upcall is defined by server side tunable. If not set, identity upcall is forced to INTERNAL, so that servers trust supplementary groups as provided by clients. <br/> Apart from '<b>all</b>', any role not explicitly specified is forbidden. To forbid all roles, use '<b>none</b>'. <br/> Roles can also be updated incrementally using '+' and '-' operators (e.g., Use '+dne_ops' to add a role, or '-file_perms' to remove a role) without specifying the full set of roles.</dd> 
<dt><b>gssonly_identification</b></dt> 
<dd>If set to 1, clients for this nodemap are no longer identified based on their NIDs, but instead by the GSS token they are using to authenticate. Consequently, a nodemap with this property set cannot have any NID ranges defined. Any client using the GSS token associated with this nodemap to authenticate is considered part of this nodemap. <br/> Defaults to 0.</dd>
</dl> <dl> 
<dt><b>--value</b><i> VALUE</i></dt> 
<dd>The value to set for the property. Should be 0 or 1 for admin and trusted. The use of both <b>--property</b><i> PROPERTY_NAME</i><b>=</b><i>VALUE</i> and <b>--value</b><i> VALUE</i> is invalid.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Commands illustrating how to modify nodemap properties:</p>
<pre><b># lctl nodemap_modify --name remotesite --property trusted --value 1</b>
<b># lctl nodemap_modify --name remotesite --property admin --value 1</b>
<b># lctl nodemap_modify --name remotesite --property map_mode --value uid</b>
<b># lctl nodemap_modify --name remotesite --property rbac=all</b>
<b># lctl nodemap_modify --name remotesite --property rbac=+hsm_ops,-file_perms</b>
<b># lctl nodemap_modify --name remotesite --property rbac=-immutable_flags</b>
<b># lctl nodemap_modify --name othersite --property squash_uid --value 101</b>
</pre> <h2>AVAILABILITY</h2>
<p><b>lctl nodemap_modify</b> is part of the <b>lustre</b>(7) filesystem package since release 2.6.0</p> <h2>SEE ALSO</h2>
<p><b>lustre</b>(7), <b>mdt.enable_foreign_dir</b>(4), <b>mdt.enable_remote_dir</b>(4), <b>mdt.identity_upcall</b>(4), <b>lctl-nodemap-activate</b>(8), <b>lctl-nodemap-add-idmap</b>(8), <b>lctl-nodemap-add-offset</b>(8), <b>lctl-nodemap-add-range</b>(8), <b>lctl-nodemap-del</b>(8), <b>lctl-nodemap-del-idmap</b>(8), <b>lctl-nodemap-del-offset</b>(8), <b>lctl-nodemap-del-range</b>(8), <b>lctl-nodemap-new</b>(8)</p>

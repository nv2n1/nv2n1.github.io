---
title: "ganesha-export-config(8)"
name: "ganesha-export-config"
section: "8"
letter: "g"
url: "/docs/linux/man/8-ganesha-export-config/"
description: "ganesha-export-config – NFS Ganesha Export Configuration File"
---

<p>ganesha-export-config – NFS Ganesha Export Configuration File</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/ganesha/ganesha.conf</code></pre><h2>DESCRIPTION</h2>
<p>NFS-Ganesha obtains configuration data from the configuration file:</p> <p>/etc/ganesha/ganesha.conf</p><p>This file lists NFS-Ganesha Export block config options.</p> <h3>EXPORT PERMISSIONS</h3>
<p>These options are all &quot;export permissions&quot; options, and are available in EXPORT_DEFAULTS {}, EXPORT {} and CLIENT {} blocks.</p>
<p>These options will all be dynamically updateable.</p> <dl> 
<dt><b>Access_Type(enum, default None)</b></dt> 

</dl> <dl> 
<dt><b>Possible values:</b></dt> 
<dd>None, RW, RO, MDONLY, MDONLY_RO</dd>
</dl>
<dl> 
<dt><b>Protocols(enum list, default none)</b></dt> 

</dl> <dl> 
<dt><b>Possible values:</b></dt> 
<dd>3, 4, NFS3, NFS4, V3, V4, NFSv3, NFSv4, 9P</dd>
</dl>
<p>Transports(enum list, values [UDP, TCP, RDMA], default [UDP, TCP])</p>
<p>Anonymous_uid(anonid, range INT32_MIN to UINT32_MAX, default -2)</p>
<p>Anonymous_gid(anonid, range INT32_MIN to UINT32_MAX, default -2)</p> <dl> 
<dt><b>SecType(enum list, default [none, sys])</b></dt> 

</dl> <dl> 
<dt><b>Possible values:</b></dt> 
<dd>none, sys, krb5, krb5i, krb5p</dd>
</dl>
<p>PrivilegedPort(bool, default false)</p>
<p>Manage_Gids(bool, default false)</p> <dl> 
<dt><b>Squash(enum, default root_sqaush)</b></dt> 

</dl> <dl> 
<dt><b>Possible values:</b></dt> 
<dd>root, root_squash, rootsquash, rootid, root_id_squash, rootidsquash, all, all_squash, allsquash, all_anomnymous, allanonymous, no_root_squash, none, noidsquash</dd>
</dl>
<p>Each line of defaults above are synonyms</p><p><b>NFS_Commit(bool, default false)</b></p> <dl> 
<dt><b>Delegations(enum, default None)</b></dt> 

</dl> <dl> 
<dt><b>Possible values:</b></dt> 
<dd>None, read, write, readwrite, r, w, rw</dd>
</dl>
<h3>CLIENT {}</h3>
<p>CLIENT blocks are used in EXPORT_DEFAULTS {}, EXPORT {}, and PSEUDOFS {} blocks.</p>
<p>Each CLIENT block provides a list of clients and the permissions granted those clients. These blocks form an ordered &quot;access control list&quot; for the export. If no client block matches for a particular client, then the permissions in the EXPORT {} block will be used (and if any permissions are not set between the CLIENT and the EXPORT, then the permissions set in EXPORT_DEFAULTS will be used and if still not set, then the code default will be used.</p>
<p>If an EXPORT does not have any CLIENT blocks then the list of CLIENT blocks in EXPORT_DEFAULTS (if any) will be used. No matter the source of the CLIENT blocks, if the client matches none, then the permissions in the EXPORT will be applied next.</p>
<p>To override a restrictive default client list with &quot;everyone&quot; a non-empty client list would have to be specified. Clients = &quot;*&quot; would do the trick.</p>
<p>Even when a CLIENT block matches a client, if a particular export permission is not explicit in that CLIENT block, the permission specified in the EXPORT block will be used, or if not specified there, from the EXPORT_DEFAULTS block, and if not specified there, the permission will default to the default code value noted in the permission option descriptions above.</p>
<p>Note that when the CLIENT blocks are processed on config reload, a new client access list is constructed and atomically swapped in. This allows adding, removing, and re-arranging clients as well as changing the access for any give client.</p>
<p>CLIENT blocks use all the EXPORT PERMISSIONS options (except PSEUDOFS CLIENT blocks which are limited to the same options the PSEUDOFS block is allowed) plus:</p> <dl> 
<dt><b>HA_Proxy_Protocol(enum, default any)</b></dt> 

</dl> <dl> 
<dt><b>Possible values:</b></dt> 
<dd>with_ha_proxy, without_ha_proxy, any</dd>
</dl>
<dl> 
<dt><b>Clients(client list, empty)</b></dt> 
<dd>Client list entries can take on one of the following forms. This parameter may be repeated to extend the list.</dd>
</dl> <p>* Match any client @name Netgroup name x.x.x.x/y IPv4 network address, IPv6 addresses are also allowed</p>
<p>but the format is too complex to show here</p>
<dl> 
<dt><b>wildcarded If the string contains at least one ? or *</b></dt> 
<dd>character (and is not simply &quot;*&quot;), the string is used to pattern match host names. Note that [] may also be used, but the pattern MUST have at least one ? or *</dd> 
<dt><b>hostname Match a single client (match is by IP address, all</b></dt> 
<dd>addresses returned by getaddrinfo will match, the getaddrinfo call is made at config parsing time)</dd>
</dl>
<p>IP address Match a single client</p>
<p>Any option not set in the client or export block are taken from the EXPORT_DEFAULTS block. For example, below are few scenarios: 1.If protocols=3 set in Export_Defaults block and protocols=4 set in CLIENT block of the export, then export can only be mounted via NFSv4 from client and not using NFSv3. 2.If protocols=4 set in Export_Defaults, protocols=3 set in CLIENT block of the export, then that client can mount the export using only NFSv3 3.If protocol=3,4 set in Export_Defaults, protocol=4 set in CLIENT block of the export, then that client can mount the export using only NFSv4.</p>
<p>If protocol not set in CLIENT block then export options will be set using Export_Defaults protocols.</p> <h3>EXPORT_DEFAULTS {}</h3>
<p>All the EXPORT PERMISSIONS options plus:</p>
<p><b>Attr_Expiration_Time(int32, range -1 to INT32_MAX, default 60)</b></p> <dl> 
<dt><b>CLIENT (optional)</b></dt> 
<dd>See the <b>CLIENT {}</b> block description. There may be any number of these.</dd>
</dl><h3>EXPORT_DEFAULTS { CLIENT {} }</h3>
<p>See the <b>CLIENT {}</b> block description.</p> <h3>EXPORT {}</h3>
<p>All options below are dynamically changeable with config update unless specified below. This block may be repeated to define multiple exports.</p>
<p>All the EXPORT_PERMISSIONS plus:</p> <dl> 
<dt><b>Export_id (required):</b></dt> 
<dd>An identifier for the export, must be unique and between 0 and 65535. If Export_Id 0 is specified, Pseudo must be the root path (/). <p>Export_id is not dynamic per se, changing it essentially removes the old export and introduces a new export.</p> </dd> 
<dt><b>Path (required)</b></dt> 
<dd>The directory in the exported file system this export is rooted on (may be ignored for some FSALs). It need not be unique if Pseudo and/or Tag are specified. <p>Note that if it is not unique, and the core option mount_path_pseudo is not set true, a v3 mount using the path will ONLY be able to access the first export configured. To access other exports the Tag option would need to be used.</p> <p>This option is NOT dynamically updateable since it fundamentally changes the export. To change the path exported, export_id should be changed also.</p> </dd> 
<dt><b>Pseudo (required v4)</b></dt> 
<dd>This option specifies the position in the Pseudo Filesystem this export occupies if this is an NFS v4 export. It must be unique. By using different Pseudo options, the same Path may be exported multiple times. <p>This option is used to place the export within the NFS v4 Pseudo Filesystem. This creates a single name space for NFS v4. Clients may mount the root of the Pseudo Filesystem and navigate to exports. Note that the Path and Tag options are not at all visible to NFS v4 clients.</p> <p>Export id 0 is automatically created to provide the root and any directories necessary to navigate to exports if there is no other export specified with Pseudo = /;. Note that if an export is specified with Pseudo = /;, it need not be export id 0. Specifying such an export with FSAL { name = PSEUDO; } may be used to create a Pseudo Filesystem with specific options. Such an export may also use other FSALs (though directories to reach exports will ONLY be automatically created on FSAL PSEUDO exports).</p> <p>This option is dynamically changeable and changing it will move the export within the pseudo filesystem. This may be disruptive to clients. Note that if the mount_path_pseudo NFS_CORE_PARAM option is true, the NFSv3 mount path will also change (that should not be disruptive to clients that have the export mounted).</p> </dd> 
<dt><b>Tag (no default)</b></dt> 
<dd>This option allows an alternative access for NFS v3 mounts. The option MUST not have a leading /. Clients may not mount subdirectories (i.e. if Tag = foo, the client may not mount foo/baz). By using different Tag options, the same Path may be exported multiple times. <p>This option is not dynamically updatable.</p> </dd> 
<dt><b>Filesystem_id(fsid, format is uint64.uint64, default unused)</b></dt> 
<dd>This option allows overriding the filesystem ID provided by the underlying filesystem. Use of this option is discouraged, It will not work if VFS or GPFS is exporting a filesystem that has other filesystems mounted on sub-directories and exported with the same export. <p>This option is not dynamically updateable.</p> </dd> 
<dt><b>Read_Access_Check_Policy(enum, values [pre, post, all], default pre)</b></dt> 
<dd>Whether to run permission check for read before sending the read to the FSAL, after getting the read response from the FSAL, or both before and after. This allows to optimize performance for failure flow by always checking access before sending the read, or to optimize performance for success path by storing access check result in the FSAL cache during the read and perform the access check after the read (requires the FSAL implementation to support it, so should only be used with supported FSALs). It also allow to optimize for security by running permission check both before and after.</dd> 
<dt><b>MaxRead (64*1024*1024)</b></dt> 
<dd>The maximum read size on this export</dd> 
<dt><b>MaxWrite (64*1024*1024)</b></dt> 
<dd>The maximum write size on this export</dd> 
<dt><b>PrefRead (64*1024*1024)</b></dt> 
<dd>The preferred read size on this export. Note that some older nfs client (e.g. libnfs 1.x) would not handle well for large preferred read size. If so, please try to decrease this size (usually less than 1M is suitable for older nfs client).</dd> 
<dt><b>PrefWrite (64*1024*1024)</b></dt> 
<dd>The preferred write size on this export. Note that some older nfs client (e.g. libnfs 1.x) would not handle well for large preferred write size. If so, please try to decrease this size (usually less than 1M is suitable for older nfs client).</dd> 
<dt><b>PrefReaddir (16384)</b></dt> 
<dd>The preferred readdir size on this export</dd> 
<dt><b>MaxOffsetWrite (INT64_MAX)</b></dt> 
<dd>Maximum file offset that may be written Range is 512 to UINT64_MAX</dd> 
<dt><b>MaxOffsetRead (INT64_MAX)</b></dt> 
<dd>Maximum file offset that may be read Range is 512 to UINT64_MAX</dd>
</dl><p>DisableReaddirPlus(bool, default false)</p> <dl> 
<dt><b>DisableDirChaching(bool, default false)</b></dt> 
<dd>One can disable directory chaching using this option. Default value is enable directory chaching which helps in better performance for readdir operation. For highly changing export (outside of NFS workload) or where FSAL is recommending not to use directory chaching (like CEPH), then one can use this option to disable it.</dd>
</dl><p>Trust_Readdir_Negative_Cache(bool, default false)</p>
<p>The following options may have limits on dynamic effect</p> <dl> 
<dt><b>UseCookieVerifier(bool, default true)</b></dt> 
<dd>Updating UseCookieVerifier while a readdir is in progress may result in unexpected behavior.</dd> 
<dt><b>Disable_ACL(bool, default false)</b></dt> 
<dd>Disable_ACL is processed at create_export time currently which makes it effectively a static option.</dd>
</dl><p>Security_Label(bool, default false)</p> <dl> 
<dt><b>Attr_Expiration_Time(int32, range -1 to INT32_MAX, default 60)</b></dt> 
<dd>Attr_Expiration_Time is evaluated when an MDCACHE entry is created, so the dynamic effect of this option may be constrained to new entries.</dd> 
<dt><b>CLIENT (optional)</b></dt> 
<dd>See the <b>CLIENT {}</b> block description. There may be any number of these.</dd> 
<dt><b>FSAL (required)</b></dt> 
<dd>See the <b>EXPORT { FSAL {} }</b> block. <p>The FSAL for an export can not be changed dynamically. In order to change the FSAL, a new export must be created.</p> <p>At this time, no FSAL actually supports any updatable options.</p> </dd>
</dl><h3>EXPORT { CLIENT {} }</h3>
<p>See the <b>CLIENT {}</b> block description.</p> <h3>EXPORT { FSAL {} }</h3>
<p>NFS-Ganesha supports the following FSALs: <b>Ceph</b> <b>Gluster</b> <b>GPFS</b> <b>PROXY_V3</b> <b>PROXY_V4</b> <b>RGW</b> <b>VFS</b> <b>XFS</b> <b>LUSTRE</b> <b>LIzardFS</b> <b>KVSFS</b></p>
<p>Refer to individual FSAL config file for list of config options.</p>
<p>The FSAL blocks generally are less updatable</p> <h3>PSEUDOFS {}</h3>
<p>This block allows specifying some options for the pseudofs root export. It is very similar to an EXPORT block, except only the following options may be specified. CLIENT blocks may be used just like an EXPORT block, however, they are also limited to the same options. Same is applicable to QOS_BLOCK.</p>
<p>This is basically a shortcut rather than having to fill out options in an EXPORT block. Note that Path, Pseudo, and Export_Id are not included as those values will be fixed (&quot;/&quot; for the paths, and 0 for Export_Id). Other options that don't make sense for the pseudofs root are also not allowed.</p>
<p>An empty PSEUDOFS {} block will produce the same default pseudofs root export as generated if no pseudofs root export is otherwise specified.</p>
<p>This block is most useful to override a restrictive CLIENT list in EXPORT_DEFAULTS {}.</p>
<p>These options will all be dynamically updateable.</p> <dl> 
<dt><b>Access_Type(enum, default MDONLY_RO)</b></dt> 

</dl> <dl> 
<dt><b>Possible values:</b></dt> 
<dd>None, MDONLY_RO</dd>
</dl>
<p>Transports(enum list, values [UDP, TCP, RDMA], default [TCP])</p> <dl> 
<dt><b>SecType(enum list, default [none, sys, krb5, krb5i, krb5p])</b></dt> 

</dl> <dl> 
<dt><b>Possible values:</b></dt> 
<dd>none, sys, krb5, krb5i, krb5p</dd>
</dl>
<p>PrivilegedPort(bool, default false)</p> <dl> 
<dt><b>Export_id(uint16, range 0 to UINT16_MAX, default 0)</b></dt> 
<dd>An identifier for the export, must be unique and between 0 and 65535. <p>Export_id is not dynamic per se, changing it essentially removes the old export and introduces a new export.</p> </dd> 
<dt><b>Filesystem_id(fsid, format is uint64.uint64, default 152.152)</b></dt> 
<dd>Unlike standard exports, there is no underlying filesystem to get an ID from, so this option is important, however the default value may be used so it need not be specified. <p>This option is not dynamically updateable.</p> </dd>
</dl><p>DisableReaddirPlus(bool, default false)</p>
<p>Trust_Readdir_Negative_Cache(bool, default false)</p>
<p>The following options may have limits on dynamic effect</p> <dl> 
<dt><b>UseCookieVerifier(bool, default true)</b></dt> 
<dd>Updating UseCookieVerifier while a readdir is in progress may result in unexpected behavior.</dd>
</dl><h3>EXPORT { QOS_BLOCK {} }</h3>
<p>This is optional : Refer ManPage(8) ganesha-qos-config</p> <h3>PSEUDOFS { QOS_BLOCK {} }</h3>
<p>This is optional : Refer ManPage(8) ganesha-qos-config</p> <h3>PSEUDOFS { CLIENT {} }</h3>
<p>See the <b>CLIENT {}</b> block description but note that beyond the Clients and HA_Proxy_Protocol options that works as described, the other options available are as for the PSEUDOFS {} block.</p>
<p>If it is desired to override a restrictive CLIENT list in EXPORT_DEFAULTS, the following PSEUDOFS could be defined that will give all clients the default access to the pseudofs root that otherwise would have been granted if EXPORT_DEFAULTS was not used.</p> <dl> 
<dt><b>PSEUDOFS {</b></dt> 

</dl> <dl> 
<dt><b>CLIENT {</b></dt> 
<dd>Clients = <pre>*</pre> ;</dd>
</dl>
<p>}</p><p>}</p> <h2>DISCUSSION</h2>
<p>The EXPORT blocks define the file namespaces that are served by NFS-Ganesha.</p>
<p>In best practice, each underlying filesystem has a single EXPORT defining how that filesystem is to be shared, however, in some cases, it is desirable to sub-divide a filesystem into multiple exports. The danger when this is done is that rogue clients may be able to spoof file handles and access portions of the filesystem not intended to be accessible to that client.</p>
<p>Some FSALs (currently FSAL_VFS, FSAL_GPFS, FSAL_XFS, and FSAL_LUSTRE) are built to support nested filesystems, for example:</p> <p>/export/fs1 /export/fs1/some/path/fs2</p><p>In this case, it is possible to create a single export that exports both filesystems. There is a lot of complexity of what can be done there.</p>
<p>In discussions of filesystems, btrfs filesystems exported by FSAL_VFS may have subvolumes. Starting in NFS-Ganesha V4.0 FSAL_VFS treats these as separate filesystems that are integrated with all the richness of FSAL_VFS exports.</p>
<p>Another significant FSAL from an export point of view is FSAL_PSEUDO. This is used to build glue exports to build the unified NFSv4 name space. This name space may also be used by NFSv3 by setting the NFS_CORE_PARAM option:</p> <p>mount_path_pseudo = TRUE;</p><p>If no FSAL_PSEUDO export is explicitly defined, and there is no EXPORT with:</p> <p>Pseudo = &quot;/&quot;;</p><p>NFS-Ganesha will build a FSAL_PSEUDO EXPORT with this Pseudo Path using Export_Id = 0. This automatic EXPORT may be replaced with an explicit EXPORT which need not have Export_Id = 0, it just must have Pseudo = &quot;/&quot; and Protocols = 4.</p>
<p>In building the Pseudo Filesystem, there is a subtle gotcha. Since NFSv4 clients actually mount the root of the Pseudo Filesystem and then use LOOKUP to traverse into the actual directory the sysadmin has mounted from the client, any EXPORTs from &quot;/&quot; to the desired EXPORT MUST have Protocols = 4 specified either in EXPORT_DEFAULTS {}, EXPORT {}, or EXPORT { CLIENT {} }. This is to assure that the client is allowed to traverse each EXPORT.</p>
<p>If Mount_Path_Pseudo = TRUE is being used and an export is desired to be NFSv3 only, Protocols = 3 MUST be specified in the EXPORT {} block. If Protocols is not specified in the EXPORT {} block and is only specified in an EXPORT { CLIENT {} } block, then that export will still be mounted in the Pseudo Filesystem but might not be traversable. Thus if the following two filesystems are exported:</p> <p>/export/fs1 /export/fs1/some/path/fs2</p><p>And the EXPORTs look something like this:</p> <p>EXPORT {</p>
<p>Export_Id = 1; Path = /export/fs1; Pseudo = /export/fs1;</p><p>FSAL {</p> <p>Name = VFS;</p><p>}</p>
<p>CLIENT {</p> <p>Clients=&quot;*&quot;; Protocols=3;</p><p>}</p>
<p>}</p>
<p>EXPORT {</p> <p>Export_Id = 1; Path = /export/fs1/some/path/fs2; Pseudo = /export/fs1/some/path/fs2;</p><p>FSAL {</p> <p>Name = VFS;</p><p>}</p>
<p>CLIENT {</p> <p>Clients=&quot;*&quot;; Protocols=3,4;</p><p>}</p>
<p>}</p>
<p>NFSv4 clients will not be able to access /export/fs1/some/path/fs2. The correct way to accomplish this is:</p> <p>EXPORT {</p> <p>Export_Id = 1; Path = /export/fs1; Pseudo = /export/fs1; Protocols=3;</p>
<dl> 
<dt><b>FSAL</b></dt> 

</dl> <dl> 
<dt><b>{</b></dt> 
<dd>Name = VFS;</dd>
</dl>
<p>}</p>
<p>}</p>
<p>Note that an EXPORT { CLIENT {} } block is not necessary if the default export permissions are workable.</p>
<p>Note that in order for an EXPORT to be usable with NSFv4 it MUST either have Protocols = 4 specified in the EXPORT block, or the EXPORT block must not have the Protocols option at all such that it defaults to 3,4,9P. Note though that if it is not set and EXPORT_DEFAULTS just has Protocols = 3; then even though the export is mounted in the Pseudo Filesystem, it will not be accessible and the gotcha discussed above may be in play.</p> <h2>CONFIGURATION RELOAD</h2>
<p>In addition to the LOG {} configuration, EXPORT {} config is the main configuration that can be updated while NFS-Ganesha is running by issuing a SIGHUP.</p>
<p>This causes all EXPORT and EXPORT_DEFAULTS blocks to be reloaded. NFS-Ganesha V4.0 and later have some significant improvements to this since it was introduced in NFS-Ganesha V2.4.0. V2.8.0 introduced the ability to remove EXPORTs via SIGHUP configuration reload.</p>
<p>Significantly how things work now is:</p>
<p>On SIGHUP all the EXPORT and EXPORT_DEFAULTS blocks are re-read. There are three conditions that may occur:</p> <p>An export may be added An export may be removed An export may be updated</p><p>A note on Export_Id and Path. These are the primary options that define an export. If Export_Id is changed, the change is treated as a remove of the old Export_Id and an addition of the new Export_Id. Path can not be changed without also changing Export_Id. The Tag and Pseudo options that also contribute to the uniqueness of an EXPORT may be changed.</p>
<p>Any removed exports are removed from the internal tables and if they are NFSv4 exports, unmounted from the Pseudo Filesystem, which will then be re-built as if those exports had not been present.</p>
<p>Any new exports are added to the internal tables, and if the export is an NFSv4 export, they are mounted into the Pseudo Filesystem.</p>
<p>Any updated exports will be modified with the least disruption possible. If the Pseduo option is changed, the export is unmounted from the Pseduo Filesystem in it's original location, and re-mounted in it's new location. Other options are updated atomically, though serially, so for a short period of time, the options may be mixed between old and new. In most cases this should not cause problems. Notably though, the CLIENT blocks are processed to form a new access control list and that list is atomically swapped with the old list. If the Protocols for an EXPORT are changed to include or remove NFSv4, the Pseduo Filesystem will also be updated.</p>
<p>Note that there is no pause in operations other than a lock being taken when the client list is being swapped out, however the export permissions are applied to an operation once. Notably for NFSv4, this is on a PUTFH or LOOKUP which changes the Current File Handle. As an example, if a write is in progress, having passed the permission check with the previous export permissions, the write will complete without interruption. If the write is part of an NFSv4 COMPOUND, the other operations in that COMPOUND that operate on the same file handle will also complete with the previous export permissions.</p>
<p>An update of EXPORT_DEFAULTS changes the export options atomically. These options are only used for those options not otherwise set in an EXPORT {} or CLIENT {} block and are applied when export permissions are evaluated when a new file handle is encountered.</p>
<p>The FSAL { Name } may not be changed and FSALs offer limited support for changing any options in the FSAL block. Some FSALs may validate and warn if any options in the FSAL block are changed when such a change is not supported.</p> <h2>SEE ALSO</h2>
<p>ganesha-config(8) ganesha-rgw-config(8) ganesha-vfs-config(8) ganesha-lustre-config(8) ganesha-xfs-config(8) ganesha-gpfs-config(8) ganesha-9p-config(8) ganesha-proxy-config(8) ganesha-ceph-config(8) ganesha-qos-config(8)</p>

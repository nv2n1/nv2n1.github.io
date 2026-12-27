---
title: "ocf_heartbeat_smb-share(7)"
name: "ocf_heartbeat_smb-share"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_smb-share/"
description: "ocf_heartbeat_smb-share – Manages samba shares on the fly"
---

<p>ocf_heartbeat_smb-share – Manages samba shares on the fly</p> <h2>SYNOPSIS</h2>
<pre><code>smb-share [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This RA is used to control samba shares on the fly. For adding and removing samba shares no restart of the samba daemon is needed. This is the equivalent of the exportfs RA which is used for nfs shares.</p>
<p>For this RA to work as expected you need a cloned samba daemon which have to be startet before. After this RA manages config snippets placed in the filesystem and after a fence of that node these snippets will still located there you will have to use a tmpfs mount for this. Also you need a basic smb.conf file in which all global parameters an permanent shares should be placed. Within this smb.conf also you must put a line in the global section like this:</p>
<p>include = /etc/samba/conf.d/pacemaker-includes.conf</p>
<p>The filename can be changed by setting the parameter includesfile. Every share created by this RA will create a new file located in:</p>
<p>/etc/samba/conf.d/</p>
<p>This directory also can be changed by setting the RA parameter confd.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>share</b></p>
<p>Set the name of a windows share which should be added to Samba example name &quot;myshare&quot; resulting in [myshare].</p><p>(unique, required, string, no default)</p> <p><b>path</b></p>
<p>Set the path to share for cifs clients. example path &quot;/srv/data/myshare&quot;.</p><p>(unique, optional, string, no default)</p> <p><b>hosts_allow</b></p>
<p>This parameter is a comma, space, or tab delimited set of hosts which are permitted to access a service.</p><p>(optional, string, no default)</p> <p><b>browseable</b></p>
<p>This controls whether this share is seen in the list of available shares in a net view and in the browse list.</p><p>(optional, string, no default)</p> <p><b>writeable</b></p>
<p>Inverted synonym for read only.</p><p>(optional, string, no default)</p> <p><b>read_only</b></p>
<p>This option can be used to turn the writing backends tdb, tdb2, and ldap into read only mode. This can be useful e.g. in cases where a pre-filled database exists that should not be extended automatically.</p><p>(optional, string, no default)</p> <p><b>guest_ok</b></p>
<p>If this parameter is yes for a service, then no password is required to connect to the service. Privileges will be those of the guest account.</p><p>(optional, string, no default)</p> <p><b>directory_mask</b></p>
<p>This parameter is the octal modes which are used when converting DOS modes to UNIX modes when creating UNIX directories.</p><p>(optional, string, no default)</p> <p><b>create_mask</b></p>
<p>When a file is created, the necessary permissions are calculated according to the mapping from DOS modes to UNIX permissions, and the resulting UNIX mode is then bit-wise ANDed with this parameter. This parameter may be thought of as a bit-wise MASK for the UNIX modes of a file.</p><p>(optional, string, no default)</p> <p><b>printable</b></p>
<p>If this parameter is yes, then clients may open, write to and submit spool files on the directory specified for the service.</p><p>(optional, string, no default)</p> <p><b>valid_users</b></p>
<p>This is a list of users that should be allowed to login to this service. Names starting with @, + and &amp; are interpreted using the same rules as described in the invalid users parameter.</p><p>(optional, string, no default)</p> <p><b>force_user</b></p>
<p>This specifies a UNIX user name that will be assigned as the default user for all users connecting to this service. This is useful for sharing files.</p><p>(optional, string, no default)</p> <p><b>force_group</b></p>
<p>This specifies a UNIX group name that will be assigned as the default primary group for all users connecting to this service. This is useful for sharing files by ensuring that all access to files on service will use the named group for their permissions checking.</p><p>(optional, string, no default)</p> <p><b>extraopt</b></p>
<p>This option can be used to define an additional key = value pair. In this parameter also a semicolon could be placed. Need to set e.g somthinspecial = value</p><p>(optional, string, no default)</p> <p><b>extraopt_list</b></p>
<p>This option can be used to define multiple additional key = value pairs. Define the list of element semicolon separated. e.g somethingspecial = value;one more = value2</p><p>(optional, string, no default)</p> <p><b>outfile</b></p>
<p>Set the path and filename where the snipped should be written. example &quot;/etc/samba/conf.d/myshare.inc&quot;.</p><p>(unique, required, string, no default)</p> <p><b>confd</b></p>
<p>Set the path where the includes will be written. This folder have to be a tmpfs mount This defaults to &quot;/etc/samba/conf.d&quot;.</p><p>(optional, string, default &quot;/etc/samba/conf.d&quot;)</p> <p><b>includesfile</b></p>
<p>Set the path and filename in which the include should be placed. example includesfile &quot;/etc/samba/conf.d/pacemaker-includes.conf&quot;. This option manages the include= parameter within this file</p><p>(optional, string, default &quot;/etc/samba/conf.d/pacemaker-includes.conf&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 20s. Suggested interval: 10s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 10s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 20s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a smb-share resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_smb-share ocf:heartbeat:smb-share \
  params \
    share=<i>string</i> \
    outfile=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a smb-share resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_smb-share ocf:heartbeat:smb-share \
  share=<i>string</i> \
  outfile=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>

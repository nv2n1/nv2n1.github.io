---
title: "slapo-homedir(5)"
name: "slapo-homedir"
section: "5"
letter: "s"
url: "/docs/linux/man/5-slapo-homedir/"
description: "slapo-homedir – Home directory provisioning overlay"
---

<p>slapo-homedir – Home directory provisioning overlay</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/ldap/slapd.conf</code></pre><h2>DESCRIPTION</h2>
<p>The <b>homedir</b> overlay causes <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) to notice changes involving RFC-2307bis style user-objects and make appropriate changes to the local filesystem. This can be performed on both master and replica systems, so it is possible to perform remote home directory provisioning.</p> <h2>CONFIGURATION</h2>
<p>Both slapd.conf and back-config style configuration is supported.</p>
<dl> 
<dt><b>overlay homedir</b></dt> 
<dd>This directive adds the homedir overlay to the current database, or to the frontend, if used before any database instantiation; see <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) for details.</dd> 
<dt><b>homedir-skeleton-path &lt;pathname&gt;</b></dt> 
 
<dt><b>olcSkeletonPath: pathname</b></dt> 
<dd>These options set the path to the skeleton account directory. (Generally, /etc/skel) Files in this directory will be copied into newly created home directories. Copying is recursive and handles symlinks and fifos, but will skip most specials.</dd> 
<dt><b>homedir-min-uidnumber &lt;user id number&gt;</b></dt> 
 
<dt><b>olcMinimumUidNumber: number</b></dt> 
<dd>These options configure the minimum userid to use in any home directory attempt. This is a basic safety measure to prevent accidentally using system accounts. See REPLICATION for more flexible options for selecting accounts.</dd> 
<dt><b>homedir-regexp &lt;regexp&gt; &lt;path&gt;</b></dt> 
 
<dt><b>olcHomedirRegexp: regexp path</b></dt> 
<dd>These options configure a set of regular expressions to use for matching and optionally remapping incoming <b>homeDirectory</b> attribute values to pathnames on the local filesystem. $number expansion is supported to access values captured in parentheses. <p>For example, to accept any directory starting with home and use it verbatim on the local filesystem:</p> <p><b>homedir-regexp ^(/home/[-_/a-z0-9]+)$ $1</b></p> <p>To match the same set of directories, but create them instead under exporthome, as is popular on Solaris NFS servers:</p> <p><b>homedir-regexp ^(/home/[-_/a-z0-9]+)$ /export$1</b></p> </dd> 
<dt><b>homedir-delete-style style</b></dt> 
 
<dt><b>olcHomedirDeleteStyle: style</b></dt> 
<dd>These options configure how deletes of posixAccount entries or their attributes are handled; valid styles are <b>IGNORE,</b> which does nothing, and <b>DELETE,</b> which immediately performs a recursive delete on the home directory, and <b>ARCHIVE,</b> which archives the home directory contents in a TAR file for later examination. The default is IGNORE. Use with caution. ARCHIVE requires homedir-archive-path to be set, or it functions similar to IGNORE.</dd> 
<dt><b>homedir-archive-path &lt;pathname&gt;</b></dt> 
 
<dt><b>olcHomedirArchivePath: pathname</b></dt> 
<dd>These options specify the destination path for TAR files created by the ARCHIVE delete style.</dd>
</dl> <h2>REPLICATION</h2>
<p>The homedir overlay can operate on either master or replica systems with no changes. See <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) or <b><a href="/docs/linux/man/5-slapd-config/">slapd-config</a></b>(5) for more information on configure syncrepl.</p>
<p>Partial replication (e.g. with filters) is especially useful for providing different provisioning options to different sets of users.</p> <h2>EXAMPLE</h2>
<p>The following LDIF could be used to add this overlay to <b>cn=config</b> (adjust to suit)</p>
 <pre>dn: cn=module{0},cn=config
changetype: modify
add: olcModuleLoad
olcModuleLoad: homedir
dn: olcOverlay=homedir,olcDatabase={1}mdb,cn=config
changetype: add
objectClass: olcOverlayConfig
objectClass: olcHomedirConfig
olcOverlay: homedir
olcSkeletonPath: /etc/skel
olcMinimumUidNumber: 1000
olcHomedirRegexp: ^(/home/[-_/a-z0-9]+)$ /export/$1
olcHomedirDeleteStyle: ARCHIVE
olcHomedirArchivePath: /archive</pre> <h2>BUGS</h2>
<p>DELETE, MOD, and MODRDN operations that remove the unix attributes when delete style is set to DELETE will recursively delete the (regex modified) home directory from the disk. Please be careful when deleting or changing values.</p>
<p>MOD and MODRDN will correctly respond to homeDirectory changes and perform a non-destructive rename() operation on the filesystem, but this does not correctly retry with a recursive copy when moving between filesystems.</p>
<p>The recursive copy/delete/chown/tar functions are not aware of ACLs, extended attributes, forks, sparse files, or hard links. Block and character device archival is non-portable, but should not be an issue in home directories, hopefully.</p>
<p>Copying and archiving may not support files larger than 2GiB on some architectures. Bare POSIX UStar archives cannot support internal files larger than 8GiB. The current tar generator does not attempt to resolve uid/gid into symbolic names.</p>
<p>No attempt is made to try to mkdir() the parent directories needed for a given home directory or archive path.</p>
 <h2>FILES</h2>
<dl> 
<dt>/etc/ldap/slapd.conf</dt> 
<dd>default slapd configuration file</dd> 
<dt>/etc/skel (or similar)</dt> 
<dd>source of new homedir files.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5), <b><a href="/docs/linux/man/5-slapd-config/">slapd-config</a></b>(5), <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8), RFC-2307, RFC-2307bis.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This module was written in 2009 by Emily Backes for Symas Corporation.</p>

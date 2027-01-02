---
title: "fs(1)"
name: "fs"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs/"
description: "fs – Introduction to the fs command suite"
---

<p>fs – Introduction to the fs command suite</p> <h2>DESCRIPTION</h2>
<p>The commands in the <b>fs</b> command suite constitute the main administrative interface to the Cache Manager on an AFS client machine, which is responsible for fetching AFS data from file server machines on behalf of applications running on the client machine.</p>
<p>There are several categories of commands in the <b>fs</b> command suite:</p>
<ul> <li>Commands to set and report how the Cache Manager interacts with server machines: <b>fs checkservers</b>, <b>fs getcellstatus</b>, <b>fs getcrypt</b>, <b>fs getserverprefs</b>, <b>fs getverify</b>, <b>fs listcells</b>, <b>fs newcell</b>, <b>fs setcbaddr</b>, <b>fs setcell</b>, <b>fs setcrypt</b>, <b>fs setserverprefs</b>, <b>fs setverify</b>, <b>fs sysname</b>, <b>fs uuid</b>, and <b>fs wscell</b>.</li> <li>Commands to administer access control lists (ACLs): <b>fs cleanacl</b>, <b>fs copyacl</b>, <b>fs getcalleraccess</b>, <b>fs listacl</b>, and <b>fs setacl</b>.</li> <li>Commands to administer server machines, volumes or partitions that house a given file or directory: <b>fs diskfree</b>, <b>fs examine</b>, <b>fs getfid</b>, <b>fs listquota</b>, <b>fs quota</b>, <b>fs setquota</b>, <b>fs setvol</b>, <b>fs whereis</b>, and <b>fs whichcell</b>.</li> <li>Commands to administer the local client cache and related information: <b>fs bypassthreshold</b>, <b>fs checkvolumes</b>, <b>fs cscpolicy</b>, <b>fs flush</b>, <b>fs flushall</b>, <b>fs flushvolume</b>, <b>fs getcacheparms</b>, <b>fs listaliases</b>, <b>fs newalias</b>, and <b>fs setcachesize</b>.</li> <li>Commands to administer volume mount points: <b>fs lsmount</b>, <b>fs mkmount</b>, and <b>fs rmmount</b>.</li> <li>Commands to control monitoring and tracing: <b>fs debug</b>, <b>fs memdump</b>, <b>fs messages</b>, <b>fs minidump</b>, <b>fs monitor</b>, <b>fs rxstatpeer</b>, <b>fs rxstatproc</b>, and <b>fs trace</b>.</li> <li>A command to administer the Cache Manager's interaction with other file systems: <b>fs exportafs</b>.</li> <li>Commands to obtain help: <b>fs apropos</b> and <b>fs help</b>.</li> <li>A command to display the OpenAFS command suite version: <b>fs version</b>.</li>
</ul>
<p>The Cache Manager and the fs commands use and maintain the following configuration files:</p>
<dl> 
<dt><i>/etc/openafs/CellServDB</i></dt> 
<dd>Lists the database server machines in the local cell and any foreign cell to which the administrator wishes to enable AFS access for users working on the machine. The database server machines run the Authentication, Backup, Protection and Volume Location (VL) Server processes, which maintain databases of administrative information. For users to access a cell, its &quot;root.cell&quot; volume must also be mounted in the local cell's AFS file tree.</dd> 
<dt><i>/etc/openafs/ThisCell</i></dt> 
<dd>Defines the machine's cell membership with respect to the AFS command suites and Cache Manager access to AFS data.</dd> 
<dt><i>/etc/openafs/cacheinfo</i></dt> 
<dd>Defines configuration parameters for the cache, including its size and whether it is in memory or on disk.</dd>
</dl>
<p>In addition, the Cache Manager automatically creates files on the cache partition (by default, <i>/usr/vice/cache</i> for caching and tracking files fetched from file server machines.</p>
<p>For more details, see the reference page for each file.</p> <h2>OPTIONS</h2>
<p>The following flag is available on every command in the fs suite. The reference page for each command also lists it, but it is described here in greater detail.</p>
<dl> 
<dt><b>-help</b></dt> 
<dd>Prints a command's online help message on the standard output stream. Do not combine this flag with any of the command's other options; when it is provided, the command interpreter ignores all other options, and only prints the help message.</dd>
</dl> <h2>PRIVILEGE REQUIRED</h2>
<p>The privileges required for fs commands vary more than for other command suites. Pay special attention to the PRIVILEGE REQUIRED section of each command description.</p>
<p>The various types of necessary privilege include:</p>
<ul> <li>Having permissions on a directory's ACL. For example, creating and removing mount points requires &quot;a&quot; (administer), &quot;i&quot; (insert), and &quot;d&quot; (delete) permissions on the ACL of the directory in which the mount point resides.</li> <li>Being logged onto the machine as the local superuser &quot;root&quot;. This is necessary when issuing commands that affect Cache Manager configuration.</li> <li>Belonging to the system:administrators group in the Protection Database.</li> <li>No privilege. Many <b>fs</b> commands simply list information.</li>
</ul> <h2>SEE ALSO</h2>
<p><b>afs_cache</b>(5), <b>CellServDB</b>(5), <b>ThisCell</b>(5) <b>cacheinfo</b>(5), <b>fs_apropos</b>(1), <b>fs_checkservers</b>(1), <b>fs_checkvolumes</b>(1), <b>fs_cleanacl</b>(1), <b>fs_copyacl</b>(1), <b>fs_cscpolicy</b>(1), <b>fs_diskfree</b>(1), <b>fs_examine</b>(1), <b>fs_exportafs</b>(1), <b>fs_flush</b>(1), <b>fs_flushall</b>(1), <b>fs_flushmount</b>(1), <b>fs_flushvolume</b>(1), <b>fs_getcacheparms</b>(1), <b>fs_getcalleraccess</b>(1), <b>fs_getcellstatus</b>(1), <b>fs_getclientaddrs</b>(1), <b>fs_getcrypt</b>(1), <b>fs_getfid</b>(1), <b>fs_getserverprefs</b>(1), <b>fs_getverify</b>(1), <b>fs_help</b>(1), <b>fs_listacl</b>(1), <b>fs_listaliases</b>(1), <b>fs_listcells</b>(1), <b>fs_listquota</b>(1), <b>fs_lsmount</b>(1), <b>fs_memdump</b>(1), <b>fs_messages</b>(1), <b>fs_minidump</b>(1), <b>fs_mkmount</b>(1), <b>fs_monitor</b>(1), <b>fs_newalias</b>(1), <b>fs_newcell</b>(1), <b>fs_quota</b>(1), <b>fs_rmmount</b>(1), <b>fs_rxstatpeer</b>(1), <b>fs_rxstatproc</b>(1), <b>fs_setacl</b>(1), <b>fs_setcachesize</b>(1), <b>fs_setcbaddr</b>(1), <b>fs_setcell</b>(1), <b>fs_setclientaddrs</b>(1), <b>fs_setcrypt</b>(1), <b>fs_setquota</b>(1), <b>fs_setserverprefs</b>(1), <b>fs_setverify</b>(1), <b>fs_setvol</b>(1), <b>fs_storebehind</b>(1), <b>fs_sysname</b>(1), <b>fs_trace</b>(1), <b>fs_whereis</b>(1), <b>fs_whichcell</b>(1), <b>fs_wscell</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>

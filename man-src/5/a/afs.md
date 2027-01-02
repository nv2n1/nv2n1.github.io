---
title: "afs(5)"
name: "afs"
section: "5"
letter: "a"
url: "/docs/linux/man/5-afs/"
description: "afs – Introduction to AFS files"
---

<p>afs – Introduction to AFS files</p> <h2>DESCRIPTION</h2>
<p>A number of files must reside on the local disk of AFS server and client machines. They belong to the following general categories:</p>
<ul> <li><i>Configuration files</i> define configuration parameters for specific server and kernel processes such as the Backup System Tape Coordinator or the Cache Manager.</li> <li><i>Administrative files</i> list information used in administration of server machines, such as a list of privileged users or server encryption keys.</li> <li><i>Cache-related files</i> contain cached data or information about cached data, on client machines.</li> <li><i>Log files</i> contain tracing messages about the operation of a specific process.</li> <li><i>Database files</i> contain database records used to administer the AFS cell.</li> <li><i>Controller files</i> control the behavior of a process.</li> <li><i>Volume header files</i> represent AFS volumes on server partitions.</li>
</ul>
<p>For a description of the format and contents of each file, see its reference page.</p>
<p>Note for Windows users: Some files described in this document possibly do not exist on machines that run a Windows operating system. Also, Windows uses a backslash (&quot;\&quot;) rather than a forward slash (&quot;/&quot;) to separate the elements in a pathname.</p> <h2>SEE ALSO</h2>
<p>Configuration files:</p>
<dl> 
<dt><b>BosConfig</b>(5)</dt> 
 
<dt><b>CellServDB</b>(5)</dt> 
 
<dt><b>NetInfo</b>(5)</dt> 
 
<dt><b>NetRestrict</b>(5)</dt> 
 
<dt><b>ThisCell</b>(5)</dt> 
 
<dt><b>butc</b>(5)</dt> 
 
<dt><b>cacheinfo</b>(5)</dt> 
 
<dt><b>krb.conf</b>(5)</dt> 
 
<dt><b>sysid</b>(5)</dt> 
 
<dt><b>tapeconfig</b>(5)</dt> 
 
<dt><b>uss</b>(5)</dt> 
 
<dt><b>uss_bulk</b>(5)</dt> 

</dl>
<p>Administrative files:</p>
<dl> 
<dt><b>KeyFile</b>(5)</dt> 
 
<dt><b>KeyFileExt</b>(5)</dt> 
 
<dt><b>UserList</b>(5)</dt> 

</dl>
<p>Cache-related files:</p>
<dl> 
<dt><b>afs_cache</b>(5)</dt> 

</dl>
<p>Log files:</p>
<dl> 
<dt><b>AuthLog</b>(5)</dt> 
 
<dt><b>BackupLog</b>(5)</dt> 
 
<dt><b>BosLog</b>(5)</dt> 
 
<dt><b>FileLog</b>(5)</dt> 
 
<dt><b>SalvageLog</b>(5)</dt> 
 
<dt><b>VLLog</b>(5)</dt> 
 
<dt><b>VolserLog</b>(5)</dt> 
 
<dt><b>butc</b>(5)</dt> 
 
<dt><b>fms.log</b>(5)</dt> 

</dl>
<p>Database files:</p>
<dl> 
<dt><b>bdb.DB0</b>(5)</dt> 
 
<dt><b>kaserver.DB0</b>(5)</dt> 
 
<dt><b>kaserverauxdb</b>(5)</dt> 
 
<dt><b>prdb.DB0</b>(5)</dt> 
 
<dt><b>vldb.DB0</b>(5)</dt> 

</dl>
<p>Controller files:</p>
<dl> 
<dt><b>FORCESALVAGE</b>(5)</dt> 
 
<dt><b>NoAuth</b>(5)</dt> 
 
<dt><b>SALVAGE.fs</b>(5)</dt> 
 
<dt><b>salvage.lock</b>(5)</dt> 

</dl>
<p>Volume header files:</p>
<dl> 
<dt><b>afs_volume_header</b>(5)</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>

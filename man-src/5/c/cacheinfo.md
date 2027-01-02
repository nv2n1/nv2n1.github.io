---
title: "cacheinfo(5)"
name: "cacheinfo"
section: "5"
letter: "c"
url: "/docs/linux/man/5-cacheinfo/"
description: "cacheinfo – Defines configuration parameters for the Cache Manager"
---

<p>cacheinfo – Defines configuration parameters for the Cache Manager</p> <h2>DESCRIPTION</h2>
<p>The <i>cacheinfo</i> file defines configuration parameters for the Cache Manager, which reads the file as it initializes.</p>
<p>The file contains a single line of ASCII text and must reside in the <i>/etc/openafs</i> directory. Use a text editor to create it during initial configuration of the client machine; the required format is as follows:</p>

<pre>   &lt;mount&gt;:&lt;cache&gt;:&lt;size&gt;
</pre>
<p>where</p>
<dl> 
<dt>&lt;mount&gt;</dt> 
<dd>Names the local disk directory at which the Cache Manager mounts the AFS namespace. It must exist before the <b>afsd</b> program runs. The conventional value is <i>/afs</i>. Using any other value prevents traversal of pathnames that begin with <i>/afs</i> (such as pathnames to files in foreign cells that do use the conventional name). The <b>-mountdir</b> argument to the <b>afsd</b> command overrides this value.</dd> 
<dt>&lt;cache&gt;</dt> 
<dd>Names the local disk directory to use as a cache. It must exist before the <b>afsd</b> program runs. The standard value is <i>/usr/vice/cache</i>, but it is acceptable to substitute a directory on a partition with more available space. Although the Cache Manager ignores this field when configuring a memory cache, a value must always appear in it. The <b>-cachedir</b> argument to the <b>afsd</b> command overrides this value.</dd> 
<dt>&lt;size&gt;</dt> 
<dd>Specifies the cache size as a number of 1-kilobyte blocks. Larger caches generally yield better performance, but a disk cache must not exceed 90% of the space available on the cache partition (85% for AIX systems), and a memory cache must use no more than 25% of available machine memory. <p>The <b>-blocks</b> argument to the afsd command overrides this value. To reset cache size without rebooting on a machine that uses disk caching, use the <b>fs setcachesize</b> command. To display the current size of a disk or memory cache between reboots, use the <b>fs getcacheparms</b> command.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example cacheinfo file mounts the AFS namespace at <i>/afs</i>, establishes a disk cache in the <i>/usr/vice/cache</i> directory, and defines cache size as 50,000 1-kilobyte blocks.</p>

<pre>   /afs:/usr/vice/cache:50000
</pre> <h2>SEE ALSO</h2>
<p><b>afsd</b>(8), <b>fs_getcacheparms</b>(1), <b>fs_setcachesize</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>

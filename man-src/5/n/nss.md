---
title: "nss(5)"
name: "nss"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nss/"
description: "nss – Name Service Switch configuration file"
---

<p>nss – Name Service Switch configuration file</p> <h2>DESCRIPTION</h2>
<p>Each call to a function which retrieves data from a system database like the password or group database is handled by the Name Service Switch implementation in the GNU C library. The various services provided are implemented by independent modules, each of which naturally varies widely from the other.</p>
<p>The default implementations coming with the GNU C library are by default conservative and do not use unsafe data. This might be very costly in some situations, especially when the databases are large. Some modules allow the system administrator to request taking shortcuts if these are known to be safe. It is then the system administrator's responsibility to ensure the assumption is correct.</p>
<p>There are other modules where the implementation changed over time. If an implementation used to sacrifice speed for memory consumption, it might create problems if the preference is switched.</p>
<p>The <i>/etc/default/nss</i> file contains a number of variable assignments. Each variable controls the behavior of one or more NSS modules. White spaces are ignored. Lines beginning with '#' are treated as comments.</p>
<p>The variables currently recognized are:</p>
<dl> 
<dt><b>NETID_AUTHORITATIVE</b> = <i>TRUE</i>|<i>FALSE</i></dt> 
<dd>If set to TRUE, the NIS backend for the <b><a href="/docs/linux/man/3-initgroups/">initgroups</a></b>(3) function will accept the information from the <i>netid.byname</i> NIS map as authoritative. This can speed up the function significantly if the <i>group.byname</i> map is large. The content of the <i>netid.byname</i> map is used <b>as is</b>. The system administrator has to make sure it is correctly generated.</dd> 
<dt><b>SERVICES_AUTHORITATIVE</b> = <i>TRUE</i>|<i>FALSE</i></dt> 
<dd>If set to TRUE, the NIS backend for the <b><a href="/docs/linux/man/3-getservbyname/">getservbyname</a></b>(3) and <b><a href="/docs/linux/man/3-getservbyname_r/">getservbyname_r</a></b>(3) functions will assume that the <i>services.byservicename</i> NIS map exists and is authoritative, particularly that it contains both keys with /proto and without /proto for both primary service names and service aliases. The system administrator has to make sure it is correctly generated.</dd> 
<dt><b>SETENT_BATCH_READ</b> = <i>TRUE</i>|<i>FALSE</i></dt> 
<dd>If set to TRUE, the NIS backend for the <b><a href="/docs/linux/man/3-setpwent/">setpwent</a></b>(3) and <b><a href="/docs/linux/man/3-setgrent/">setgrent</a></b>(3) functions will read the entire database at once and then hand out the requests one by one from memory with every corresponding <b><a href="/docs/linux/man/3-getpwent/">getpwent</a></b>(3) or <b><a href="/docs/linux/man/3-getgrent/">getgrent</a></b>(3) call respectively. Otherwise, each <b><a href="/docs/linux/man/3-getpwent/">getpwent</a></b>(3) or <b><a href="/docs/linux/man/3-getgrent/">getgrent</a></b>(3) call might result in a network communication with the server to get the next entry.</dd>
</dl> <h2>FILES</h2>
<p><i>/etc/default/nss</i></p> <h2>EXAMPLES</h2>
<p>The default configuration corresponds to the following configuration file:</p>

<pre>NETID_AUTHORITATIVE=FALSE
SERVICES_AUTHORITATIVE=FALSE
SETENT_BATCH_READ=FALSE
</pre><h2>SEE ALSO</h2>
<p><b>nsswitch.conf</b>(5)</p>

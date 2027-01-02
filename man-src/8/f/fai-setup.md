---
title: "fai-setup(8)"
name: "fai-setup"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fai-setup/"
description: "fai-setup – Setup script for Fully Automatic Installation (FAI)"
---

<p>fai-setup – Setup script for Fully Automatic Installation (FAI)</p> <h2>SYNOPSIS</h2>
<pre><code>fai-setup</code></pre><h2>DESCRIPTION</h2>
<p>Fully Automatic Installation (FAI) is used to provide unattended installation of Debian GNU/Linux operating systems with a very flexible class-based system. fai-setup creates the initial NFSROOT directory and the configuration space. It sets up the NFS exports configuration file (/etc/exports), and create the initial fai user that is used for copying over the installation logs to a centralized directory on the server. fai-make-nfsroot(8) is called to create the initial NFS root directory.</p>
<p>fai-setup should be called after each change to /etc/fai/fai.conf.</p> <h2>OPTIONS</h2>
<dl> 
<dt>All options are also passed to fai-make-nfsroot.</dt> 
 
<dt><b>-C CFDIR</b></dt> 
<dd>Use CFDIR as configuration directory. Default is /etc/fai. You can also set the environment variable FAI_ETC_DIR.</dd> 
<dt><b>-e</b></dt> 
<dd>Expert mode. Do not add entries to /etc/export, do not restart the nfs server, and do not add to /var/log/fai/variables.</dd>
</dl> <h2>SEE ALSO</h2>
<p>This program is part of FAI (Fully Automatic Installation). See the FAI manual for more information on how to use fai-setup. The FAI homepage is https://fai-project.org.</p>
<dl> 
<dt><i>fai-make-nfsroot</i>(8), <i><a href="/docs/linux/man/5-exports/">exports</a></i>(5)</dt> 

</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/fai/fai.conf</i></dt> 
<dd>The FAI configuration file.</dd> 
<dt><i>/etc/fai/nfsroot.conf</i></dt> 
<dd>The configuration file for fai-make-nfsroot.</dd> 
<dt><i>/etc/exports</i></dt> 
<dd>The NFS configuration file for exported filesystems.</dd> 
<dt><i>/var/log/fai/variables</i></dt> 
<dd>The script will write the values of FAI_CONFIGDIR and FAI_CONFIG_SRC to this file.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Thomas Lange &lt;lange@cs.uni-koeln.de&gt;</p>

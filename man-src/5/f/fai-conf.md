---
title: "fai.conf(5)"
name: "fai-conf"
section: "5"
letter: "f"
url: "/docs/linux/man/5-fai-conf/"
description: "fai.conf – FAI Configuration"
---

<p>fai.conf – FAI Configuration</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/fai/fai.conf</code></pre><h2>DESCRIPTION</h2>
<p>The configuration for a target host consists of two parts:</p>
<ul> <li>The <i>NFSROOT</i>, a very basic yet complete root file system, which is exported to clients. The NFSROOT is built using <b>fai-make-nfsroot</b>(8).</li> <li>The <i>configuration space</i>, which is loaded as one of the first steps of a FAI run. Several tools and protocols are supported for maintaining and accessing the configuration space. See <b>FAI_CONFIG_SRC</b> below.</li>
</ul>
<p><b>fai.conf</b> defines the essential options to successfully start a FAI run. It must be valid <b><a href="/docs/linux/man/1-bash/">bash</a></b>(1) code. This configuration file is NOT copied into the nfsroot by fai-make-nfsroot.</p> <h2>VARIABLES</h2>
<dl> 
<dt><b>FAI_CONFIG_SRC</b></dt> 
<dd>This variable defines how to access the configuration space. It defines the protocol, the server and the location of the config space. <p>For an initial installation of a client this variable is defined by using fai-chboot(8). If you do a fai softupdate, you can set the value in /etc/fai/fai.conf or by using the option --cspace.</p>  </dd>
</dl>
<p>The following protocols and URL schemes are currently supported:</p>
<ul> <li>NFS: nfs://[server]/&lt;exported directory&gt; <p>If the server is not specified, FAI tries to extract the server name from the nfsroot mount.</p> <p>Example: nfs://faiserver/srv/fai/config</p> </li> <li>Local directory: file://&lt;directory&gt; <p>The directory has to be an absolute path. So, this URL always starts with three slashes like this: file:///</p> </li> <li>Detect directory: detect:// <p>Check several places on a local storage. First check /media/data/config, otherwise use the default when booting an ISO (/var/lib/fai/config).</p> </li> <li>CVS: cvs[+ssh]://&lt;user&gt;@&lt;host&gt;/&lt;cvs root&gt; &lt;module&gt;[=&lt;tag&gt;] <p>The config space is received from a cvs checkout.</p> </li> <li>Subversion: svn[+(file|http|https|ssh)]://[&lt;user&gt;@]&lt;host&gt;/&lt;repository&gt; <p>The config space checked out from a subversion repository using several protocol variants. Checkouts without a user name are also supported.</p> </li> <li>Git: git[+&lt;protocol&gt;]://&lt;git path&gt; <p>You can specify the branch by adding #&lt;branchname&gt; without a whitspace before the #.</p> <p>Example: git+ssh:://user@servername/srv/git/..../fai.git#branchname</p> <p>The config space checked out from a git repository, host can be empty. Also supported is git+http.</p> </li> <li>Mercurial: hg+(http|https)://&lt;hg path&gt;</li> <li>HTTP: (http|https|scp|sftp)://&lt;server&gt;/&lt;filename&gt; where &lt;filename&gt; is a (compressed) tar archive. <p>The config space will be downloaded from the given location via the specified protocol. &lt;filename&gt; will be extracted by ftar(8), and thus needs to have a recognized suffix, such as .tar.gz or tar.xz.</p>   </li>
</ul>
<dl> 
<dt><b>LOGUSER</b> Account name on the install server to save log files and call</dt> 
<dd><b>fai-chboot</b>(8). At the end of an installation, <b>fai</b>(8) may connect to the install server using <b>FAI_LOGPROTO</b> (see below) to store the generated log files and to change the network boot configuration of the target host. By default calling fai-setup(8) will set up ssh access for <b>LOGUSER</b> so the install client can save the log files onto the server. <p>This will not be passed onto the fai clients. To enable this on the fai clients check /srv/fai/config/class/FAIBASE.var to activate the transfer of logfiles to the server.</p> <p>This account should have write permissions for /srv/tftp/fai. For example, you can use write permissions for the group linuxadm. chgrp linuxadm /srv/tftp/fai;chmod g+w /srv/tftp/fai. If the variable is undefined, this feature is disabled.</p>  </dd> 
<dt><b>FAI_LOGPROTO</b> Protocol for saving logs</dt> 
<dd>Supported values are: ssh (default), rsh, ftp and none. This will only be used if also <b>LOGUSER</b> is set. <p>ssh: Use the scp command to copy the log files to the log server.</p> <p>rsh: Use the rcp command to copy the log files to the log server.</p> <p>ftp: This option saves logs to the remote FTP server defined by the $LOGSERVER variable ($SERVER value is used if not set). Connection to the FTP server is done as user $LOGUSER using password $LOGPASSWD. The FTP server log directory is defined in $LOGREMOTEDIR. These variables are also defined in file <br/> 'fai.conf'. You need write access for the $LOGREMOTEDIR on the FTP server. All files in the directory /tmp/fai are copied to the FTP server following this example:</p> <p> <br/> ftp://$LOGUSER:$LOGPASSWD@$LOGSERVER/$LOGREMOTEDIR/</p> <p>none: Don't save the log files to the install server.</p>   </dd> 
<dt><b>FAI_DEBMIRROR</b> Access Debian mirror via NFS-mounted directory</dt> 
<dd>If defined, FAI mounts the NFS share to $MNTPOINT during installation. Example: installserver:/srv/debianmirror  </dd> 
<dt><b>FAI_MONITOR_PORT</b></dt> 
<dd>The port to which FAI sents messages, if the fai-monitor is running. Default to 4711. See also fai-monitor(8). This variable has to be set inside the nfsroot before the configuration space is available.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>fai</b>(8), <b>fai-make-nfsroot</b>(8), <b>fai-setup</b>(8), <b>fai-mirror</b>(1), <b>fai-cd</b>(8)</p>
<p>This file is part of FAI (Fully Automatic Installation). See the FAI manual for more information. The FAI homepage is https://fai-project.org.</p>
 <h2>AUTHOR</h2>
<p>This man page was written by Michael Tautschnig &lt;mt@debian.org&gt;.</p>

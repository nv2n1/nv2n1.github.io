---
title: "samba_selinux(8)"
name: "samba_selinux"
section: "8"
letter: "s"
url: "/docs/linux/man/8-samba_selinux/"
description: "samba_selinux – Security Enhanced Linux Policy for Samba"
---

<p>samba_selinux – Security Enhanced Linux Policy for Samba</p> <h2>DESCRIPTION</h2>
<p>Security-Enhanced Linux secures the Samba server via flexible mandatory access control.</p> <h2>FILE_CONTEXTS</h2>
<p>SELinux requires files to have an extended attribute to define the file type. Policy governs the access daemons have to these files. If you want to share files other than home directories, those files must be labeled samba_share_t. So if you created a special directory /var/eng, you would need to label the directory with the chcon tool.</p>
<dl> 
<dt>chcon -t samba_share_t /var/eng</dt> 
 
<dt>To make this change permanent (survive a relabel), use the semanage command to add the change to file context configuration:</dt> 
 
<dt>semanage fcontext -a -t samba_share_t &quot;/var/eng(/.*)?&quot;</dt> 
 
<dt>This command adds the following entry to /etc/selinux/POLICYTYPE/contexts/files/file_contexts.local:</dt> 
 
<dt>/var/eng(/.*)? system_u:object_r:samba_share_t:s0</dt> 
 
<dt>Run the restorecon command to apply the changes:</dt> 
 
<dt>restorecon -R -v /var/eng/</dt> 

</dl> <h2>SHARING FILES</h2>
<p>If you want to share files with multiple domains (Apache, FTP, rsync, Samba), you can set a file context of public_content_t and public_content_rw_t. These context allow any of the above domains to read the content. If you want a particular domain to write to the public_content_rw_t domain, you must set the appropriate boolean. allow_DOMAIN_anon_write. So for samba you would execute:</p>
<p>setsebool -P allow_smbd_anon_write=1</p>
 <h2>BOOLEANS</h2>
<p>SELinux policy is customizable based on least access required. So by default SELinux policy turns off SELinux sharing of home directories and the use of Samba shares from a remote machine as a home directory.</p>
<dl> 
<dt>If you are setting up this machine as a Samba server and wish to share the home directories, you need to set the samba_enable_home_dirs boolean.</dt> 
<dd> <p>setsebool -P samba_enable_home_dirs 1</p> </dd> 
<dt>If you want to use a remote Samba server for the home directories on this machine, you must set the use_samba_home_dirs boolean.</dt> 
<dd> <p>setsebool -P use_samba_home_dirs 1</p> </dd> 
<dt>system-config-selinux is a GUI tool available to customize SELinux policy settings.</dt> 

</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Dan Walsh &lt;dwalsh@redhat.com&gt;.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-selinux/">selinux</a>(8), <a href="/docs/linux/man/7-samba/">samba</a>(7), <a href="/docs/linux/man/1-chcon/">chcon</a>(1), <a href="/docs/linux/man/8-setsebool/">setsebool</a>(8), <a href="/docs/linux/man/8-semanage/">semanage</a>(8)</p>

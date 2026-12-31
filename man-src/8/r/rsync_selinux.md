---
title: "rsync_selinux(8)"
name: "rsync_selinux"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rsync_selinux/"
description: "rsync_selinux – Security Enhanced Linux Policy for the rsync daemon"
---

<p>rsync_selinux – Security Enhanced Linux Policy for the rsync daemon</p> <h2>DESCRIPTION</h2>
<p>Security-Enhanced Linux secures the rsync server via flexible mandatory access control.</p> <h2>FILE_CONTEXTS</h2>
<p>SELinux requires files to have an extended attribute to define the file type. Policy governs the access daemons have to these files. If you want to share files using the rsync daemon, you must label the files and directories public_content_t. So if you created a special directory /var/rsync, you would need to label the directory with the chcon tool.</p>
<dl> 
<dt>chcon -t public_content_t /var/rsync</dt> 
 
<dt>To make this change permanent (survive a relabel), use the semanage command to add the change to file context configuration:</dt> 
 
<dt>semanage fcontext -a -t public_content_t &quot;/var/rsync(/.*)?&quot;</dt> 
 
<dt>This command adds the following entry to /etc/selinux/POLICYTYPE/contexts/files/file_contexts.local:</dt> 
 
<dt>/var/rsync(/.*)? system_u:object_r:publix_content_t:s0</dt> 
 
<dt>Run the restorecon command to apply the changes:</dt> 
 
<dt>restorecon -R -v /var/rsync/</dt> 
<dd></dd>
</dl> <h2>SHARING FILES</h2>
<p>If you want to share files with multiple domains (Apache, FTP, rsync, Samba), you can set a file context of public_content_t and public_content_rw_t. These context allow any of the above domains to read the content. If you want a particular domain to write to the public_content_rw_t domain, you must set the appropriate boolean. allow_DOMAIN_anon_write. So for rsync you would execute:</p>

<pre>setsebool -P allow_rsync_anon_write=1
</pre>
 <h2>BOOLEANS</h2>
<dl> 
<dt>system-config-selinux is a GUI tool available to customize SELinux policy settings.</dt> 

</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Dan Walsh &lt;dwalsh@redhat.com&gt;.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-selinux/">selinux</a>(8), <a href="/docs/linux/man/1-rsync/">rsync</a>(1), <a href="/docs/linux/man/1-chcon/">chcon</a>(1), <a href="/docs/linux/man/8-setsebool/">setsebool</a>(8), <a href="/docs/linux/man/8-semanage/">semanage</a>(8)</p>

---
title: "Rex::Commands::Rsync(3)"
name: "rex-commands-rsync"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-commands-rsync/"
description: "Rex::Commands::Rsync – Simple Rsync Frontend"
---

<p>Rex::Commands::Rsync – Simple Rsync Frontend</p> <h2>DESCRIPTION</h2>
<p>With this module you can sync 2 directories via the <i>rsync</i> command.</p>
<p>Version &lt;= 1.0: All these functions will not be reported.</p>
<p>All these functions are not idempotent.</p> <h2>DEPENDENCIES</h2>
<dl> 
<dt>Expect</dt> 
<dd>The <i>Expect</i> Perl module is required to be installed on the machine executing the rsync task.</dd> 
<dt>rsync</dt> 
<dd>The <i>rsync</i> command has to be installed on both machines involved in the execution of the rsync task.</dd>
</dl> <h2>SYNOPSIS</h2>
<pre><code> use Rex::Commands::Rsync;
 sync "dir1", "dir2";</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>sync($source, $dest, $opts)</h3>
<p>This function executes the rsync command <i>on the local machine</i> (where rex is being run) to sync $source and $dest with a remote. The &quot;rsync&quot; command is invoked with the &quot;--recursive --links --verbose --stats&quot; options set.</p>
<p>If you want to use sudo, you need to disable <i>requiretty</i> option for this user. You can do this with the following snippet in your sudoers configuration.</p>

<pre> Defaults:username !requiretty
</pre>
<dl> 
<dt>UPLOAD - Will upload all from the local directory <i>html</i> to the remote directory <i>/var/www/html</i>.</dt> 
<dd> <pre> task &quot;sync&quot;, &quot;server01&quot;, sub {
   sync &quot;html/*&quot;, &quot;/var/www/html&quot;, {
    exclude =&gt; &quot;*.sw*&quot;,
    parameters =&gt; '--backup --delete',
   };
 };
 task &quot;sync&quot;, &quot;server01&quot;, sub {
   sync &quot;html/*&quot;, &quot;/var/www/html&quot;, {
    exclude =&gt; [&quot;*.sw*&quot;, &quot;*.tmp&quot;],
    parameters =&gt; '--backup --delete',
   };
 };
    </pre> </dd> 
<dt>DOWNLOAD - Will download all from the remote directory <i>/var/www/html</i> to the local directory <i>html</i>.</dt> 
<dd> <pre> task &quot;sync&quot;, &quot;server01&quot;, sub {
   sync &quot;/var/www/html/*&quot;, &quot;html/&quot;, {
    download =&gt; 1,
    parameters =&gt; '--backup',
   };
 };
    </pre> </dd>
</dl>

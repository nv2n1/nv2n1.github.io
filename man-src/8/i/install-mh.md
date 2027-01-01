---
title: "install-mh(8)"
name: "install-mh"
section: "8"
letter: "i"
url: "/docs/linux/man/8-install-mh/"
description: "install-mh – initialize the nmh environment"
---

<p>install-mh – initialize the nmh environment</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/lib/mh/install-mh [-help] [-version] [-auto] [-check]</code></pre><h2>DESCRIPTION</h2>
<p><b>install-mh</b> creates the initial setup for a first-time <b>nmh</b> user. <b>install-mh</b> is installed in two locations for historical reasons.</p>
<p>The <b>-auto</b> switch does things as automatically as possible and makes <b>install-mh</b> less chatty.</p>
<p>The user is prompted for the name of the directory to be designated as the user's <b>nmh</b> directory. If this directory does not exist, the user is asked if it should be created. Normally, this directory should be under the user's home directory, and has the default name of <i>`Mail'</i>. <b>install-mh</b> writes an initial <i>.mh_profile</i> for the user.</p>
<p>As with all <b>nmh</b> commands, <b>install-mh</b> first checks for the existence of the <b>$MH</b> environment variable, since that, if set, gives the profile path. If it isn't set, the <b>$HOME</b> environment variable is consulted to determine the user's home directory. If <b>$HOME</b> is not set, then the <i>/etc/passwd</i> file is consulted.</p>
<p>When creating the user's <i>.mh_profile</i>, <b>install-mh</b> will check for the existence of a global profile at <i>/etc/nmh/mh.profile</i>. If found, this will be used to initialize the new <i>.mh_profile</i>.</p>
<p>The <b>-check</b> switch checks if <b>nmh</b> is installed. (This can be used by other programs to determine if <b>nmh</b> has been installed.)</p>
<p><b>install-mh</b> sets up the user's profile to support the <i><a href="/docs/linux/man/5-mh-draft/">mh-draft</a></i>(5) draft folder facility.</p> <h2>FILES</h2>
<dl> 
<dt>$HOME/.mh_profile</dt> 
<dd>The user's profile.</dd> 
<dt>/etc/nmh/mh.profile</dt> 
<dd>Used to initialize user's profile.</dd>
</dl> <h2>PROFILE COMPONENTS</h2>
<dl> 
<dt>Path:</dt> 
<dd>To set the user's nmh directory.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-mh-draft/">mh-draft</a></i>(5)</p> <h2>CONTEXT</h2>
<p>With <b>-auto</b>, the current folder is changed to “<i>inbox</i>”.</p>
 <h2>UNDOING THE INSTALLATION</h2>
<p>If you only ran install-mh to try out <b>nmh</b> briefly, you might like to remove the configuration files it creates. (This is not obligatory -- <b>install-mh</b> creates only a few small files so simply leaving them in place will not cause problems.)</p>
<p>Most <b>nmh</b> configuration information lives in the user's <b>nmh</b> directory; you can print its name by running</p>
<p><b>mhpath +</b></p>
<p>Basically all plain files in the <b>nmh</b> directory are configuration files and can be removed.</p>
<p><i>Attention:</i> The <b>nmh</b> directory holds not just configuration files! Its subdirectories contain all the emails you have written or received with <b>nmh.</b> Don't delete the <b>nmh</b> directory without carefully checking that there are no mail files that you might want later!</p>
<p>The only configuration file that lives outside the <b>nmh</b> directory is your profile file. You can print its name by running</p>
<p><b>echo ${MH:-$HOME/.mh-profile}</b></p>
<p>If you aren't using nmh any more you can delete this file, too.</p>

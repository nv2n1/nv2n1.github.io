---
title: "cvsd-buildroot(8)"
name: "cvsd-buildroot"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cvsd-buildroot/"
description: "cvsd-buildroot – create a chrooted directory structure for use in cvsd."
---

<p>cvsd-buildroot – create a chrooted directory structure for use in cvsd.</p> <h2>SYNOPSIS</h2>
<pre><code>cvsd-buildroot DIRECTORY</code></pre><h2>DESCRIPTION</h2>
<p><b>cvsd-buildroot</b> creates and populates a directory that can be used as a chroot jail for running cvsd (see <b>cvsd</b>(8) ) in.</p>
<p>This script should be run as the root user since the creation of devices and the changing of ownership and permissions require this.</p>
<p>The script gives warnings about files that it's not expecting.</p>
<p><b>cvsd-buildroot</b> creates the following directory structure:</p>
<dl> 
<dt><b><b>/bin</b></b></dt> 
<dd>This directory is populated with the cvs binary that is found on the system.</dd> 
<dt><b><b>/lib</b></b></dt> 
<dd>This directory is populated with all the libraries that are required for running programs in the <b>/bin</b> directory as well as some predefined required libraries that are present on the system.</dd> 
<dt><b><b>/dev</b></b></dt> 
<dd>Here null and zero devices are created.</dd> 
<dt><b><b>/etc</b></b></dt> 
<dd>In this directory a passwd file is created that is used for matching user id's with usernames. The root and cvsd user are added to this file if they're not there yet. The passwd file is checked for consistency with the system /etc/passwd to prevent mistakes. The passwd file is also populated with users referenced in the repository directories. Note that no password data from /etc/passwd or any other file is stored in the generated passwd file, all password entries are set to ‘x’.</dd> 
<dt><b><b>/usr</b></b></dt> 
<dd>Here symbolic links are placed to /bin and /lib for some common library and binary directories found on the system. This is done for systems that have hard-coded paths for libraries.</dd> 
<dt><b><b>/libexec</b> and <b>/usr/libexec</b></b></dt> 
<dd>Symbolic links for these directories are created if they are present on the system.</dd> 
<dt><b><b>/tmp</b></b></dt> 
<dd>This directory is cleaned out on systems that have tmpreaper.</dd>
</dl>
<p>After the directories are created and populated ownership and rights are set to a reasonable value (root:root,umask=022).</p> <h2>OPTIONS</h2>
<p><b>cvsd-buildroot</b> takes one argument, namely a directory in which the chroot jail will be created. The directory should be specified with an absolute path.</p> <h2>NOTES</h2>
<p>Creating a chroot environment is a terribly non-portable thing to do and therefore you may experience problems with missing libraries and system files. For more information see the FAQ and the README. If you have to install libraries or perform actions not covered by cvsd-buildroot please report your findings to &lt;cvsd-users@lists.arthurdejong.org&gt;.</p>
<p>Rerunning <b>cvsd-buildroot</b> after you have created your repository is advised since the repositories are checked for references to userid's and lockfile directories.</p>
 <h2>SEE ALSO</h2>
<p><b>cvsd</b>(8) <br/> README <br/> FAQ</p> <h2>AUTHOR</h2>
<p>Arthur de Jong &lt;arthur@arthurdejong.org&gt;.</p>

---
title: "chntpw(8)"
name: "chntpw"
section: "8"
letter: "c"
url: "/docs/linux/man/8-chntpw/"
description: "chntpw – utility to overwrite passwords of Windows systems"
---

<p>chntpw – utility to overwrite passwords of Windows systems</p> <h2>SYNOPSIS</h2>
<pre><code>chntpw [options] &lt;samfile&gt; [systemfile] [securityfile] [otherreghive] [...]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>chntpw</b> command. This manual page was written for the Debian distribution because the original program does not have a manual page.</p>
<p><b>chntpw</b> is a utility to view some information and reset user passwords in a Windows NT/2000 SAM userdatabase file used by Microsoft Windows Operating System (in NT3.x and later versions). This file is usually located at \WINDOWS\system32\config\SAM on the Windows file system. It is not necessary to know the previous passwords to reset them. In addition it contains a simple registry editor and ahex-editor with which the information contained in a registry file can be browsed and modified.</p>
<p>This program should be able to handle both 32 and 64 bit Microsoft Windows and all versions from NT3.x up to Win8.1.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show a summary of options.</dd> 
<dt><b>-u username</b></dt> 
<dd>Username or username ID (RID) to change. The default is 'Administrator'.</dd> 
<dt><b>-l</b></dt> 
<dd>List all users in the SAM database and exit.</dd> 
<dt><b>-i</b></dt> 
<dd>Interactive Menu system: list all users (as per -l option) and then ask for the user to change.</dd> 
<dt><b>-e</b></dt> 
<dd>Registry editor with limited capabilities (but it does include write support). For a slightly more powerful editor see <b>reged</b>  </dd> 
<dt><b>-d</b></dt> 
<dd>Use buffer debugger instead (hex editor) <p><b>-L</b> Log all changed filenames to /tmp/changed. When this option is set the program automatically saves the changes in the hive files without prompting the user.</p> <p>Be careful when using the <b>-L</b> option as a root user in a multiuser system. The filename is fixed and this can be used by malicious users (dropping a symlink with the same name) to overwrite system files.</p>  </dd> 
<dt><b>-N</b></dt> 
<dd>Do not allocate more information, only allow the editing of existing values with same size.</dd> 
<dt><b>-E</b></dt> 
<dd>Do not expand the hive file (safe mode).</dd> 
<dt><b>-v</b></dt> 
<dd>Print verbose information and debug messages.      </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>ntfs-3g /dev/sda1 /media/win ; cd /media/win/WINDOWS/system32/config/</b></dt> 
<dd>Mount the Windows file system and enters the directory <b>\WINDOWS\system32\config</b> where Windows stores the SAM database.</dd> 
<dt><b>chntpw SAM system</b></dt> 
<dd>Opens registry hives <b>SAM</b> and <b>system</b> and change administrator account. This will work even if the name has been changed or it has been localized (since different language versions of NT use different administrator names).</dd> 
<dt><b>chntpw -l SAM</b></dt> 
<dd>Lists the users defined in the <b>SAM</b> registry file.</dd> 
<dt><b>chntpw -u jabbathehutt SAM</b></dt> 
<dd>Prompts for password for <b>jabbathehutt</b> and changes it in the <b>SAM</b> registry file, if found (otherwise do nothing).  </dd>
</dl> <h2>KNOWN BUGS</h2>
<p>This program uses undocumented structures in the SAM database. Use with caution (i.e. make sure you make a backup of the file before any changes are done).</p>
<p>Password changing is only possible if the program has been specifically compiled with some cryptographic functions. This feature, however, only works properly in Windows NT and Windows 2000 systems. It might not work properly in Windows XP, Vista, Win7, Win8 and later systems.</p>
<p>In the Debian distribution this feature is not enabled.</p>
 <h2>SEE ALSO</h2>
<p><b>reged, samusrgrp, sampasswd</b></p>
<p>If you are looking for an automated procedure for password recovery, you might want to check the bootdisks (can be used in CD and USB drives) provided by the upstream author at <b>http://pogostick.net/~pnh/ntpasswd/</b></p>
<p>You will find more information available on how this program works, including in-depth details on how the registry works, in the text files <i>/usr/share/doc/chntpw/README.txt</i> and <i>/usr/share/doc/chntpw/MANUAL.txt</i></p>
 <h2>AUTHOR</h2>
<p>This program was written by Petter N Hagen.</p>
<p>This manual page was written by Javier Fernandez-Sanguino &lt;jfs@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>

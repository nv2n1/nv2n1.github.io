---
title: "reged(8)"
name: "reged"
section: "8"
letter: "r"
url: "/docs/linux/man/8-reged/"
description: "reged – utility to export/import and edit a Windows registry hives"
---

<p>reged – utility to export/import and edit a Windows registry hives</p> <h2>SYNOPSIS</h2>
<p>reged [options] -x&lt;registryhivefile&gt;&lt;prefixstring&gt;&lt;key&gt;&lt;output.reg&gt;</p><p>reged [options] -I&lt;registryhivefile&gt;&lt;prefixstring&gt;&lt;input.reg&gt;</p><p>reged [options] -e&lt;registryhivefile&gt;</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>reged</b> command. This manual page was written for the Debian distribution because the original program does not have a manual page.</p>

<p><b>reged</b> is the an interactive command line utility that can be used to export, import or edit a Microsoft Windows registry hive.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-x &lt;registryhivefile&gt; &lt;prefixstring&gt; &lt;key&gt; &lt;output.reg&gt;</b></dt> 
<dd>Export parts of a hive file to a text registry (.reg) file. Prefixstring indicates the part of the registry hive to dump (for example HKEY_LOCAL_MACHINE\SOFTWARE). The &lt;key&gt; parameter defines the key to dump (recursively). You can use \ or \\ to list all the keys in the hive file. <p>Only one hive file and one .reg file can be defined.</p>  </dd> 
<dt><b>-I &lt;registryhivefile&gt; &lt;prefixstring&gt; &lt;input.reg&gt;</b></dt> 
<dd>Import the content of the input.reg file into the registry file. The value &lt;prefixstring&gt; can be any valid prefix, for example is HKEY_LOCAL_MACHINE\SOFTWARE. <p>Only one .reg and one hive file supported at the same time</p>  </dd> 
<dt><b>-e &lt;registryhive&gt; ...</b></dt> 
<dd>Interactive edit one or more registry files.  </dd> 
<dt><b>-L</b></dt> 
<dd>Log all changed filenames to /tmp/changed. When this option is set the program automatically saves the changes in the hive files without prompting the user. <p>Be careful when using the <b>-L</b> option as a root user in a multiuser system. The filename is fixed and this can be used by malicious users (dropping a symlink with the same name) to overwrite system files.</p>   </dd> 
<dt><b>-C</b></dt> 
<dd>Automatically save all changes. Do not prompt the user.  </dd> 
<dt><b>-N</b></dt> 
<dd>Do not allocate more information, only allow the editing of existing values with same size.  </dd> 
<dt><b>-E</b></dt> 
<dd>Do not expand the hive file (safe mode).  </dd> 
<dt><b>-t</b></dt> 
<dd>Print debug information of allocated blocks.  </dd> 
<dt><b>-v</b></dt> 
<dd>Print verbose information and debug messages.  </dd>
</dl> <h2>KNOWN BUGS</h2>
<p>There are many <b>unknown</b> bugs. If you find bugs please report them to the author.</p>
 <h2>SEE ALSO</h2>
<p><b>chntpwd, samusrgrp, sampasswd</b> <br/> You will find more information available on how this program works, in the text files <i>/usr/share/doc/chntpw/README.txt</i> and <i>/usr/share/doc/chntpw/MANUAL.txt</i></p>
 <h2>AUTHOR</h2>
<p>This program was written by Petter N Hagen.</p>
<p>This manual page was written by Javier Fernandez-Sanguino &lt;jfs@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>

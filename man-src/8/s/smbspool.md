---
title: "smbspool(8)"
name: "smbspool"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smbspool/"
description: "smbspool – send a print file to an SMB printer"
---

<p>smbspool – send a print file to an SMB printer</p> <h2>SYNOPSIS</h2>
<pre><code>smbspool {job} {user} {title} {copies} {options} [filename]</code></pre><h2>DESCRIPTION</h2>
<p>This tool is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>smbspool is a very small print spooling program that sends a print file to an SMB printer. The command-line arguments are position-dependent for compatibility with the Common UNIX Printing System, but you can use smbspool with any printing system or from a program or script.</p>
<p><i>DEVICE URI</i></p>
<p>smbspool specifies the destination using a Uniform Resource Identifier (&quot;URI&quot;) with a method of &quot;smb&quot;. This string can take a number of forms:</p> 
<p>•smb://server[:port]/printer</p>

<p>•smb://workgroup/server[:port]/printer</p>

<p>•smb://username:password@server[:port]/printer</p>

<p>•smb://username:password@workgroup/server[:port]/printer</p>
 <p>smbspool tries to get the URI from the environment variable <b>DEVICE_URI</b>. If <b>DEVICE_URI</b> is not present, smbspool will use argv[0] if that starts with “smb://” or argv[1] if that is not the case.</p>
<p>Programs using the exec(2) functions can pass the URI in argv[0], while shell scripts must set the <b>DEVICE_URI</b> environment variable prior to running smbspool.</p> <h2>OPTIONS</h2> 
<p>•The job argument (argv[1]) contains the job ID number and is presently not used by smbspool.</p>

<p>•The user argument (argv[2]) contains the print user's name and is presently not used by smbspool except in Kerberos environments to access the user's ticket cache.</p>

<p>•The title argument (argv[3]) contains the job title string and is passed as the remote file name when sending the print job.</p>

<p>•The copies argument (argv[4]) contains the number of copies to be printed of the named file. If no filename is provided then this argument is not used by smbspool.</p>

<p>•The options argument (argv[5]) contains the print options in a single string and is currently not used by smbspool.</p>

<p>•The filename argument (argv[6]) contains the name of the file to print. If this argument is not specified then the print file is read from the standard input.</p> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-smbd/">smbd</a></b>(8) and <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7).</p> <h2>AUTHOR</h2>
<p>smbspool was written by Michael Sweet at Easy Software Products.</p>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>

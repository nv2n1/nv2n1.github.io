---

title: "ecryptfs-verify(1)"
name: "ecryptfs-verify"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecryptfs-verify/"
description: "ecryptfs-verify – validate an eCryptfs encrypted home or encrypted private configuration"
---

<p>ecryptfs-verify – validate an eCryptfs encrypted home or encrypted private configuration</p>
 <h2>SYNOPSIS</h2>
<pre><code>ecryptfs-verify [-h|--home] [-p|--private] [-e|--filenames-encrypted] [-n|--filenames-not-encrypted] [-u|--user USER] [--help]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --home</b></dt> 
<dd>True if HOME is correctly configured for encryption, False otherwise</dd> 
<dt><b>-p, --private</b></dt> 
<dd>True if a non-HOME directory is correctly configured for encryption, False otherwise</dd> 
<dt><b>-e, --filenames-encrypted</b></dt> 
<dd>True if filenames are set for encryption, False otherwise</dd> 
<dt><b>-n, --filenames-not-encrypted</b></dt> 
<dd>True if filenames are not encrypted, False otherwise</dd> 
<dt><b>-u, --user USER</b></dt> 
<dd>By default, the current user's configuration is checked, override with this option</dd> 
<dt><b>--help</b></dt> 
<dd>This usage information  </dd>
</dl> <h2>DESCRIPTION</h2>
<p>Note that options are additive. ALL checks must pass in order for this program to exit 0. Any failing check will cause this program to exit non-zero.</p>
 <h2>SEE ALSO</h2>
<p><i>http://ecryptfs.org/</i></p>
 <h2>AUTHOR</h2>
<p>This manpage was written by Dustin Kirkland &lt;kirkland@ubuntu.com&gt; for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation.</p>
<p>On Debian and Ubuntu systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>

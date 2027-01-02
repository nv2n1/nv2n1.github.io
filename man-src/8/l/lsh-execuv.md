---
title: "lsh-execuv(8)"
name: "lsh-execuv"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lsh-execuv/"
description: "lsh-execuv – program to securely execute a program as another user"
---

<p>lsh-execuv – program to securely execute a program as another user</p> <h2>SYNOPSIS</h2>
<pre><code>lsh-execuv [options] program [--] real-argv</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>lsh-execuv</b> command. This manual page was written for the Debian distribution because the original program does not have a manual page.</p>
<p><b>lsh-execuv</b> is a utility program for the lsh server that securely executes a program as a different user. another user.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-u <i>uid</i></b></dt> 
<dd>setuid to numeric <i>uid</i> before running <i>program</i>. Usernames are not supported, only numeric uids.</dd> 
<dt><b>-g <i>gid</i></b></dt> 
<dd>setgid to numeric <i>gid</i> before running <i>program</i>. Group names are not supported, only numeric gids.</dd> 
<dt><b>-n <i>user-name</i></b></dt> 
<dd>User name, needed for initgroups</dd> 
<dt><b>-i</b></dt> 
<dd>Call initgroups, requires that -n <i>user-name</i> be specified.</dd> 
<dt><b>-c</b></dt> 
<dd>Clear the list of supplimentary groups.</dd> 
<dt><b>-p</b></dt> 
<dd>Use $PATH variable to search for program.</dd> 
<dt><b>-?</b></dt> 
<dd>Show summary of options.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>lsh</b>(1), <b>lshd</b>(8). The programs are documented fully by <i>Lsh</i>, available via the Info system.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Timshel Knoll &lt;timshel@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>

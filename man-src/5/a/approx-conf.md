---
title: "approx.conf(5)"
name: "approx-conf"
section: "5"
letter: "a"
url: "/docs/linux/man/5-approx-conf/"
description: "approx.conf – configuration file for approx proxy server"
---

<p>approx.conf – configuration file for approx proxy server</p>
 <h2>SYNOPSIS</h2>
<pre><code>/etc/approx/approx.conf</code></pre><h2>DESCRIPTION</h2>
<p>Each non-blank line of the configuration file should contain a name/value pair, separated by white space. Comments start with a &quot;#&quot; character and continue to the end of the line.</p>
<p>Names that begin with the &quot;$&quot; character are reserved for use as configuration parameters. The following parameters are currently defined:</p>
<dl> 
<dt>$cache</dt> 
<dd>Specifies the location of the approx cache directory (default: <i>/var/cache/approx</i>). It and all its subdirectories must be owned by the approx server (see also the $user and $group parameters, below.)</dd> 
<dt>$interval</dt> 
<dd>Specifies the time in minutes after which a cached file will be considered too old to deliver without first checking with the remote repository for a newer version (default: 60)</dd> 
<dt>$max_rate</dt> 
<dd>Specifies the maximum download rate from remote repositories, in bytes per second (default: unlimited). The value may be suffixed with &quot;K&quot;, &quot;M&quot;, or &quot;G&quot; to indicate kilobytes, megabytes, or gigabytes per second, respectively.</dd> 
<dt>$max_redirects</dt> 
<dd>Specifies the maximum number of HTTP redirections that will be followed when downloading a remote file (default: 5)</dd> 
<dt>$user, $group</dt> 
<dd>Specifies the user and group that owns the files in the approx cache (default: approx)</dd> 
<dt>$syslog</dt> 
<dd>Specifies the <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) facility to use when logging (default: daemon)</dd> 
<dt>$pdiffs</dt> 
<dd>Specifies whether to support IndexFile diffs (default: <b>true</b>)</dd> 
<dt>$offline</dt> 
<dd>Specifies whether to deliver (possibly out-of-date) cached files when they cannot be downloaded from remote repositories (default: <b>false</b>)</dd> 
<dt>$max_wait</dt> 
<dd>Specifies how many seconds an <b>approx</b>(8) process will wait for a concurrent download of a file to complete, before attempting to download the file itself (default: 10)</dd> 
<dt>$curl_path</dt> 
<dd>Specifies the path to the curl binary (default: <i>/usr/bin/curl</i>)</dd> 
<dt>$verbose</dt> 
<dd>Specifies whether informational messages should be printed in the log (default: <b>false</b>)</dd> 
<dt>$debug</dt> 
<dd>Specifies whether debugging messages should be printed in the log (default: <b>false</b>)</dd>
</dl>
<p>The other name/value pairs are used to map distribution names to remote repositories. For example,</p>
<dl> 
 
<dd>debian http://ftp.debian.org/debian <br/> debian-security http://security.debian.org/debian-security</dd>
</dl> <h2>TCP PORT NUMBER</h2>
<p>The port on which <b>approx</b>(8) listens is not specified in this file, but in <i>/etc/inetd.conf</i>. The default value is 9999, for compatibility with <b>apt-proxy</b>(8), but it may be changed by running the command</p>
<dl> 
 
<dd>dpkg-reconfigure approx</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>approx</b>(8), <b><a href="/docs/linux/man/8-inetd/">inetd</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>Eric Cooper &lt;ecc@cmu.edu&gt;</p>

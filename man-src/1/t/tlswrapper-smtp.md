---
title: "tlswrapper-smtp(1)"
name: "tlswrapper-smtp"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tlswrapper-smtp/"
description: "tlswrapper-smtp – TLS encryption wrapper - smtp helper"
---

<p>tlswrapper-smtp – TLS encryption wrapper - smtp helper</p> <h2>SYNOPSIS</h2>
<pre><code>tlswrapper-smtp [ options ] prog</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tlswrapper-smtp</b> adds STARTTLS support to old inetd-style SMTP servers which don't support STARTTLS natively. Is executed as follows:</p>
<p>Internet &lt;--&gt; systemd.socket/inetd/tcpserver/... &lt;--&gt; <b>tlswrapper</b> &lt;--&gt; <b>tlswrapper-smtp</b> &lt;--&gt; smtpprogram</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-q</b></dt> 
<dd>Quiet mode. No error messages.</dd> 
<dt><b>-v</b></dt> 
<dd>Enable verbose mode. Multiple -v options increase the verbosity. The maximum is 3.</dd> 
<dt><b>-t <i>seconds</i></b></dt> 
<dd>Set the SMTP session timeout to seconds <i>seconds</i>. (default 600).</dd> 
<dt><b>-T <i>seconds</i></b></dt> 
<dd>Set the connect/read/write timeout to seconds <i>seconds</i>. (default 15).</dd> 
<dt><b>-u <i>user</i></b></dt> 
<dd>Run program <i>prog</i> under a specified <i>user</i>'s uid and gid. The account must resolve to non-zero uid and non-zero gid; accounts with uid 0 or gid 0 are rejected.</dd> 
<dt><b>-g <i>host:port</i></b></dt> 
<dd>Enable greylist support (postgrey protocol) and use server running on <i>host:port</i> .</dd> 
<dt><b>-c</b></dt> 
<dd>Handle communication to greylist server in fail-closed mode. If a greylist lookup fails temporarily, <b>tlswrapper-smtp</b> exits with status 111.</dd> 
<dt><b>-C</b></dt> 
<dd>Handle communication to greylist server in fail-open mode. If a greylist lookup fails temporarily, assume that the address is not greylisted (default).</dd> 
<dt><b>-J <i>jaildir</i></b></dt> 
<dd>Chroot into a specified <i>jaildir</i> (default: /var/lib/tlswrapper/empty).</dd> 
<dt><b>-j <i>jailuser</i></b></dt> 
<dd>Run under a specified <i>jailuser</i>'s uid and gid. The account must resolve to non-zero uid and non-zero gid; accounts with uid 0 or gid 0 are rejected. If unset run under random uid and gid.</dd> 
<dt><i>prog</i></dt> 
<dd>program</dd>
</dl> <h2>SECURITY</h2>
<p><b>JAIL - Privilege separation, filesystem isolation, limits</b></p>
<p>The <b>tlswrapper-smtp</b> similarly to <b>tlswrapper</b> processes runs under dedicated non-zero uid to prohibit kill, ptrace, etc. Is chrooted into an empty, unwritable directory to prohibit filesystem access. Sets ulimits to prohibit new files, sockets, etc. Sets ulimits to prohibit forks.</p> <h2>EXAMPLES</h2>
<p>run QMAIL qmail-smtpd on port 25 with STARTTLS enabled (without patching QMAIL):</p> <pre>exec softlimit -m 64000000 -f 100000000 \
tcpserver -HRDl0 0 25 \
tlswrapper -v -n -f /etc/ssl/cert.pem \
tlswrapper-smtp -v -u qmaild \
qmail-smtpd</pre> <h2>SEE ALSO</h2>
<p><b>tlswrapper</b>(1)</p>

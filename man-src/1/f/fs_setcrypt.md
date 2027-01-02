---
title: "fs_setcrypt(1)"
name: "fs_setcrypt"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_setcrypt/"
description: "fs_setcrypt – Enables of disables the encryption of AFS file transfers"
---

<p>fs_setcrypt – Enables of disables the encryption of AFS file transfers</p> <h2>SYNOPSIS</h2>
<pre><code>fs setcrypt [-crypt] &lt;on/off&gt; [-help]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>fs setcrypt</b> command sets the status of network traffic encryption for file traffic in the AFS client. This encryption applies to file traffic going to and coming from the AFS File Server for users with valid tokens. This command does not control the encryption used for authentication, which uses Kerberos 5 or klog/kaserver. The complement of this command is <b>fs getcrypt</b>, which shows the status of encryption on the client.</p>
<p>The default encryption status is enabled on Windows. It is disabled on all non-Windows clients by default. You may enable encryption by default on non-Windows platforms by executing <b>fs setcrypt -crypt on</b> immediately after the client daemon starts. For example, on Linux, you can do this within the SysV init script, or with systemd's ExecStartPost parameter.</p>
<p>This is a global setting and applies to all subsequent connections to an AFS File Server from this Cache Manager. There is no way to enable or disable encryption for specific connections.</p> <h2>CAUTIONS</h2>
<p>AFS uses an encryption scheme called fcrypt, based on but slightly weaker than DES, and there is currently no way to specify a different encryption mechanism. Because fcrypt and DES are obsolete, the user must decide how much to trust the encryption. Consider using a Virtual Private Network at the IP level if better encryption is needed.</p>
<p>Encrypting file traffic requires a token. Unauthenticated connections or connections authorized via IP-based ACLs will not be encrypted even when encryption is turned on.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-crypt</b> &lt;<i>on/off</i>&gt;</dt> 
<dd>This is the only option to <b>fs setcrypt</b>. The <b>-crypt</b> option takes either &quot;on&quot; or &quot;off&quot;. &quot;on&quot; enables encryption. &quot;off&quot; disables encryption. Since this is the only option, the &quot;-crypt&quot; flag may be omitted. <p>0 and 1 or &quot;true&quot; and &quot;false&quot; are not supported as replacements for &quot;on&quot; and &quot;off&quot;.</p> </dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>This command produces no output other than error messages.</p> <h2>EXAMPLES</h2>
<p>There are only four ways to invoke <b>fs setcrypt</b>. Either of:</p>

<pre>   % fs setcrypt -crypt on
   % fs setcrypt on
</pre>
<p>will enable encryption for authenticated connections and:</p>

<pre>   % fs setcrypt -crypt off
   % fs setcrypt off
</pre>
<p>will disable encryption.</p> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be logged in as the local superuser root.</p> <h2>SEE ALSO</h2>
<p><b>fs_getcrypt</b>(1)</p>
<p>The description of the fcrypt encryption mechanism at &lt;http://surfvi.com/~ota/fcrypt-paper.txt&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007 Jason Edgecombe &lt;jason@rampaginggeek.com&gt;</p>
<p>This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Jason Edgecombe for OpenAFS.</p>

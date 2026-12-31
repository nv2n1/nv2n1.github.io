---
title: "pam_fprintd(8)"
name: "pam_fprintd"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pam_fprintd/"
description: "pam_fprintd – PAM module to authenticate against fprintd, the fingerprint daemon"
---

<p>pam_fprintd – PAM module to authenticate against fprintd, the fingerprint daemon</p> <h2>SYNOPSIS</h2>
<pre><code>pam_fprintd.so [debug|debug=[on|off|true|false|1|0]] [max-tries=MAX_TRIES] [timeout=TIMEOUT]</code></pre><h2>DESCRIPTION</h2>
<p>The pam_fprintd module is used to verify a user's fingerprints against fingerprints enrolled using fprintd, the fingerprint management daemon.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>debug</b></dt> 
 
<dt><b>debug=[</b><b><i>on</i></b><b>|</b><b><i>off</i></b><b>|</b><b><i>true</i></b><b>|</b><b><i>false</i></b><b>|</b><b><i>1</i></b><b>|</b><b><i>0</i></b><b>]</b></dt> 
<dd>Whether debug should be turned on or off. Debug messages will be generated using pam_syslog which means that they will be saved in the systemd journal by default.</dd> 
<dt><b>max-tries=</b><b><i>MAX_TRIES</i></b></dt> 
<dd>The number of attempts at fingerprint authentication to try before returning an authentication failure. The minimum number of tries is 1 while the default is 3. <p>Use a negative value to set no limit at all, so that the module won't ever error on multiple retries, but in such case it's suggested for the module loader to handle this.</p> </dd> 
<dt><b>timeout=</b><b><i>TIMEOUT</i></b></dt> 
<dd>The amount of time before returning an authentication failure. The default timeout is 30 seconds, with 1 second being the minimum. <p>Use a negative value to set no limit at all, so that fingerprint authentication will be always active while this module is loaded.</p> </dd>
</dl> <h2>LIMITATIONS</h2>
<p>The PAM stack is by design a serialised authentication, so it is not possible for pam_fprintd to allow authentication through passwords and fingerprints at the same time.</p>
<p>It is up to the application using the PAM services to implement separate PAM processes and run separate authentication stacks separately. This is the way multiple authentication methods are made available to users of gdm for example.</p> <h2>AUTHOR</h2>
<p><b>fprintd</b> was written by Bastien Nocera.</p> <h2>SEE ALSO</h2>
<dl> 
<dt><b>fprintd</b>, <b>PAM</b></dt> 

</dl>

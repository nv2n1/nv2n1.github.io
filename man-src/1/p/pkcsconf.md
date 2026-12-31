---

title: "pkcsconf(1)"
name: "pkcsconf"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pkcsconf/"
description: "pkcsconf – configuration utility for the pkcsslotd daemon"
---

<p>pkcsconf – configuration utility for the pkcsslotd daemon</p>
 <h2>SYNOPSIS</h2>
<pre><code>pkcsconf [-itsmlIupPh] [-c slotnumber -U userPIN -S SOPin -n newpin]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pkcsconf</b> utility displays and configures the state of the pkcsslotd daemon and the tokens managed by the daemon.</p>
 <h2>COMMAND SUMMARY</h2>
<dl> 
<dt><b>-i</b></dt> 
<dd>display PKCS11 info</dd> 
<dt><b>-t</b></dt> 
<dd>display token info</dd> 
<dt><b>-s</b></dt> 
<dd>display slot info</dd> 
<dt><b>-m</b></dt> 
<dd>display mechanism list</dd> 
<dt><b>-l</b></dt> 
<dd>display slot description</dd> 
<dt><b>-I</b></dt> 
<dd>initialize token</dd> 
<dt><b>-u</b></dt> 
<dd>initialize user PIN</dd> 
<dt><b>-p</b></dt> 
<dd>set the user PIN</dd> 
<dt><b>-P</b></dt> 
<dd>set the SO PIN</dd> 
<dt><b>-c</b> <i>SLOT</i></dt> 
<dd>specify the token slot for the operation</dd> 
<dt><b>-U</b> <i>USERPIN</i></dt> 
<dd>the current user pin (for use when changing the user pin; -u and -p options); if not specified, user will be prompted</dd> 
<dt><b>-S</b> <i>SOPIN</i></dt> 
<dd>the current Security Officer (SO) pin (for use when changing the SO pin; -P option); if not specified, user will be prompted</dd> 
<dt><b>-n</b> <i>NEWPIN</i></dt> 
<dd>the new pin (for use when changing either the user pin or the SO pin; -u, -p and -P options); if not specified, user will be prompted</dd> 
<dt><b>-h</b></dt> 
<dd>show usage information  </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/7-opencryptoki/">opencryptoki</a></b>(7),</dt> 
 
<dt><b><a href="/docs/linux/man/8-pkcsslotd/">pkcsslotd</a></b>(8).</dt> 

</dl>

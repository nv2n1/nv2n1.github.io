---
title: "cado(1)"
name: "cado"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cado/"
description: "cado – Capability Ambient DO"
---

<p>cado – Capability Ambient DO</p> <h2>SYNOPSIS</h2>
<pre><code>cado [ OPTIONS ] capability_list [ command [ args ] ]</code></pre><h2>DESCRIPTION</h2>
<p>Cado allows the system administrator to delegate capabilities to users. Cado is a capability based sudo. Sudo allows authorized users to run programs as root (or as another user), cado allows authorized users to run programs with specific (ambient) capabilities.</p>
<p>Cado is more selective than sudo, users can be authorized to have only specific capabilities (and not others).</p>
<p><i>capability_list</i> is a comma separated list of capability names or capability masks (exadecimal numbers). For brevity, the <b>cap_</b> prefix of capability names can be omitted (e.g. <b>net_admin</b> and <b>cap_net_admin</b> have the same meaning).</p>
<p>If it is allowed for the current user to run processes with the requested capabilities, the user is asked to type their password (or to authenticate themselves as required by pam unless <b>-S</b> or <b>--scado</b>). Once the authentication succeeds, <b>cado</b> executes the command granting the required ambient capabilities.</p>
<p>If <i>command</i> is omitted cado launch the command specified in the environment variable $SHELL.</p>
<p>The file /etc/cado.conf (see <b>cado.conf</b>(5)) defines which capabilities can be provided by <b>cado</b> to each user. Cado itself is not a setuid executable, it uses the capability mechanism and it has an option to set its own capabilities. So after each change in the /etc/cado.conf, the capability set should be recomputed by root using the command <b>cado -s</b> or <b>cado --setcap</b>.</p>
<p>When <b>cado</b> runs is scado mode (by the option <b>-S</b> or <b>--scado</b>), if <br/>   - the current user is allowed to run processes with the requested capabilities, <br/>   - the <b>command</b> argument is an absolute pathname and <br/>   - there is a specific authorization line in the user's scado file, <br/> <b>cado</b> runs the command granting the required ambient capabilities without any further authentication request (it does not prompt for a password).</p>
 <h2>OPTIONS</h2>
<p><i>cado</i> accepts the following options:</p>
<dl> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>run in verbose mode. <b>cado</b> shows the set of allowed capabilities, requested cababilities, unavailable capabilities and (in case of -s) the set of capabilities assigned to <b>cado.conf</b> itself.</dd> 
<dt><b>-f</b></dt> 
 
<dt><b>--force</b></dt> 
<dd>do not fail in case the user asks for unavailable capabilities, <b>cado</b> in this case grants the intersection between the set of requested cababilities and the set of allowed capabilities</dd> 
<dt><b>-s</b></dt> 
 
<dt><b>--setcap</b></dt> 
<dd><b>cado</b> computes the miminal set of capability required by itself and sets the file capability of the cado executable.</dd> 
<dt><b>-S</b></dt> 
 
<dt><b>--scado</b></dt> 
<dd>launch <b>cado</b> with <b>scado</b>(1) support. <i>command</i> must be an absolute pathname and a specific authorization line must appear in the user's scado file.</dd> 
<dt><b>-h</b></dt> 
 
<dt><b>--help</b></dt> 
<dd>print a short usage banner and exit.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>cado.conf</b>(5), <b>caprint</b>(1), <b>scado</b>(1), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>

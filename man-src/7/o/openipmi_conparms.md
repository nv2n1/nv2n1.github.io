---
title: "openipmi_conparms(7)"
name: "openipmi_conparms"
section: "7"
letter: "o"
url: "/docs/linux/man/7-openipmi_conparms/"
description: "openipmi_cmdparms – Connection parmeters for OpenIPMI"
---

<p>openipmi_cmdparms – Connection parmeters for OpenIPMI</p>
 <h2>SYNOPSIS</h2>
<p>smi smi-num</p><p>lan [-U username] [-P password] [-p[2] port] [-A authtype] [-L privilege] [-s] [-Ra auth alg] [-Ri integ alg] [-Rc conf algo] [-Rl] [-Rk bmc key] [-H hackname] host [ host]</p><h2>DESCRIPTION</h2>
<p>The connection parameters for OpenIPMI vary depending on the connection type. This document describes the standard connection types; others may be available from OEMs.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>smi-num</i></dt> 
<dd>The SMI interface for the local connection. There may be more than one BMC connection on a system and they are generally numbered, like <b>/dev/ipmi0</b>, <b>/dev/ipmi1</b>, etc.  </dd> 
<dt><b>-U </b><i>username</i></dt> 
<dd>Use the given <i>username</i> for the LAN connection. If none is given, then no username is used.  </dd> 
<dt><b>-P </b><i>password</i></dt> 
<dd>The <i>password</i> to use for the connection. If none is given, the user is assumed to have an empty password  </dd> 
<dt><b>-p</b>[<b>2</b>] <i>port</i></dt> 
<dd>The UCP <i>port</i> to connect to. This defaults to the standard 623 port, so it is not necessary unless a special port is required. Note that since you can have two connections (hosts), <b>-p</b> is for the first host and <b>-p2</b> is for the second host.  </dd> 
<dt><b>-A </b><i>authtype</i></dt> 
<dd>The <i>authentication type</i> to use, one of <b>rmcp+</b>, <b>md5</b>, <b>md2</b>, <b>straight</b>, or <b>none</b>. If you don't supply this, the most secure one available is chosen, in the order given in the previous list.  </dd> 
<dt><b>-L </b><i>privilege</i></dt> 
<dd>The <i>privilege</i> to use for the connection. Lower privileges cannot execute some commands. Privileges are: <b>callback</b>, <b>user</b>, <b>operator</b>, <b>admin</b>, and <b>oem</b>. The default is <b>admin</b>.  </dd> 
<dt><b>-Ra </b><i>authentication algorithm</i></dt> 
<dd>Set the <i>RMCP+ authentication algorithm</i> to use. Options are: <b>bmcpick</b>, <b>rakp_none</b>, <b>rakp_hmac_sha1</b>, and <b>rakp_hmac_md5</b>. The <b>bmcpick</b> option is used by default, which means the BMC picks the algorithm it wants to use.  </dd> 
<dt><b>-Ri </b><i>integrity algorithm</i></dt> 
<dd>The <i>RMCP+ integrity algorithm</i> to use. This ensures that the data has not be altered between the sender and receiver. Valid options are: <b>bmcpick</b>, <b>none</b>, <b>hmac_sha1</b>, <b>hmac_md5</b>, and <b>md5</b>. The <b>bmcpick</b> option is used by default, which means the BMC picks the algorithm it wants to use.  </dd> 
<dt><b>-Rc </b><i>confidentiality algorithm</i></dt> 
<dd>The <i>RMCP+ confidentiality (encryption) algorithm</i> to use. This keeps evesdroppers from seeing the data. Valid values are: <b>bmcpick</b>, <b>aes_cbc_128</b>, <b>xrc4_128</b>, and <b>xrc_40</b>. The <b>bmcpick</b> option is used by default, which means the BMC picks the algorithm it wants to use.  </dd> 
<dt><b>-Rl</b></dt> 
<dd>If this is specified, the username is looked up using the privilege level along with the username. This allows the same name to have different passwords with different privilege levels.  </dd> 
<dt><b>-Rk </b><i>BMC Key</i></dt> 
<dd>If the system requires two-key lookups, this specifies the <i>second key</i> (the BMC key) to use. This is ignored if two-key lookups are not enabled by the BMC.  </dd> 
<dt><b>-H </b><i>hackname</i></dt> 
<dd>Well, it always happens. Things in the field don't work quite like they are supposed to. There was some vagueness in the first IPMI specs and different vendors interpreted RMCP+ in different ways. This allows different options to be supported. Try different hacks if your RMCP+ systems don't authenticate properly. These are:  </dd>
</dl> <dl> 
<dt><b>rakp3_wrong_rolem</b></dt> 
<dd>Some systems use the incorrect Role(m) field in a specific authentication message (the RAKP3 message). This is a common problem.  </dd> 
<dt><b>rmcpp_integ_sik</b></dt> 
<dd>The original IPMI 2.0 spec specified the incorrect key to use for the integrity key. This forces use of the Session Initiation Key. The default is to use K(1)</dd>
</dl> 
<dl> 
<dt><b>-s</b></dt> 
<dd>Make two connections to the BMC. This means the BMC has two different IP addresses/ports that are equivalent. If this is specified, a second host must be supplied. This is not the same as two connections to two different BMCs. This must be a connection to the same BMC.  </dd> 
<dt><i>host</i></dt> 
<dd>The IP address (either by name lookup or specified directly) to connect to. If the <b>-s</b> is specified, two hosts must be supplied.  </dd>
</dl>
<p>The <b>-Ra</b>, <b>-Ri</b>, <b>-Rc</b>, <b>-Rk</b> and <b>-Rl</b> options only apply to RMCP+ connections and will be ignored if the connection does not support RMCP+ or if a non-RMCP+ authentication type is specified.</p>

 <h2>SEE ALSO</h2>
<p><b>ipmish</b>(8), <b>openipmicmd</b>(8), <b><a href="/docs/linux/man/1-solterm/">solterm</a></b>(1)</p>
 <h2>KNOWN PROBLEMS</h2>
<p>This is excessively complicated, but the defaults should be good.</p>
 <h2>AUTHOR</h2>
<p>Corey Minyard &lt;cminyard@mvista.com&gt;</p>

---
title: "eurephiadm-usercerts(7)"
name: "eurephiadm-usercerts"
section: "7"
letter: "e"
url: "/docs/linux/man/7-eurephiadm-usercerts/"
description: "eurephiadm-usercerts – Managing user accounts and certificate relations"
---

<p><b>eurephiadm-usercerts</b> <br/> - Managing user accounts and certificate relations</p> <h2>DESCRIPTION</h2>
<p>For a user to connect to a eurephia enabled OpenVPN server, a user account must have been created and activated and an SSL certificate available to the user must have been registered. The user account and certificate the user may use must then be linked together, and this linking the <b>eurephiadm usercert</b> command takes care of.</p>
<p>It is also this relation which gives you the option to control which network resources the VPN clients may access, by assigning a firewall profile to such user-certificate links.</p>
<p>Available modes for the <b>usercerts</b> command are:</p>
<dl> 
<dt><b>-A</b> | <b>--add</b></dt> 
<dd>Register a new certificate and user-cert link</dd> 
<dt><b>-D</b> | <b>--delete</b></dt> 
<dd>Delete a certificate and user-cert link</dd> 
<dt><b>-S</b> | <b>--set-fwprofile</b></dt> 
<dd>Sets the firewall access profile for a user-cert link</dd> 
<dt><b>-l</b> | <b>--list</b></dt> 
<dd>List all registered user-cert links</dd> 
<dt><b>-h</b> | <b>--help</b> &lt;mode&gt;</dt> 
<dd>Help about a specific mode</dd>
</dl>
<p>The list mode will list all registered links between user accounts and certificates.</p> <h2>LIST MODE</h2>
<p>The list mode will show all registered user-certificate links</p>
<dl> 
<dt><b>-S</b> | <b>--sort</b> &lt;sort keys&gt;</dt> 
<dd>Define the sorting of the list <p>Valid sort keys are:</p> </dd>
<dd><b>uid</b> <br/> Nummeric User ID</dd> 
 
<dd><b>certid</b> <br/> Nummeric Certificate ID</dd> 
 
<dd><b>accessprofile</b> <br/> Nummeric firewall profile ID</dd> 
 
<dd><b>registered</b> <br/> According to when the user-cert was registered</dd> 
 
<dd><b>uicid</b> <br/> Nummeric user-cert link ID</dd></dl> <h2>SET FW PROFILE MODE</h2>
<p>The set-fwprofile mode will update the firewall access profile for a given user-cert link</p>
<p>Options: (both required)</p>
<dl> 
<dt><b>-n</b> | <b>--uicid</b></dt> 
<dd>Unique record id of certificate and user account link</dd> 
<dt><b>-a</b> | <b>--accessprofile</b></dt> 
<dd>Firewall profile ID</dd>
</dl> <h2>ADD MODE</h2>
<p>The add mode will register a new link between a user account and a certificate.</p>
<dl> 
<dt><b>-c</b> | <b>--certid</b></dt> 
<dd>Required - Certificate ID</dd> 
<dt><b>-i</b> | <b>--uid</b></dt> 
<dd>Required - User account ID</dd> 
<dt><b>-a</b> | <b>--accessprofile</b></dt> 
<dd>Firewall profile ID to use for this access</dd>
</dl> <h2>DELETE MODE</h2>
<p>The delete mode will delete a link between a user account and a certificate.</p>
<dl> 
<dt><b>-c</b> | <b>--certid</b></dt> 
<dd>Certificate ID</dd> 
<dt><b>-i</b> | <b>--uid</b></dt> 
<dd>User account ID</dd> 
<dt><b>-n</b> | <b>--uicid</b></dt> 
<dd>Unique record id of certificate and user account link</dd> 
<dt><b>-a</b> | <b>--accessprofile</b></dt> 
<dd>Firewall profile ID</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-eurephiadm-users/">eurephiadm-users</a></b>(7), <b><a href="/docs/linux/man/7-eurephiadm-certs/">eurephiadm-certs</a></b>(7), <b><a href="/docs/linux/man/7-eurephiadm-fwprofiles/">eurephiadm-fwprofiles</a></b>(7)</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2008-2012 David Sommerseth &lt;dazo@users.sourceforge.net&gt;</p>

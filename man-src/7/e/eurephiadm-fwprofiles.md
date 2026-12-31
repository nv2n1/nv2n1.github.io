---
title: "eurephiadm-fwprofiles(7)"
name: "eurephiadm-fwprofiles"
section: "7"
letter: "e"
url: "/docs/linux/man/7-eurephiadm-fwprofiles/"
description: "eurephiadm-fwprofiles – Configuring eurephia firewall profiles"
---

<p>eurephiadm-fwprofiles – Configuring eurephia firewall profiles</p> <h2>SYNOPSIS</h2>
<p>eurephiadm fwprofiles --list|-l [-v|--verbose] [-a|--accessprofile &lt;acc. ID&gt;] [-f|--fw-destination &lt;name&gt;] [-i|--uid &lt;user ID&gt;] [-n|--username &lt;username&gt;] [-c|--certid &lt;cert ID&gt;] [-e|--email &lt;e-mail address&gt;] [-d|--digest &lt;certificate SHA1 digest&gt;] eurephiadm fwprofiles --add|-A [-d|--description &lt;Description&gt;] [-f|--fw-destination &lt;name&gt;] eurephiadm fwprofiles --delete|-D [-a|--accessprofile &lt;acc. ID&gt;] [-f|--fw-destination &lt;name&gt;]</p><h2>DESCRIPTION</h2>
<p>The eurephia plug-in can take advantage of the OS firewall to give a fine grained access control of each OpenVPN client. The preconfigured firewall chains available to eurephia needs to be defined using this eurephiadm command. When the firewall profiles are defined here, they can be assigned to the different user accesses you have enabled.</p> <h2>MODES</h2>
<p>Available modes for the fwprofiles command are:</p>
<dl> 
<dt><b>-A | --add</b></dt> 
<dd>[-d|--description &lt;Description&gt;] [-f|--fw-destination &lt;name&gt;] <br/> Add a new firewall profile. Both <b>--description</b> and <b>--fw-destination</b> are required. The <b>--description</b> is just to give a human readable description of the firewall profile name and is only used in the different reports available in <b>eurephiadm</b>.</dd> 
<dt><b>-D | --delete</b></dt> 
<dd>[-a|--accessprofile &lt;acc. ID&gt;] [-f|--fw-destination &lt;name&gt;] <br/> Delete a firewall profile. Either <b>--accessprofile</b> or <b>--fw-destination</b> must be provided.</dd> 
<dt><b>-l | --list</b></dt> 
<dd>[-v|--verbose] [-a|--accessprofile &lt;acc. ID&gt;] [-f|--fw-destination &lt;name&gt;] [-i|--uid &lt;user ID&gt;] [-n|--username &lt;username&gt;] [-c|--certid &lt;cert ID&gt;] [-e|--email &lt;e-mail address&gt;] [-d|--digest &lt;certificate SHA1 digest&gt;] <br/> List available firewall profiles. Without any arguments, a simple overview over all registered firewall profiles. If the <b>--verbose</b> argument is given, the list will be more comprehensive.</dd>
<dd>The rest of the arguments are filters which is used to reduce the length of the list. Multiple filters may be added, but they will only work as additional &quot;AND&quot; argument in the query.</dd></dl>
<dl> 
<dt><b>-h | --help</b></dt> 
<dd>&lt;mode&gt; Show a help screen. Without any arguments, all modes are listed. Providing a mode will show more information about the chosen mode.</dd>
</dl> <h2>FILTERS</h2>
<p>These filters are used by the <b>--list</b> mode.</p>
<dl> 
<dt><b>-a</b> | <b>--accessprofile</b> &lt;id&gt;</dt> 
<dd>Numeric ID defining the access profile ID.</dd> 
<dt><b>-f</b> | <b>--fw-destination</b> &lt;name&gt;</dt> 
<dd>The firewall reference for the chain used by the OS when filtering the OpenVPN client traffic.</dd> 
<dt><b>-i</b> | <b>--uid</b> &lt;user id&gt;</dt> 
<dd>Numeric user ID</dd> 
<dt><b>-n</b> | <b>--username</b> &lt;username&gt;</dt> 
<dd>User name</dd> 
<dt><b>-c</b> | <b>--certid</b> &lt;certid&gt;</dt> 
<dd>Numeric reference to a certificate</dd> 
<dt><b>-e</b> | <b>--email</b> &lt;email addr&gt;</dt> 
<dd>e-mail address in certificates</dd> 
<dt><b>-d</b> | <b>--digest</b> &lt;SHA1 digest&gt;</dt> 
<dd>Certificate SHA1 digest</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-eurephiadm/">eurephiadm</a></b>(7), <b><a href="/docs/linux/man/7-eurephiadm-usercerts/">eurephiadm-usercerts</a></b>(7)</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2008-2012 David Sommerseth &lt;dazo@users.sourceforge.net&gt;</p>

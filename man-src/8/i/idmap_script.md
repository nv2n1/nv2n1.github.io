---
title: "idmap_script(8)"
name: "idmap_script"
section: "8"
letter: "i"
url: "/docs/linux/man/8-idmap_script/"
description: "idmap_script – Samba's idmap_script Backend for Winbind"
---

<p>idmap_script – Samba's idmap_script Backend for Winbind</p> <h2>DESCRIPTION</h2>
<p>The idmap_script plugin is a substitute for the idmap_tdb2 backend used by winbindd for storing SID/uid/gid mapping tables in clustered environments with Samba and CTDB. It is a read only backend that uses a script to perform mapping.</p>
<p>It was developed out of the idmap_tdb2 back end and does not store SID/uid/gid mappings in a TDB, since the winbind_cache tdb will store the mappings once they are provided.</p> <h2>IDMAP OPTIONS</h2>
<p>range = low - high</p>
<p>Defines the available matching uid and gid range for which the backend is authoritative.</p>
<p>script</p>
<p>This option can be used to configure an external program for performing id mappings.</p> <h2>IDMAP SCRIPT</h2>
<p>The script idmap backend supports an external program for performing id mappings through the /etc/samba/smb.conf option <i>idmap config * : script</i> or its deprecated legacy form <i>idmap : script</i>.</p>
<p>The script should accept the following command line options.</p>
 <pre>	SIDTOID S-1-xxxx
	IDTOSID UID xxxx
	IDTOSID GID xxxx
	IDTOSID XID xxxx</pre> <p>And it should return one of the following responses as a single line of text.</p>
 <pre>	UID:yyyy
	GID:yyyy
	XID:yyyy
	SID:ssss
	ERR:yyyy</pre> <p>XID indicates that the ID returned should be both a UID and a GID. That is, it requests an ID_TYPE_BOTH, but it is ultimately up to the script whether or not it can honor that request. It can choose to return a UID or a GID mapping only.</p> <h2>EXAMPLES</h2>
<p>This example shows how script is used as the default idmap backend using an external program via the script parameter:</p>
 <pre>	[global]
	idmap config * : backend = script
	idmap config * : range = 1000000-2000000
	idmap config * : script = /usr/local/samba/bin/idmap_script.sh</pre> <p>This shows a simple script to partially perform the task:</p>
 <pre>	#!/bin/sh
	#
	# Uncomment this if you want some logging
	#echo $@ &gt;&gt; /tmp/idmap.sh.log
	if [ &quot;$1&quot; == &quot;SIDTOID&quot; ]
	then
		# Note. The number returned has to be within the range defined
		#echo &quot;Sending UID:1000005&quot; &gt;&gt; /tmp/idmap.sh.log
		echo &quot;UID:1000005&quot;
		exit 0
	else
		#echo &quot;Sending ERR: No idea what to do&quot; &gt;&gt; /tmp/idmap.sh.log
		echo &quot;ERR: No idea what to do&quot;
		exit 1
	fi</pre> <p>Clearly, this script is not enough, as it should probably use wbinfo to determine if an incoming SID is a user or group SID and then look up the mapping in a table or use some other mechanism for mapping SIDs to UIDs and etc.</p>
<p>Please be aware that the script is called with the _NO_WINBINDD environment variable set to 1. This prevents recursive calls into winbind from the script both via explicit calls to wbinfo and via implicit calls via nss_winbind. For example a call to ls -l could trigger such an infinite recursion.</p>
<p>It is safe to call wbinfo -n and wbinfo -s from within an idmap script. To do so, the script must unset the _NO_WINBINDD environment variable right before the call to wbinfo and set it to 1 again right after wbinfo has returned to protect against the recursion.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>

---
title: "zctl(1)"
name: "zctl"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zctl/"
description: "zctl – zephyr control program"
---

<p>zctl – zephyr control program</p> <h2>SYNOPSIS</h2>
<pre><code>zctl [ options ]</code></pre><h2>DESCRIPTION</h2>
<p><i>Zctl</i> is a general purpose control program for the <i>Zephyr(1)</i> Notification Service. It allows the user to subscribe to specific notice types, to save the subscriptions in a file (default $HOME/.zephyr.subs), to change his location information, and to send control messages to the HostManager, <i>zhm(8),</i> and the WindowGram client, <i>zwgc(1).</i></p>
<p>The commands may be typed on the command line, or may be entered interactively by just typing <i>zctl</i> and then typing commands to the prompt. <br/> <b>NOTE:</b> For all commands accepting an optional <i>recipient</i> argument, the <i>recipient</i> defaults to your Kerberos principal. You may also subscribe to recipient ``<i>*</i>''. If you specify a recipient, it is silently converted to ``<i>*</i>''. <br/> The commands are as follows:</p>
<dl> 
<dt><b>add <i>class instance</i> [ <i>recipient</i> ]</b></dt> 
<dd>Subscribe to <i>class, instance, recipient</i>, and add this triplet to the subscriptions file.</dd> 
<dt><b>add_unsubscription <i>class instance</i> [ <i>recipient</i> ]</b></dt> 
<dd>Unsubscribe to <i>class, instance, recipient</i>, and add this triplet to the subscriptions file as an un-subscription. For an explanation of un-subscriptions, see below.</dd> 
<dt><b>cancel</b></dt> 
<dd>Cancel all subscriptions.</dd> 
<dt><b>defaults</b></dt> 
<dd>Retrieve the default subscription list from the Zephyr server.</dd> 
<dt><b>delete <i>class instance</i> [ <i>recipient</i> ]</b></dt> 
<dd>Unsubscribe to <i>class, instance, recipient</i>, and remove this triplet from the subscriptions file.</dd> 
<dt><b>delete_unsubscription <i>class instance</i> [ <i>recipient</i> ]</b></dt> 
<dd>Unsubscribe to <i>class, instance, recipient</i>, and remove this triplet from the subscriptions file as an un-subscription.</dd> 
<dt><b>file [ <i>file</i> ]</b></dt> 
<dd>Set default subscriptions file to <i>file</i>. If <i>file</i> isn't specified, show what the current subscriptions file is.</dd> 
<dt><b>flush_locs [ <i>user</i> ]</b></dt> 
<dd>Tell the Zephyr servers to flush all location information associated with <i>user</i>, or with the user running the command if none is given. This should only be used to remove any incorrect data that may have been left after a system crash. Note that only Operations staff may flush location information associated with another user.</dd> 
<dt><b>flush_subs [ <i>recipient</i> ]</b></dt> 
<dd>Tell the Zephyr servers to flush all of <i>recipient</i>'s subscriptions, This differs from the cancel command in that it affects subscriptions for all of <i>recipient</i>'s clients. Note that only Operations staff may flush the subscriptions of another user.</dd> 
<dt><b>hide</b></dt> 
<dd>Hide your location as maintained by the Zephyr server. This does not affect the value of the exposure variable (see below, under <b>set).</b></dd> 
<dt><b>hm_flush</b></dt> 
<dd>Tell the HostManager, <i>zhm(8),</i> to ask the server to flush all state associated with the current host.</dd> 
<dt><b>list [ <i>file</i> ]</b></dt> 
<dd>List contents of current subscriptions file or <i>file.</i> Any macros in the file (see below) are displayed verbatim and not expanded.</dd> 
<dt><b>list_requests</b></dt> 
<dd>List all available commands. May be abbreviated by '?'.</dd> 
<dt><b>load [ <i>file</i> ]</b></dt> 
<dd>Subscribe to all subscription triplets and unsubscribe to all un-subscription triplets in current subscriptions file or <i>file</i>.</dd> 
<dt><b>new_server</b></dt> 
<dd>Tell the HostManager, <i>zhm(8),</i> to find a new Zephyr server.</dd> 
<dt><b>quit</b></dt> 
<dd>Exit from <i>zctl.</i></dd> 
<dt><b>retrieve</b></dt> 
<dd>Retrieve all current subscriptions from the Zephyr server. These include subscriptions that might have been made by other programs, such as <i>znol(1).</i></dd> 
<dt><b>save [ <i>file</i> ]</b></dt> 
<dd>Save all current subscriptions (as returned by the Zephyr server) into current subscriptions file or <i>file</i>. The file will be replaced.</dd> 
<dt><b>set <i>var</i> [ <i>value</i> ]</b></dt> 
<dd>Set the value of Zephyr variable <i>var</i> to <i>value</i>, or null if no <i>value</i> is specified. The variable <b>exposure</b> has special significance, and can only be set to the values none, opstaff, realm-visible, realm-announced, net-visible, and net-announced. Setting this variable immediately updates the information in the Zephyr servers (see below for an explanation of the exposure levels). In addition, setting this variable to none automatically performs the equivalent of a <b>wg_shutdown</b> command, and setting it to one of the other values automatically performs the equivalent of a <b>wg_startup</b> command. <br/> The variable <b>resolved_addresses</b> determines whether zwgc will, for an IP address indicating the origin of a message, attempt to look up the hostname corresponding to that IP address. The value none indicates that hostnames will never be found, and that the zwgc fromhost variable will thus always contain an IP address (in dotted-decimal form). The value all indicates that there will always be an attempt to look up a hostname. Note that in this case, if you have any subscriptions with recipient ``<i>*</i>'', these subscriptions may be revealed to other Zephyr users who operate their own DNS name servers. Any other value is interpreted as a regular expression; hostname lookup attempts will occur only if the IP address matches this regular expression. <br/> Any variable settings you make will be stored in <i>$HOME/.zephyr.vars</i></dd> 
<dt><b>show <i>var</i> [ <i>var</i>  ... ]</b></dt> 
<dd>Show the value of the specified Zephyr variables. If a variable is not defined in the user's own variables file, the system variables file (<i>/etc/zephyr/zephyr.vars</i>) is searched for a default value.</dd> 
<dt><b>subscribe <i>class instance</i> [ <i>recipient</i> ]</b></dt> 
<dd>Subscribe to <i>class, instance, recipient</i>, but don't add this triplet to the subscriptions file.</dd> 
<dt><b>unhide</b></dt> 
<dd>Make your location as maintained by the Zephyr server visible. This does not affect the value of the exposure variable.</dd> 
<dt><b>unload [ <i>file</i> ]</b></dt> 
<dd>Unsubscribe to all subscription triplets in current subscriptions file or <i>file</i>. Un-subscriptions in the file are ignored.</dd> 
<dt><b>unset <i>var</i> [ <i>var</i>  ... ]</b></dt> 
<dd>Delete the definitions of the specified Zephyr variables.</dd> 
<dt><b>unsubscribe <i>class instance</i> [ <i>recipient</i> ]</b></dt> 
<dd>Unsubscribe to <i>class, instance, recipient</i>, but don't remove this triplet from the subscriptions file.</dd> 
<dt><b>wg_exit</b></dt> 
<dd>Tell the WindowGram client, <i>zwgc(1),</i> to exit.</dd> 
<dt><b>wg_read</b></dt> 
<dd>Tell the WindowGram client, <i>zwgc(1),</i> to reread its description file.</dd> 
<dt><b>wg_shutdown</b></dt> 
<dd>Tell the WindowGram client to shutdown; this causes it to ignore all notices until a wg_startup command is issued.</dd> 
<dt><b>wg_startup</b></dt> 
<dd>Tell the WindowGram client to start accepting notices again; useful after a wg_shutdown command has been issued.</dd>
</dl> <h2>MACROS and SUBSCRIPTION FILES</h2>
<p>There are three macros, <i>%host%, %canon%, and<i> %me%. %host%</i></i> <i>is converted to the current hostname, </i><i>%canon%</i> is converted to the official hostname as returned by <i><a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a>(3),</i> and <i>%me%</i> is converted to your Kerberos principal. These macros can be used in your <i>$HOME/.zephyr.subs</i> file or as arguments to commands to specify the <i>class</i> or <i>instance</i> fields. A sample <i>$HOME/.zephyr.subs</i> file might contain the following:</p>

<pre>	message,urgent,%me%
	syslog,%host%,*
	mail,pop,%me%</pre>
<p><i>Zctl</i> reads the environment variable <b>WGFILE</b>, to find the name of the file where the windowgram port resides. If <b>WGFILE</b> is not set, the file name defaults to /tmp/wg.<i>uid</i>, where <i>uid</i> is the user's UNIX uid.</p> <h2>UN-SUBSCRIPTIONS</h2>
<p>The zephyr server, <i>zephyrd(8),</i> maintains default subscriptions which are automatically added to all users' subscriptions at the time of their first subscription during a login session. If you wish to automatically remove some of these default subscriptions, you use <b>un-subscriptions.</b> When you <b>load</b> a subscription file containing un-subscriptions, the un-subscriptions are automatically sent to the server as if you had used the <b>unsubscribe</b> command.</p> <h2>EXPOSURE LEVELS</h2>
<p>The different exposure levels affect the operation of zephyr and its interaction with the user, as follows:</p>
<dl> 
<dt><i>none</i></dt> 
<dd>This completely disables Zephyr for the user. The user is not registered with Zephyr. No user location information is retained by Zephyr. No login or logout announcements will be sent. No subscriptions will be entered for the user, and no notices will be displayed by <i>zwgc(1).</i></dd> 
<dt><i>opstaff</i></dt> 
<dd>The user is registered with Zephyr. No login or logout announcements will be sent, and location information will only be visible to Operations staff. Default subscriptions and any additional personal subscriptions will be entered for the user.</dd> 
<dt><i>realm-visible</i></dt> 
<dd>The user is registered with Zephyr. User location information is retained by Zephyr and made available only to users within the user's Kerberos realm. No login or logout announcements will be sent. This is the system default. Default subscriptions and any additional personal subscriptions will be entered for the user.</dd> 
<dt><i>realm-announced</i></dt> 
<dd>The user is registered with Zephyr. User location information is retained by Zephyr and made available only to users authenticated within the user's Kerberos realm. Login and logout announcements will be sent, but only to users within the user's Kerberos realm who have explicitly requested such via subscriptions. Default subscriptions and any additional personal subscriptions will be entered for the user.</dd> 
<dt><i>net-visible</i></dt> 
<dd>The user is registered with Zephyr. User location information is retained by Zephyr and made available to any authenticated user who requests such. Login and logout announcements will be sent only to users within the user's Kerberos realm who have explicitly requested such via subscriptions. Default subscriptions and any additional personal subscriptions will be entered for the user.</dd> 
<dt><i>net-announced</i></dt> 
<dd>The user is registered with Zephyr. User location information is retained by Zephyr and made available to any authenticated user who requests such. Login and logout announcements will be sent to any user has requested such. Default subscriptions and any additional personal subscriptions will be entered for the user.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>zctl</b></dt> 
<dd>Runs <i>zctl</i> in interactive mode.</dd> 
<dt><b>zctl load</b></dt> 
<dd>Load subscriptions and un-subscriptions from <i>$HOME/.zephyr.subs</i> file.</dd> 
<dt><b>zctl sub message personal</b></dt> 
<dd>Subscribe to personal messages, but don't add this to the subscriptions file.</dd> 
<dt><b>zctl save</b></dt> 
<dd>Save all current subscriptions to the default subscriptions file.</dd> 
<dt><b>zctl set exposure none</b></dt> 
<dd>Set your exposure level to `none', effectively turning off Zephyr.</dd>
</dl> <h2>SEE ALSO</h2>
<p>zephyr(1), zwgc(1), zhm(8), zephyrd(8) <a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a>(3) <br/> Project Athena Technical Plan Section E.4.1, `Zephyr Notification Service'</p> <h2>FILES</h2>
<p>/tmp/wg.* <br/> $HOME/.zephyr.subs <br/> $ZEPHYR_VARS or $HOME/.zephyr.vars <br/> /etc/zephyr/zephyr.vars</p> <h2>AUTHOR</h2>
<p>Robert S. French (MIT-Project Athena)</p>
 <h2>RESTRICTIONS</h2>
<p>Copyright (c) 1987,1988 by the Massachusetts Institute of Technology. All Rights Reserved. <br/> <i>zephyr(1)</i> specifies the terms and conditions for redistribution.</p>

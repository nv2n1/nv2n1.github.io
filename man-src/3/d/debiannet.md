---
title: "debiannet(3)"
name: "debiannet"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debiannet/"
description: "debiannet – create, remove, enable or disable entry in /etc/inetd."
---

<p>DebianNet – create, remove, enable or disable entry in /etc/inetd.</p> <h2>DESCRIPTION</h2>
<p>You can use the functions in <b>DebianNet</b> to to add, remove, enable or disable entries in the <i>/etc/inetd.conf</i> file. After the <i>/etc/inetd.conf</i> file has been changed, a <b>SIGHUP</b> signal will be sent to the inetd process to make sure that inetd will use the new <i>/etc/inetd.conf</i> file. The functions can also be used to add entries that are commented out by default. They will be treated like normal entries. That also means that if you already have an entry that is commented out you can't add an entry for the same service without removing the old one first.</p>
<p>The <b>DebianNet</b> functions treat entries that are commented out by a single '<b>#</b>' character as entries that have been commented out by a user. It will not change such entries.</p>
<p>For shell scripts you can also use the <b>update-inetd</b> command. See <b><a href="/docs/linux/man/8-update-inetd/">update-inetd</a></b>(8) for further information.</p> <h2>VARIABLES</h2>
<dl> 
<dt>$DebianNet::INETD_CONF</dt> 
<dd>Contains a scalar filename to use as the inetd config file (e.g. for testing purposes). <p>Defaults to <i>/etc/inetd.conf</i>.</p> </dd> 
<dt>$DebianNet::SEP</dt> 
<dd>Contains the entry comment characters. This is only necessary if you have to deal with two (or more) services of the same name. <p>Defaults to &quot;<b>#&lt;off&gt;# </b>&quot; as the comment characters.</p> </dd> 
<dt>$DebianNet::MULTI</dt> 
<dd>Contains a boolean that decides whether to disable/remove more than one entry at a time. If you try to remove more than one entry at a time without using this option the program will show a warning and will ask the user whether to continue. <p>Defaults to false.</p> </dd> 
<dt>$DebianNet::VERBOSE</dt> 
<dd>Contains a boolean to select whether to explain verbosely what is being done. <p>Defaults to false.</p> </dd>
</dl> <h2>FUNCTIONS</h2>
<dl> 
<dt>$rc = DebianNet::add_service($newentry, $group)</dt> 
<dd>Add $newentry to the group $group of the <i>/etc/inetd.conf</i> file. If the entry already exist it will be enabled (it will also detect entries with different program options). Using $group is optional (the default group is the group OTHER). If the group does not exist the entry will be placed at the end of the file. <p>Returns 1 on success, and -1 on failure. This function might call <b>exit</b>() due to debconf prompt answers.</p> </dd> 
<dt>$rc = DebianNet::remove_service($entry)</dt> 
<dd>Remove $entry from <i>/etc/inetd.conf</i>. You can use a regular expression to remove the entry. <p>Returns 1 on success, and -1 on failure.</p> </dd> 
<dt>$rc = DebianNet::disable_service($service, $pattern)</dt> 
<dd>Disable $service (e.g. &quot;<i>ftp</i>&quot;) in <i>/etc/inetd.conf</i>. Using $pattern is optional (see <b>enable_service()</b>). <p>Returns 1 on success, and -1 on failure.</p> </dd> 
<dt>$rc = DebianNet::enable_service($service, $pattern)</dt> 
<dd>Enable $service (e.g. &quot;<i>ftp</i>&quot;) in <i>/etc/inetd.conf</i>. Using $pattern is optional. It can be used to select a service. You only need this option if you have two (or more) services of the same name. <p>An example: you have three <i>ftp</i> entries in the <i>/etc/inetd.conf</i> file (all disabled by default) and you want to enable the entry which uses the <i>vsftpd</i> daemon. To do this, use the pattern &quot;<i>vsftpd</i>&quot; (or any other regular expression that matches this entry).</p> <p>Returns 1 on success, and -1 on failure.</p> </dd>
</dl> <h2>CHANGES</h2> <h3>Version 1.13</h3>
<p>New variables: $VERSION, $VERBOSE, $MULTI, $SEP, $INETD_CONF.</p>
<p>Deprecated variables: $version, $verbose, $multi, $sep, $inetdcf.</p>

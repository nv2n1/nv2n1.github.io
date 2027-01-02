---
title: "xpacommon(7)"
name: "xpacommon"
section: "7"
letter: "x"
url: "/docs/linux/man/7-xpacommon/"
description: "XPACommon – Getting Common Information About Access Points"
---

<p><b>XPACommon - Getting Common Information About Access Points</b></p> <h2>SYNOPSIS</h2>
<pre><code>There are various kinds of generic information you can retrieve about an XPA access point by using the xpaget command.</code></pre><h2>DESCRIPTION</h2>
<p>You can find out which XPA access points have been registered with the currently running XPA name server by executing the xpaget command to retrieve info from the XPA name server:</p>

<pre>  xpaget xpans
</pre>
<p>If, for example, the stest test server program is running, the following XPA access points will be returned (the specifics of the returned info will vary for different machines and users):</p>

<pre>  XPA xpa gs 838e2f67:1262 eric
  XPA xpa1 gs 838e2f67:1266 eric
  XPA c_xpa gs 838e2f67:1267 eric
  XPA i_xpa i 838e2f67:1268 eric
</pre>
<p>Note that access to this information is subject to the usual XPA Access Control restrictions.</p>
<p>Each XPA access point supports a number of reserved sub-commands that provide access to different kinds of information, e.g. the access control for that access point. These sub-commands can be executed by using xpaset or xpaget at the command line, or <i>XPAGet()</i> or <i>XPASet()</i> in programs, e.g:</p>

<pre>  xpaget ds9 -acl
  xpaget ds9 -help
  xpaget ds9 env FOO
  xpaset -p ds9 env FOO foofoo
</pre>
<p>With the exception of <b>-help</b> and <b>-version</b>, reserved sub-commands are available only on the machine on which the XPA server itself is running.</p>
<p>The following reserved sub-commands are defined for all access points:</p>
<ul> <li><b>-acl</b> get (set) the access control list [options: host type acl, for set] <p>The 'xpaset' option allows you to add a new acl for a given host, or change the acl for an existing host. See XPA Access Control for more information. This access point is available only on the server machine.</p> </li> <li><b>-env</b> get (set) an environment variable [options: name (value, for set)] <p>The 'xpaget' option will return the value of the named environment variable. The 'xpaset' option will set the value of the names variable to the specified value. This access point is available only on the server machine. (Please be advised that we have had problems setting environment variables in static Tcl/Tk programs such as ds9 running under Linux.)</p> </li> <li><b>-clipboard</b> set(get) information on a named clipboard <p>Clients can store ASCII state information on any number of named clipboards. Clipboards of the same name created by clients on different machines are kept separate. The syntax for creating a clipboard is:</p>  <pre>  [data] | xpaset [server] -clipboard add|append [clipboard_name]
  xpaset -p [server] -clipboard delete [clipboard_name]
    </pre> <p>Use &quot;add&quot; to create a new clipboard or replace the contents of an existing one. Use &quot;append&quot; to append to an existing clipboard.</p> <p>Information on a named clipboard is retrieved using:</p>  <pre>  xpaget [server] -clipboard [clipboard_name]
    </pre> </li> <li><b>-exec</b> set: execute commands from buffer [options: none] <p>If -exec is specified in the paramlist of an 'xpaset' call, then further sub-commands will be retrieved from the data buffer.</p> </li> <li><b>-help</b> get: return help string for this XPA or sub-command [options: name (for sub-commands)] <p>Each XPA access point and each XPA sub-command can have a help string associated with it that is specified when the access point is defined. The -help option will return this help string. For XPA access points that contain user-defined sub-commands, you can get the help string for a particular sub-command by specifying its name, or else get the help strings for all sub-commands if not name is specified.</p> </li> <li><b>-ltimeout</b> get (set) the long timeout value [options: seconds|reset] <p>The 'xpaget' option will return the value of the long timeout (in seconds). The 'xpaset' option will set the value of the long timeout. If &quot;reset&quot; is specified, then the timeout value will be reset to the default value.</p> </li> <li><b>-nsconnect</b> set: re-establish name server connection to all XPA's [options: none] <p>If the XPA Name Server (xpans) process has terminated unexpectedly and then re-started, this sub-command can be used to re-establish the connection. You use it by sending the command to the [name:port] or [file] of the access point instead of to the XPA name (since the latter requires the xpans connection!):</p>  <pre>  xpaset -p 838e2f67:1268 -nsconnect
    </pre> <p>See xpans for more information.</p> </li> <li><b>-nsdisconnect</b> set: break name server connection to all XPA's [options: none] <p>This sub-command will terminate the connection to the XPA Name Server (xpans), thereby making all access points inaccessible except through their underlying [name:port] or [file] identifiers. I forget why we added it, it seems pretty useless.</p> </li> <li><b>-stimeout</b> get (set) the short timeout value [options: seconds|reset] <p>The 'xpaget' option will return the value of the short timeout (in seconds). The 'xpaset' option will set the value of the short timeout. If &quot;reset&quot; is specified, then the timeout value will be reset to the default value.</p> </li> <li><b>-remote</b> set: register xpa with remote server [options: host[:port] [acl]] [-proxy] <p>This sub-command will register the XPA access point with the XPA name server (xpans) on the specified host (which must already be running). The specified host also is given access control to the access point, using the specified acl or the default acl of &quot;+&quot; (meaning the remote host can xpaset, xpaget, xpainfo or xpaaccess). If the acl is specified as &quot;-&quot;, then the access point is unregistered. See Communication Between Machines for more information on how this sub-command is used.</p> </li> <li><b>-version</b> get: return XPA version string [options: none] <p>The version refers to the version of XPA used to define this access point (currently something like 2.0).</p> </li>
</ul>
<p>You can add your own reserved commands to all XPA access points by using the <i>XPACmdAdd()</i> routine, passing the XPA handle returned by <i>XPA XPAGetReserved(void)</i> as the first argument. Note again that these will only be available on the machine where the XPA service is running.</p> <h2>SEE ALSO</h2>
<p>See xpa(n) for a list of XPA help pages</p>

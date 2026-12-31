---

title: "icegridadmin(1)"
name: "icegridadmin"
section: "1"
letter: "i"
url: "/docs/linux/man/1-icegridadmin/"
description: "icegridadmin – The IceGrid command-line administrative utility."
---

<p>icegridadmin – The IceGrid command-line administrative utility.</p>
 <h2>SYNOPSIS</h2>
<pre><code>icegridadmin [options]</code></pre><h2>DESCRIPTION</h2>
<p>The icegridadmin utility is a command-line tool for administering an IceGrid domain. Deploying an application with this utility requires an XML file that defines the descriptors. Full documentation for icegridadmin is available online at: <br/> https://docs.zeroc.com/ice/3.8/cpp/icegridadmin-command-line-tool</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show program help.  </dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display the Ice version.  </dd> 
<dt><b>-e</b> <b>COMMANDS</b></dt> 
<dd>Execute COMMANDS.  </dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Print debug messages.  </dd> 
<dt><b>-s</b>, <b>--server</b></dt> 
<dd>Start icegridadmin as a server (to parse XML files).  </dd> 
<dt><b>-i</b>, <b>--instanceName</b></dt> 
<dd>Connect to the registry with the given instance name.  </dd> 
<dt><b>-H</b>, <b>--host</b></dt> 
<dd>Connect to the registry at the given host.  </dd> 
<dt><b>-P</b>, <b>--port</b></dt> 
<dd>Connect to the registry running on the given port.  </dd> 
<dt><b>-u</b>, <b>--username</b></dt> 
<dd>Login with the given username.  </dd> 
<dt><b>-p</b>, <b>--password</b></dt> 
<dd>Login with the given password.  </dd> 
<dt><b>-S</b>, <b>--ssl</b></dt> 
<dd>Authenticate through SSL.  </dd> 
<dt><b>-r</b>, <b>--replica</b> <b>NAME</b></dt> 
<dd>Connect to the replica NAME.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>icegriddb</b>(1), <b><a href="/docs/linux/man/1-icegridnode/">icegridnode</a></b>(1), <b><a href="/docs/linux/man/1-icegridregistry/">icegridregistry</a></b>(1)</p>

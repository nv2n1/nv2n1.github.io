---

title: "smproxy(1)"
name: "smproxy"
section: "1"
letter: "s"
url: "/docs/linux/man/1-smproxy/"
description: "smproxy – Session Manager Proxy"
---

<p>smproxy – Session Manager Proxy</p> <h2>SYNOPSIS</h2>
<pre><code>smproxy [-clientId id] [-restore saveFile] [-version]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-clientId <i>id</i></b></dt> 
<dd>Specifies the session ID used by <i>smproxy</i> in the previous session.</dd> 
<dt><b>-restore <i>saveFile</i></b></dt> 
<dd>Specifies the file used by <i>smproxy</i> to save state in the previous session.</dd> 
<dt><b>-version</b></dt> 
<dd>Prints the program version and exits.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>smproxy</i> allows X applications that do not support X11R6 session management to participate in an X11R6 session.</p>
<p>In order for <i>smproxy</i> to act as a proxy for an X application, one of the following must be true:</p>
<p>- The application maps a top level window containing the <b>WM_CLIENT_LEADER</b> property. This property provides a pointer to the client leader window which contains the <b>WM_CLASS</b>, <b>WM_NAME</b>, <b>WM_COMMAND</b>, and <b>WM_CLIENT_MACHINE</b> properties.</p>
<p>or ...</p>
<p>- The application maps a top level window which does not contain the <b>WM_CLIENT_LEADER</b> property. However, this top level window contains the <b>WM_CLASS</b>, <b>WM_NAME</b>, <b>WM_COMMAND</b>, and <b>WM_CLIENT_MACHINE</b> properties.</p>
<p>An application that support the <b>WM_SAVE_YOURSELF</b> protocol will receive a <b>WM_SAVE_YOURSELF</b> client message each time the session manager issues a checkpoint or shutdown. This allows the application to save state. If an application does not support the <b>WM_SAVE_YOURSELF</b> protocol, then the proxy will provide enough information to the session manager to restart the application (using <b>WM_COMMAND</b>), but no state will be restored.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-xsm/">xsm</a>(1)</p> <h2>AUTHOR</h2>
<p>Ralph Mor, X Consortium</p>

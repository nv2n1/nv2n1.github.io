---

title: "rmiregistry(1)"
name: "rmiregistry"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rmiregistry/"
description: "rmiregistry – create and start a remote object registry on the specified port on the current host"
---

<p>rmiregistry – create and start a remote object registry on the specified port on the current host</p> <h2>SYNOPSIS</h2>
<p>rmiregistry [options] [port]</p><dl> 
<dt><i>options</i></dt> 
<dd>This represents the option for the rmiregistry command. See <b>Options</b></dd> 
<dt><i>port</i></dt> 
<dd>The number of a port on the current host at which to start the remote object registry.</dd>
</dl><h2>DESCRIPTION</h2>
<p>The rmiregistry command creates and starts a remote object registry on the specified port on the current host. If the port is omitted, then the registry is started on port 1099. The rmiregistry command produces no output and is typically run in the background, for example:</p> <p>rmiregistry &amp;</p> <p>A remote object registry is a bootstrap naming service that's used by RMI servers on the same host to bind remote objects to names. Clients on local and remote hosts can then look up remote objects and make remote method invocations.</p>
<p>The registry is typically used to locate the first remote object on which an application needs to call methods. That object then provides application-specific support for finding other objects.</p>
<p>The methods of the java.rmi.registry.LocateRegistry class are used to get a registry operating on the local host or local host and port.</p>
<p>The URL-based methods of the java.rmi.Naming class operate on a registry and can be used to:</p>
<ul> <li>Bind the specified name to a remote object</li> <li>Return an array of the names bound in the registry</li> <li>Return a reference, a stub, for the remote object associated with the specified name</li> <li>Rebind the specified name to a new remote object</li> <li>Destroy the binding for the specified name that's associated with a remote object</li>
</ul> <h2>OPTIONS</h2>
<dl> 
<dt>-J<i>option</i></dt> 
<dd>Used with any Java option to pass the <i>option</i> following the -J (no spaces between the -J and the option) to the Java interpreter.</dd>
</dl>

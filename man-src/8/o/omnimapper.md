---
title: "omnimapper(8)"
name: "omnimapper"
section: "8"
letter: "o"
url: "/docs/linux/man/8-omnimapper/"
description: "omniMapper – Simple proxy for CORBA naming service from omniORB"
---

<p>omniMapper – Simple proxy for CORBA naming service from omniORB</p> <h2>SYNOPSIS</h2>
<pre><code>omniMapper [options]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>omniMapper</b> command.</p>
<p><b>omniMapper</b> is a simple daemon which listens on port 2809 (or any other port) and redirects IIOP requets for configured object keys to associated persistent IORs. It can be used to make a naming service (even an old non-INS aware version of omniNames or other ORB's naming service) appear on port 2809 with the object key <i>NameService</i>. The same goes for any other service you may wish to specify, such as an interace repository.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below. For a complete description, see the HTML pages included in the omniorb4-doc package.</p>
<dl> 
<dt><b>-port</b><i> port</i></dt> 
<dd>This allows you to choose a port other than 2809 to listen on.</dd> 
<dt><b>-config</b><i> config_file</i></dt> 
<dd>This specifies a location for the configuration file. The default name is <i>/etc/omniMapper.cfg</i>.</dd> 
<dt><b>-v</b></dt> 
<dd><b>omniMapper</b> does not normally print anything; this option makes it verbose so it prints configuration information and a record of the redirections it makes to standard output.</dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>The configuration file is very simple. Each line contains a string to be used as an object key, some white space and an IOR (or any valid URI) that it will redirect that object key to. Comments should be prefixed with a <i>#</i> character. For example: <br/> # Example omniMapper.cfg <br/> NameService IOR:000f... <br/> InterfaceRepository IOR:0100...</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-omninames/">omniNames</a></b>(8). <br/> The programs are documented fully by the HTML documentation in the omniorb4-doc package.</p> <h2>AUTHOR</h2>
<p>omniMapper was written by Duncan Grisby &lt;duncan@grisby.org&gt;</p>
<p>This manual page was written by Floris Bruynooghe &lt;floris.bruynooghe@gmail.com&gt;, for the Debian project (but may be used by others).</p>

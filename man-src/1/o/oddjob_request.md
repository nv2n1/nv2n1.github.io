---

title: "oddjob_request(1)"
name: "oddjob_request"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oddjob_request/"
description: "oddjob_request – send requests to oddjobd from the command line"
---

<p>oddjob_request – send requests to oddjobd from the command line</p>
 <h2>SYNOPSIS</h2>
<pre><code>oddjob_request [-t timeout] [-s service] [-o object] [-i interface] [-S] [ [request [arg1 ...]] | -I ]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>oddjob_request</i> application is a simple <i>oddjob</i> client application which can be used to invoke a particular method provided by the <i>oddjobd</i> server.</p>
<p>If no request is given as a command-line argument, <i>oddjob_request</i> will attempt to invoke the <i>list</i> method, which should list all methods for which the invoking user is authorized.</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><b>-S</b></dt> 
<dd>Connect to the session bus instead of the system bus. This option is primarily intended for use in testing. <i>com.redhat.oddjob</i>.</dd> 
<dt><b>-s</b> service</dt> 
<dd>The object is provided by the named service instead of <i>com.redhat.oddjob</i>.</dd> 
<dt><b>-o</b> object</dt> 
<dd>Invoke a method on the named object instead of <i>/com/redhat/oddjob</i>.</dd> 
<dt><b>-i</b> interface</dt> 
<dd>The method is part of the named interface instead of <i>com.redhat.oddjob</i>.</dd> 
<dt><b>-I</b></dt> 
<dd>Default to the method and interface names used for D-Bus introspection (<i>Introspect</i> and <i>org.freedesktop.DBus.Introspectable</i>,</dd> 
<dt><b>-t</b> timeout</dt> 
<dd>Wait at most <i>timeout</i> seconds for a response. The default is set by the D-Bus implementation, but is typically 25 seconds.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-oddjob-conf/">oddjob.conf</a></b>(5) <b><a href="/docs/linux/man/5-oddjobd-conf/">oddjobd.conf</a></b>(5) <b><a href="/docs/linux/man/8-oddjobd/">oddjobd</a></b>(8)</p>

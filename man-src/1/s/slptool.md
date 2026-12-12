---

title: "slptool(1)"
name: "slptool"
section: "1"
letter: "s"
url: "/docs/linux/man/1-slptool/"
description: "slptool – SLP command line tool"
---

<p> slptool &#8211; SLP command line tool</p>
<h2>SYNOPSIS</h2>
<p> <code>slptool</code> [<i>options</i>] <i>command-and-arguments</i></p>
<h2>OPTIONS</h2>
<dl>
<dd> options may be:</dd>
<dt> <code>-v</code> (or <code>--version</code>) displays the versions of slptool and OpenSLP.</dt>
<dt> <code>-s</code> (or <code>--scope</code>) followed by a comma-separated list of scopes.</dt>
<dt> <code>-l</code> (or <code>--language</code>) followed by a language tag.</dt>
<dt> <code>-t</code> (or <code>--time</code>) followed by a lifetime tag.</dt>
<dt> <code>-i</code> (or <code>--interfaces</code>) followed by a comma-separated list of interfaces.</dt>
<dt> <code>-u</code> (or <code>--unicastifc</code>) followed by a single interface.</dt>
<dd>command-and-arguments may be:</dd>
<dd>findsrvs service-type [filter]</dd>
<dd>findattrs url [attrids]</dd>
<dd>findsrvtypes [authority]</dd>
<dd>findscopes</dd>
<dd>register url [attrs]</dd>
<dd>deregister url</dd>
<dd>getproperty propertyname</dd></dl>
<h2>EXAMPLES</h2>
<dl>
<dd>slptool register service:myserv.x://myhost.com &quot;(attr1=val1),(attr2=val2)&quot;</dd>
<dd>slptool findsrvs service:myserv.x</dd>
<dd>slptool findsrvs service:myserv.x &quot;(attr1=val1)&quot;</dd>
<dd>slptool <code>-i</code> 10.77.13.240,192.168.250.240 findsrvs service:myserv.x</dd>
<dd>slptool <code>-u</code> 10.77.13.237 findsrvs service:myserv.x &quot;(attr1=val1)&quot;</dd>
<dd>slptool findattrs service:myserv.x://myhost.com</dd>
<dd>slptool findattrs service:myserv.x://myhost.com attr1</dd>
<dd>slptool <code>-i</code> 10.77.13.243 findattrs service:myserv.x://myhost.com attr1</dd>
<dd>slptool <code>-u</code> 10.77.13.237 findattrs service:myserv.x://myhost.com attr1</dd>
<dd>slptool deregister service:myserv.x://myhost.com</dd>
<dd>slptool getproperty net.slp.useScopes</dd></dl>

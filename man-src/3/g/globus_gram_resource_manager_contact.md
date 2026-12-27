---

title: "globus_gram_resource_manager_contact(3)"
name: "globus_gram_resource_manager_contact"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gram_resource_manager_contact/"
description: "globus_gram_resource_manager_contact – Resource Manager Contact."
---

<p>globus_gram_resource_manager_contact – Resource Manager Contact.</p>

<p>The resource manager contact string is used by the GRAM Client to connect to, authenticate to, and request service from a GRAM resource manager. The simplest contact string is just a host name, but additional fields may be present in the name to qualify the TCP port number it is listening on, the service name (for example, to choose a specific scheduler), and the subject name (security identity) of the resource manager.</p>

<p>For those resource manager contacts which omit the port, service or subject field the following defaults are used:</p>

<pre>port = 2119 (assigned by IANA)
service = jobmanager 
subject = subject based on hostname</pre>
<p>The following contain all of the acceptable formats of a GRAM Resource Manager Contact:</p>

<ul> <li>host</li> <li>host:port</li> <li>host:port/service</li> <li>host/service</li> <li>host:/service</li> <li>host::subject</li> <li>host:port:subject</li> <li>host/service:subject</li> <li>host:/service:subject</li> <li>host:port/service:subject</li>
</ul>
<p>Note: Any of the above forms may be preceded by an optional &quot;&lt;b&gt;https&lt;/b&gt;&lt;b&gt;://&lt;/b&gt;&quot;.</p>

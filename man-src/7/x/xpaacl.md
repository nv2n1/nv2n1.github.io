---
title: "xpaacl(7)"
name: "xpaacl"
section: "7"
letter: "x"
url: "/docs/linux/man/7-xpaacl/"
description: "XPAAcl – Access Control for XPA Messaging"
---

<p><b>XPAAcl - Access Control for XPA Messaging</b></p> <h2>SYNOPSIS</h2>
<p>XPA supports host-based access control for each XPA access point. You can enable/disable access control using the XPA_ACL environment variable. You can specify access to specific XPA access points for specific machines using the XPA_DEFACL and XPA_ACLFILE environment variables. By default, an XPA access point is accessible only to processes running on the same machine (same as X Windows).</p><h2>DESCRIPTION</h2>
<p>When INET sockets are in use (the default, as specified by the <i>XPA_METHOD</i> environment variable), XPA supports a host-based access control mechanism for individual access points. This mean that access can be specified for get, set, or info operations for each access point on a machine by machine basis. For LOCAL sockets, access is restricted (by definition) to the host machine.</p>
<p>XPA access control is enabled by default, but can be turned off by setting the <i>XPA_ACL</i> environment variable to <i>false</i>. In this case, any process can access any XPA server.</p>
<p>Assuming that access control is turned on, the ACL for an individual XPA access point is set up when that access point is registered (although it can be changed later on; see below). This can be done in one of two ways:</p>
<p>Firstly, the <i>XPA_ACLFILE</i> environment variable can defined to point to a file of access controls for individual access points. The format of this file is:</p>

<pre> class:name ip acl
</pre>
<p>The first argument is a template that specifies the class:name of the access point covered by this ACL. See XPA Access Points and Templates for more information about xpa templates.</p>
<p>The second argument is the IP address (in human-readable format) of the machine which is being given access. This argument can be <i>*</i> to match all IP addresses. It also can be <i></i><i>$host</i><i></i> to match the IP address of the current host.</p>
<p>The third argument is a string combination of <i>s</i>, <i>g</i>, or <i>i</i> to allow <i>xpaset</i>, <i>xpaget</i>, or <i>xpainfo</i> access respectively. The ACL argument can be <i>+</i> to give <i>sgi</i> access or it can be <i>-</i> to turn off all access.</p>
<p>For example,</p>

<pre>  *:xpa1  somehost sg
  *:xpa1  myhost +
  * * g
</pre>
<p>will allow processes on the machine somehost to make xpaget and xpaset calls, allow processes on myhost to make any call, and allow all other hosts to make xpaget (but not xpaset) calls.</p>
<p>Secondly, if the <i>XPA_ACLFILE</i> does not exist, then a single default value for all access points can be specified using the <i>XPA_DEFACL</i> environment variable. The default value for this variable is:</p>

<pre>  #define XPA_DEFACL &quot;*:* $host +&quot;
</pre>
<p>meaning that all access points are fully accessible to all processes on the current host. Thus, in the absence of any ACL environment variables, processes on the current host have full access to all access points created on that host. This parallels the X11 xhost mechanism.</p>
<p>Access to an individual XPA access point can be changed using the -acl parameter for that access point. For example:</p>

<pre>  xpaset -p xpa1 -acl &quot;somehost -&quot;
</pre>
<p>will turn off all access control for somehost to the xpa1 access point, while:</p>

<pre>  xpaset -p XPA:xpa1 -acl &quot;beberly gs&quot;
</pre>
<p>will give beberly xpaget and xpaset access to the access point whose class is XPA and whose name is xpa1.</p>
<p>Similarly, the current ACL for a given access point can be retrieved using:</p>

<pre>  xpaget xpa1 -acl
</pre>
<p>Of course, you must have xpaget access to this XPA access point to retrieve its ACL.</p>
<p>Note that the XPA access points registered in the <i>xpans</i> program also behave according to the ACL rules. That is, you cannot use xpaget to view the access points registered with xpans unless you have the proper ACL.</p>
<p>Note also when a client request is made to an XPA server, the access control is checked when the initial connection is established. This access in effect at this time remains in effect so long as the client connection is maintained, regardless of whether the access fro that XPA is changed later on.</p>
<p>We recognize that host-based access control is only relatively secure and will consider more stringent security (e.g., private key) in the future if the community requires such support.</p> <h2>SEE ALSO</h2>
<p>See xpa(n) for a list of XPA help pages</p>

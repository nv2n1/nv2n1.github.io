---
title: "xdisableaccesscontrol(3)"
name: "xdisableaccesscontrol"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdisableaccesscontrol/"
description: "XAddHost, XAddHosts, XListHosts, XRemoveHost, XRemoveHosts, XSetAccessControl, XEnableAccessControl, XDisableAccessControl, XHostAddress, XServerInterpretedAddress – control host access and host control structure"
---

<p>XAddHost, XAddHosts, XListHosts, XRemoveHost, XRemoveHosts, XSetAccessControl, XEnableAccessControl, XDisableAccessControl, XHostAddress, XServerInterpretedAddress – control host access and host control structure</p> <h2>SYNTAX</h2>
<p>int XAddHost(Display *<i>display</i>, XHostAddress *<i>host</i>);</p>
<p>int XAddHosts(Display *<i>display</i>, XHostAddress *<i>hosts</i>, int <i>num_hosts</i>);</p>
<p>XHostAddress *XListHosts(Display *<i>display</i>, int *<i>nhosts_return</i>, Bool *<i>state_return</i>);</p>
<p>int XRemoveHost(Display *<i>display</i>, XHostAddress *<i>host</i>);</p>
<p>int XRemoveHosts(Display *<i>display</i>, XHostAddress *<i>hosts</i>, int <i>num_hosts</i>);</p>
<p>int XSetAccessControl(Display *<i>display</i>, int <i>mode</i>);</p>
<p>int XEnableAccessControl(Display *<i>display</i>);</p>
<p>int XDisableAccessControl(Display *<i>display</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>host</i></dt> 
<dd>Specifies the host that is to be added or removed.</dd> 
<dt><i>hosts</i></dt> 
<dd>Specifies each host that is to be added or removed.</dd> 
<dt><i>mode</i></dt> 
<dd>Specifies the mode. You can pass <b>EnableAccess</b> or <b>DisableAccess</b>.</dd> 
<dt><i>nhosts_return</i></dt> 
<dd>Returns the number of hosts currently in the access control list.</dd> 
<dt><i>num_hosts</i></dt> 
<dd>Specifies the number of hosts.</dd> 
<dt><i>state_return</i></dt> 
<dd>Returns the state of the access control.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XAddHost</b> function adds the specified host to the access control list for that display. The server must be on the same host as the client issuing the command, or a <b>BadAccess</b> error results.</p>
<p><b>XAddHost</b> can generate <b>BadAccess</b> and <b>BadValue</b> errors.</p>
<p>The <b>XAddHosts</b> function adds each specified host to the access control list for that display. The server must be on the same host as the client issuing the command, or a <b>BadAccess</b> error results.</p>
<p><b>XAddHosts</b> can generate <b>BadAccess</b> and <b>BadValue</b> errors.</p>
<p>The <b>XListHosts</b> function returns the current access control list as well as whether the use of the list at connection setup was enabled or disabled. <b>XListHosts</b> allows a program to find out what machines can make connections. It also returns a pointer to a list of host structures that were allocated by the function. When no longer needed, this memory should be freed by calling <b>XFree</b>.</p>
<p>The <b>XRemoveHost</b> function removes the specified host from the access control list for that display. The server must be on the same host as the client process, or a <b>BadAccess</b> error results. If you remove your machine from the access list, you can no longer connect to that server, and this operation cannot be reversed unless you reset the server.</p>
<p><b>XRemoveHost</b> can generate <b>BadAccess</b> and <b>BadValue</b> errors.</p>
<p>The <b>XRemoveHosts</b> function removes each specified host from the access control list for that display. The X server must be on the same host as the client process, or a <b>BadAccess</b> error results. If you remove your machine from the access list, you can no longer connect to that server, and this operation cannot be reversed unless you reset the server.</p>
<p><b>XRemoveHosts</b> can generate <b>BadAccess</b> and <b>BadValue</b> errors.</p>
<p>The <b>XSetAccessControl</b> function either enables or disables the use of the access control list at each connection setup.</p>
<p><b>XSetAccessControl</b> can generate <b>BadAccess</b> and <b>BadValue</b> errors.</p>
<p>The <b>XEnableAccessControl</b> function enables the use of the access control list at each connection setup.</p>
<p><b>XEnableAccessControl</b> can generate a <b>BadAccess</b> error.</p>
<p>The <b>XDisableAccessControl</b> function disables the use of the access control list at each connection setup.</p>
<p><b>XDisableAccessControl</b> can generate a <b>BadAccess</b> error.</p> <h2>STRUCTURES</h2>
<p>The <b>XHostAddress</b> structure contains:</p>

<pre>typedef struct {
        int family;     /* for example FamilyInternet */
        int length;     /* length of address, in bytes */
        char *address;  /* pointer to where to find the address */
} XHostAddress;
</pre>
<p>The family member specifies which protocol address family to use (for example, TCP/IP or DECnet) and can be <b>FamilyInternet</b>, <b>FamilyInternet6</b>, <b>FamilyServerInterpreted</b>, <b>FamilyDECnet</b>, or <b>FamilyChaos</b>. The length member specifies the length of the address in bytes. The address member specifies a pointer to the address.</p>
<p>For the ServerInterpreted family, the length is ignored and the address member is a pointer to a <b>XServerInterpretedAddress</b> structure which contains:</p>

<pre>typedef struct {
        int typelength;         /* length of type string, in bytes */
        int valuelength;        /* length of value string, in bytes */
        char *type;             /* pointer to where to find the type string */
        char *value;            /* pointer to where to find the address */
} XServerInterpretedAddress;
</pre>
<p>The type and value members point to strings representing the type and value of the server interpreted entry. These strings may not be NULL-terminated so care should be used when accessing them. The typelength and valuelength members specify the length in byte of the type and value strings.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAccess</b></dt> 
<dd>A client attempted to modify the access control list from other than the local (or otherwise authorized) host.</dd> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xfree/">XFree</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>

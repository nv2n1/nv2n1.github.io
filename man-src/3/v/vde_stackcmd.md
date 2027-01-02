---
title: "vde_stackcmd(3)"
name: "vde_stackcmd"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vde_stackcmd/"
description: "vde_addstack, vde_delstack, vde_stackcmd, vde_msocket – vde network namespace as a user library"
---

<p>vde_addstack, vde_delstack, vde_stackcmd, vde_msocket – vde network namespace as a user library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;vdestack.h&gt;
struct vdestack *vde_addstack(char *vdenet, char *ifname);
void vde_delstack(struct vdestack *stack);
int vde_stackcmd(struct vdestack *stack, char *stackcmd);
int vde_msocket(struct vdestack *stack,int domain, int type, int protocol);
void vde_default_stack(struct vdestack *stack);</code></pre><h2>DESCRIPTION</h2>
<p>Libvdestack implements the idea of Internet of Threads through network namespaces. By libvdestack a program can use one (or even several) private networking protocol stack(s), thus a program can be assigned its own IP address(es), routing etc.</p>
<dl> 
<dt><b>vde_addstack</b></dt> 
<dd>create a private network namespace: <i>vdenet</i> is the URL-like specification of a vde network as described in :<b>vde_plug</b>(1). <i>ifname</i> is the name of the interface in the network namespace. When <i>ifname</i> is NULL, the default interface :name is vde0.</dd> 
<dt><b>vde_delstack</b></dt> 
<dd>destroy a vdestack when it is no longer needed.</dd> 
<dt><b>vde_stackcmd</b></dt> 
<dd>run a command or a comma separated sequence of commands in the private network namespace. The purpose of this function is to configure the networking parameters and options (e.g. IP address, routing). For security reasons, commands must be specified using full pathnames. Do not use this function to start long lasting or non terminating programs, the caller waits for the termination of the command sequence.</dd> 
<dt><b>vde_msocket</b></dt> 
<dd>it has the same semantics of <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2) except that the socket is defined in the scope of the network namespace whose descriptor is the first argument. The remaining arguments are those defined in <a href="/docs/linux/man/2-socket/">socket</a>(2).</dd> 
<dt><b>vde_default_stack</b></dt> 
<dd>define the default stack: any successive <a href="/docs/linux/man/2-socket/">socket</a>(2) call will use the stack passed as parameter to vde_default_stack. Use NULL to undefine the default stack.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>vde_addstack</b> returns a struct vdestack pointer which is used as a descriptor and thus passed as an argument to the other functions of this library. NULL is returned in case of error.</p>
<p><b>vde_stackcmd</b> returns the exit status of the command. If the stackcmd argument is a comma separated sequence of commands, the execution terminates upon the first command whose exit status is not zero, and the exit status of that command is returned. Therefore when vde_stackcmd returns zero the entire sequence was successfully executed.</p>
<p>On success, <b>vde_msocket</b> returns a valid file descriptor. -1 is returned elseways and errno is set appropriately as described in <a href="/docs/linux/man/2-socket/">socket</a>(2).</p> <h2>NOTES</h2>
<p>Libvdestack fails if user namespaces have not been configured in the running kernel and enabled for users. In Debian the sysctl knob <b>kernel.unprivileged_userns_clone</b> must be set to 1.</p> <h2>EXAMPLE</h2>
<p>The following excerpt of C code shows the use of libvdestack:</p>
<dl> 
 
<dd> <pre>...
int fd;
int exit_status;
struct vdestack *stack = vde_addstack(&quot;vde://&quot;, NULL);
if (stack == NULL)
    ... error management
exit_status = vde_stackcmd(stack,
          &quot;/bin/ip link set vde0 up;&quot;
          &quot;/bin/ip addr add 10.0.0.1/24 dev vde0;&quot;
          &quot;/bin/ip route add default via 10.0.0.254&quot;);
if (exit_status != 0)
   ... error management
fd = vde_msocket(stack, AF_INET, SOCK_STREAM, 0);
   ... fd can be used in any context in which a file descriptor returned by socket(2) can.
e.g. bind, accept, connect, read/write, send/recv ...
vde_delstack(stack);
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-socket/">socket</a></b>(2), <b>vde_plug</b>(1)</p> <h2>BUGS</h2>
<p>Bug reports should be addressed to <i>info@virtualsquare.org</i></p> <h2>AUTHOR</h2>
<p>VirtualSquare. Project leader: Renzo Davoli.</p>

---
title: "vsock(7)"
name: "vsock"
section: "7"
letter: "v"
url: "/docs/linux/man/7-vsock/"
description: "vsock – Linux VSOCK address family"
---

<p>vsock – Linux VSOCK address family</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
#include &lt;linux/vm_sockets.h&gt;
stream_socket = socket(AF_VSOCK, SOCK_STREAM, 0);
datagram_socket = socket(AF_VSOCK, SOCK_DGRAM, 0);</code></pre><h2>DESCRIPTION</h2>
<p>The VSOCK address family facilitates communication between virtual machines and the host they are running on. This address family is used by guest agents and hypervisor services that need a communications channel that is independent of virtual machine network configuration.</p>
<p>Valid socket types are <b>SOCK_STREAM</b> and <b>SOCK_DGRAM</b>. <b>SOCK_STREAM</b> provides connection-oriented byte streams with guaranteed, in-order delivery. <b>SOCK_DGRAM</b> provides a connectionless datagram packet service with best-effort delivery and best-effort ordering. Availability of these socket types is dependent on the underlying hypervisor.</p>
<p>A new socket is created with</p>

<pre>socket(AF_VSOCK, socket_type, 0);
</pre><p>When a process wants to establish a connection, it calls <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2) with a given destination socket address. The socket is automatically bound to a free port if unbound.</p>
<p>A process can listen for incoming connections by first binding to a socket address using <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2) and then calling <b><a href="/docs/linux/man/2-listen/">listen</a></b>(2).</p>
<p>Data is transmitted using the <b><a href="/docs/linux/man/2-send/">send</a></b>(2) or <b><a href="/docs/linux/man/2-write/">write</a></b>(2) families of system calls and data is received using the <b><a href="/docs/linux/man/2-recv/">recv</a></b>(2) or <b><a href="/docs/linux/man/2-read/">read</a></b>(2) families of system calls.</p> <h3>Address format</h3>
<p>A socket address is defined as a combination of a 32-bit Context Identifier (CID) and a 32-bit port number. The CID identifies the source or destination, which is either a virtual machine or the host. The port number differentiates between multiple services running on a single machine.</p>

<pre>struct sockaddr_vm {
    sa_family_t    svm_family;    /* Address family: AF_VSOCK */
    unsigned short svm_reserved1;
    unsigned int   svm_port;      /* Port # in host byte order */
    unsigned int   svm_cid;       /* Address in host byte order */
    unsigned char  svm_zero[sizeof(struct sockaddr) -
                            sizeof(sa_family_t) -
                            sizeof(unsigned short) -
                            sizeof(unsigned int) -
                            sizeof(unsigned int)];
};
</pre><p><i>svm_family</i> is always set to <b>AF_VSOCK</b>. <i>svm_reserved1</i> is always set to 0. <i>svm_port</i> contains the port number in host byte order. The port numbers below 1024 are called <i>privileged ports</i>. Only a process with the <b>CAP_NET_BIND_SERVICE</b> capability may <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2) to these port numbers. <i>svm_zero</i> must be zero-filled.</p>
<p>There are several special addresses: <b>VMADDR_CID_ANY</b> (-1U) means any address for binding; <b>VMADDR_CID_HYPERVISOR</b> (0) is reserved for services built into the hypervisor; <b>VMADDR_CID_LOCAL</b> (1) is the well-known address for local communication (loopback); <b>VMADDR_CID_HOST</b> (2) is the well-known address of the host.</p>
<p>The special constant <b>VMADDR_PORT_ANY</b> (-1U) means any port number for binding.</p> <h3>Live migration</h3>
<p>Sockets are affected by live migration of virtual machines. Connected <b>SOCK_STREAM</b> sockets become disconnected when the virtual machine migrates to a new host. Applications must reconnect when this happens.</p>
<p>The local CID may change across live migration if the old CID is not available on the new host. Bound sockets are automatically updated to the new CID.</p> <h3>Ioctls</h3>
<p>The following ioctls are available on the <i>/dev/vsock</i> device.</p>
<dl> 
<dt><b>IOCTL_VM_SOCKETS_GET_LOCAL_CID</b></dt> 
<dd>Get the CID of the local machine. The argument is a pointer to an <i>unsigned int</i>.</dd>
<dd><pre>ioctl(fd, IOCTL_VM_SOCKETS_GET_LOCAL_CID, &amp;cid);
    </pre> </dd> 
 
<dd>Consider using <b>VMADDR_CID_ANY</b> when binding instead of getting the local CID with <b>IOCTL_VM_SOCKETS_GET_LOCAL_CID</b>.</dd></dl> <h3>Local communication</h3>
<p><b>VMADDR_CID_LOCAL</b> (1) directs packets to the same host that generated them. This is useful for testing applications on a single host and for debugging.</p>
<p>The local CID obtained with <b>IOCTL_VM_SOCKETS_GET_LOCAL_CID</b> can be used for the same purpose, but it is preferable to use <b>VMADDR_CID_LOCAL</b>.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Unable to bind to a privileged port without the <b>CAP_NET_BIND_SERVICE</b> capability.</dd> 
<dt><b>EADDRINUSE</b></dt> 
<dd>Unable to bind to a port that is already in use.</dd> 
<dt><b>EADDRNOTAVAIL</b></dt> 
<dd>Unable to find a free port for binding or unable to bind to a nonlocal CID.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid parameters. This includes: attempting to bind a socket that is already bound, providing an invalid struct <i>sockaddr_vm</i>, and other input validation errors.</dd> 
<dt><b>ENOPROTOOPT</b></dt> 
<dd>Invalid socket option in <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2) or <b><a href="/docs/linux/man/2-getsockopt/">getsockopt</a></b>(2).</dd> 
<dt><b>ENOTCONN</b></dt> 
<dd>Unable to perform operation on an unconnected socket.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>Operation not supported. This includes: the <b>MSG_OOB</b> flag that is not implemented for the <b><a href="/docs/linux/man/2-send/">send</a></b>(2) family of syscalls and <b>MSG_PEEK</b> for the <b><a href="/docs/linux/man/2-recv/">recv</a></b>(2) family of syscalls.</dd> 
<dt><b>EPROTONOSUPPORT</b></dt> 
<dd>Invalid socket protocol number. The protocol should always be 0.</dd> 
<dt><b>ESOCKTNOSUPPORT</b></dt> 
<dd>Unsupported socket type in <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2). Only <b>SOCK_STREAM</b> and <b>SOCK_DGRAM</b> are valid.</dd>
</dl> <h2>VERSIONS</h2>
<p>Support for VMware (VMCI) has been available since Linux 3.9. KVM (virtio) is supported since Linux 4.8. Hyper-V is supported since Linux 4.14.</p>
<p><b>VMADDR_CID_LOCAL</b> is supported since Linux 5.6. Local communication in the guest and on the host is available since Linux 5.6. Previous versions supported only local communication within a guest (not on the host), and with only some transports (VMCI and virtio).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-bind/">bind</a></b>(2), <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2), <b><a href="/docs/linux/man/2-listen/">listen</a></b>(2), <b><a href="/docs/linux/man/2-recv/">recv</a></b>(2), <b><a href="/docs/linux/man/2-send/">send</a></b>(2), <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>

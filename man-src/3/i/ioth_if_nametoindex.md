---
title: "ioth_if_nametoindex(3)"
name: "ioth_if_nametoindex"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ioth_if_nametoindex/"
description: "ioth_if_nametoindex – Internet of Threads (IoTh) library"
---

<p>ioth_newstack, ioth_newstackl, ioth_newstackv, ioth_delstack, ioth_msocket, ioth_set_defstack, ioth_get_defstack, ioth_socket, ioth_close, ioth_bind, ioth_connect, ioth_listen, ioth_accept, ioth_getsockname, ioth_getpeername, ioth_setsockopt, ioth_getsockopt, ioth_shutdown, ioth_ioctl, ioth_fcntl, ioth_read, ioth_readv, ioth_recv, ioth_recvfrom, ioth_recvmsg, ioth_write, ioth_writev, ioth_send, ioth_sendto ioth_sendmsg, ioth_if_nametoindex, ioth_linksetupdown, ioth_ipaddr_add, ioth_ipaddr_del, ioth_iproute_add, ioth_iproute_del, ioth_iplink_add, ioth_iplink_del, ioth_linksetaddr, ioth_linkgetaddr - Internet of Threads (IoTh) library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ioth.h&gt;
struct ioth *ioth_newstack(const char *stack, const char *vnl);
struct ioth *ioth_newstackl(const char *stack, const char *vnl, ... );
struct ioth *ioth_newstackv(const char *stack, const char *vnlv[]);
int ioth_delstack(struct ioth *iothstack);
int ioth_msocket(struct ioth *iothstack, int domain, int type, int protocol);
void ioth_set_defstack(struct ioth *iothstack);
struct ioth *ioth_get_defstack(void);
int ioth_socket(int domain, int type, int protocol);</code></pre><dl> 
<dt>•</dt> 
<dd>Berkeley Sockets API</dd>
</dl><pre><code>int ioth_close(int fd);
int ioth_bind(int sockfd, const struct sockaddr *addr, socklen_t addrlen);
int ioth_connect(int sockfd, const struct sockaddr *addr, socklen_t addrlen);
int ioth_listen(int sockfd, int backlog);
int ioth_accept(int sockfd, struct sockaddr *restrict addr, socklen_t *restrict addrlen);
int ioth_getsockname(int sockfd, struct sockaddr *restrict addr, socklen_t *restrict addrlen);
int ioth_getpeername(int sockfd, struct sockaddr *restrict addr, socklen_t *restrict addrlen);
int ioth_getsockopt(int sockfd, int level, int optname, void *restrict optval, socklen_t *restrict optlen);
int ioth_setsockopt(int sockfd, int level, int optname, const void *optval, socklen_t optlen);
int ioth_shutdown(int sockfd, int how);
int ioth_ioctl(int fd, unsigned long request, ...);
int ioth_fcntl(int fd, int cmd, ... /* arg */ );
ssize_t ioth_read(int fd, void *buf, size_t count);
ssize_t ioth_readv(int fd, const struct iovec *iov, int iovcnt);
ssize_t ioth_recv(int sockfd, void *buf, size_t len, int flags);
ssize_t ioth_recvfrom(int sockfd, void *restrict buf, size_t len, int flags, struct sockaddr *restrict src_addr, socklen_t *restrict addrlen);
ssize_t ioth_recvmsg(int sockfd, struct msghdr *msg, int flags);
ssize_t ioth_write(int fd, const void *buf, size_t count);
ssize_t ioth_writev(int fd, const struct iovec *iov, int iovcnt);
ssize_t ioth_send(int sockfd, const void *buf, size_t len, int flags);
ssize_t ioth_sendto(int sockfd, const void *buf, size_t len, int flags, const struct sockaddr *dest_addr, socklen_t addrlen);
ssize_t ioth_sendmsg(int sockfd, const struct msghdr *msg, int flags);</code></pre><dl> 
<dt>•</dt> 
<dd>nlinline+ API</dd>
</dl><pre><code>int ioth_if_nametoindex(const char *ifname);
int ioth_linksetupdown(unsigned int ifindex, int updown);
int ioth_ipaddr_add(int family, void *addr, int prefixlen, unsigned int ifindex);
int ioth_ipaddr_del(int family, void *addr, int prefixlen, unsigned int ifindex);
int ioth_iproute_add(int family, void *dst_addr, int dst_prefixlen, void *gw_addr, unsigned int ifindex);
int ioth_iproute_del(int family, void *dst_addr, int dst_prefixlen, void *gw_addr, unsigned int ifindex);
int ioth_iplink_add(const char *ifname, unsigned int ifindex, const char *type, const char *data);
int ioth_iplink_del(const char *ifname, unsigned int ifindex`);
int ioth_linksetaddr(unsigned int ifindex, void *macaddr`);
int ioth_linkgetaddr(unsigned int ifindex, void *macaddr`);</code></pre><h2>DESCRIPTION</h2>
<p><b>libioth</b> is the API for the Internet of Threads. TCP-IP networking stacks can be loaded as dynamic libraries at run time.</p>
<dl> 
<dt>•</dt> 
<dd>the API is minimal: Berkeley Sockets + msocket + newstack/delstack.</dd> 
<dt>•</dt> 
<dd>the stack implementation can be chosen as a plugin at run time.</dd> 
<dt>•</dt> 
<dd>netlink based stack/interface/ip configuration via nlinline.</dd> 
<dt>•</dt> 
<dd>ioth sockets are real file descriptors, poll/select/ppoll/pselect/epoll friendly</dd> 
<dt>•</dt> 
<dd>plug-ins can be loaded in private address namespaces: libioth supports several stacks of the same type (same plugin) even if the stack implementation library was designed to provide just one stack.</dd>
</dl>
<p><b>libioth</b> provides the following functions:</p>
<dl> 
<dt><b>ioth_newstack</b></dt> 
<dd><b>ioth_newstack</b> creates a new stack without any interface if <b>vnl</b> is NULL, otherwise the new stack has a virtual interface connected to the vde network identified by the VNL (Virtual Network Locator, see vde_open(3) ).</dd> 
<dt><b>ioth_newstackl</b>, <b>ioth_newstackv</b></dt> 
<dd>ioth_newstackl<b>and</b>ioth_newstackv` (l = list, v = vector) support the creation of a new stack with several interfaces. It is possible to provide the VNLs as a sequence of arguments (as in <a href="/docs/linux/man/3-execl/">execl</a>(3)) or as a NULL terminated array of VNLs (as the arguments in <a href="/docs/linux/man/3-execv/">execv</a>(3)).</dd> 
<dt><b>ioth_delstack</b></dt> 
<dd>This function terminates/deletes a stack.</dd> 
<dt><b>ioth_msocket</b></dt> 
<dd>This is the multi-stack supporting extension of <a href="/docs/linux/man/2-socket/">socket</a>(2). It behaves exactly as socket except for the added heading argument that allows the choice of the stack among those currently available (previously created by a <b>ioth_newstack*</b>).</dd> 
<dt><b>ioth_set_defstack</b>, <b>ioth_get_defstack</b></dt> 
<dd>These functions define and retrieve the default stack, respectively. The default stack is implicitly used by ioth_msocket when its first argument iothstack is NULL. The default stack is initially defined as the native stack provided by the kernel. Use ioth_set_defstack(mystack) to define mystack as the current default stack. ioth_set_defstack(NULL) to revert the default stack to the native stack.</dd> 
<dt><b>ioth_socket</b></dt> 
<dd><b>ioth_socket</b> opens a socket using the default stack: <b>ioth_socket(d, t, p)</b> is an alias for <b>ioth_msocket(NULL, d, t, p)</b></dd> 
<dt><b>ioth_close</b>, <b>ioth_bind</b>, <b>ioth_connect</b>, <b>ioth_listen</b>, <b>ioth_accept</b>, <b>ioth_getsockname</b>, <b>ioth_getpeername</b>, <b>ioth_setsockopt</b>, <b>ioth_getsockopt</b>, <b>ioth_shutdown</b>, <b>ioth_ioctl</b>, <b>ioth_fcntl</b>, <b>ioth_read</b>, <b>ioth_readv</b>, <b>ioth_recv</b>, <b>ioth_recvfrom</b>, <b>ioth_recvmsg</b>, <b>ioth_write</b>, <b>ioth_writev</b>, <b>ioth_send</b>, <b>ioth_sendto</b>, <b>ioth_sendmsg</b></dt> 
<dd>these functions have the same signature and functionalities of their counterpart in (2) and (3) without the <b>ioth_</b> prefix.</dd> 
<dt><b>ioth_if_nametoindex</b>, <b>ioth_linksetupdown</b>, <b>ioth_ipaddr_add</b>, <b>ioth_ipaddr_del</b>, <b>ioth_iproute_add</b>, <b>ioth_iproute_del</b>, <b>ioth_iplink_add</b>, <b>ioth_iplink_del</b>, <b>ioth_linksetaddr</b>, <b>ioth_linkgetaddr</b></dt> 
<dd>these functions have the same signature and functionnalities described in <b>nlinline</b>(3).</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>ioth_newstack</b>, <b>ioth_newstackl</b>, <b>ioth_newstackv</b> return a <b>struct stack</b> pointer, NULL in case of error. This address is used as a descriptor of the newly created stack and is later passed as parameter to <b>ioth_msocket</b>, <b>ioth_set_defstack</b> or <b>ioth_delstack</b>.</p>
<p><b>ioth_msocket</b> and <b>ioth_socket</b> return the file descriptor of the new socket, -1 in case of errore.</p>
<p><b>ioth_delstack</b> returns -1 in case of error, 0 otherwise. If there are file descriptors already in use, this function fails and errno is EBUSY.</p>
<p><b>ioth_get_defstack</b> returns the stack descriptor of the default stack.</p>
<p>The return values of all the other functions are defined in the man pages of the corresponding functions provided by the GNU C library or nlinline(3)</p> <h2>SEE ALSO</h2>
<p>vde_plug(1), vdeplug_open(3), nlinline(3)</p> <h2>AUTHOR</h2>
<p>VirtualSquare. Project leader: Renzo Davoli</p>

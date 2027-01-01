---
title: "jail_attach(2)"
name: "jail_attach"
section: "2"
letter: "j"
url: "/docs/linux/man/2-jail_attach/"
description: "jail, jail_get, jail_set, jail_remove, jail_attach – create and manage system jails"
---

<p><code>jail</code>, <code>jail_get</code>, <code>jail_set</code>, <code>jail_remove</code>, <code>jail_attach</code> – create and manage system jails</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/param.h&gt;
#include &lt;sys/jail.h&gt;
int
jail(struct jail *jail);
int
jail_attach(int jid);
int
jail_remove(int jid);
#include &lt;sys/uio.h&gt;
int
jail_get(struct iovec *iov, u_int niov, int flags);
int
jail_set(struct iovec *iov, u_int niov, int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>jail</code>() system call sets up a jail and locks the current process in it.</p>
<p>The argument is a pointer to a structure describing the prison:</p> <pre>struct jail {
	uint32_t	version;
	char		*path;
	char		*hostname;
	char		*jailname;
	unsigned int	ip4s;
	unsigned int	ip6s;
	struct in_addr	*ip4;
	struct in6_addr	*ip6;
};</pre> <p>“<code>version</code>” defines the version of the API in use. <code>JAIL_API_VERSION</code> is defined for the current version.</p>
<p>The “<code>path</code>” pointer should be set to the directory which is to be the root of the prison.</p>
<p>The “<code>hostname</code>” pointer can be set to the hostname of the prison. This can be changed from the inside of the prison.</p>
<p>The “<code>jailname</code>” pointer is an optional name that can be assigned to the jail for example for management purposes.</p>
<p>The “<code>ip4s</code>” and “<code>ip6s</code>” give the numbers of IPv4 and IPv6 addresses that will be passed via their respective pointers.</p>
<p>The “<code>ip4</code>” and “<code>ip6</code>” pointers can be set to an arrays of IPv4 and IPv6 addresses to be assigned to the prison, or NULL if none. IPv4 addresses must be in network byte order.</p>
<p>This is equivalent to, and deprecated in favor of, the <code>jail_set</code>() system call (see below), with the parameters <var>path</var>, <var>host.hostname</var>, <var>name</var>, <var>ip4.addr</var>, and <var>ip6.addr</var>, and with the <code>JAIL_ATTACH</code> flag.</p>
<p>The <code>jail_set</code>() system call creates a new jail, or modifies an existing one, and optionally locks the current process in it. Jail parameters are passed as an array of name-value pairs in the array <var>iov</var>, containing <var>niov</var> elements. Parameter names are a null-terminated string, and values may be strings, integers, or other arbitrary data. Some parameters are boolean, and do not have a value (their length is zero) but are set by the name alone with or without a “no” prefix, e.g. <var>persist</var> or <var>nopersist</var>. Any parameters not set will be given default values, generally based on the current environment.</p>
<p>Jails have a set of core parameters, and modules can add their own jail parameters. The current set of available parameters, and their formats, can be retrieved via the <var>security.jail.param</var> sysctl MIB entry. Notable parameters include those mentioned in the <code>jail</code>() description above, as well as <var>jid</var> and <var>name</var>, which identify the jail being created or modified. See jail(8) for more information on the core jail parameters.</p>
<p>The <var>flags</var> arguments consists of one or more of the following flags:</p>
<dl> 
<dt><code>JAIL_CREATE</code></dt> 
<dd>Create a new jail. If a <var>jid</var> or <var>name</var> parameters exists, they must not refer to an existing jail.</dd> 
<dt><code>JAIL_UPDATE</code></dt> 
<dd>Modify an existing jail. One of the <var>jid</var> or <var>name</var> parameters must exist, and must refer to an existing jail. If both <code>JAIL_CREATE</code> and <code>JAIL_UPDATE</code> are set, a jail will be created if it does not yet exist, and modified if it does exist.</dd> 
<dt><code>JAIL_ATTACH</code></dt> 
<dd>In addition to creating or modifying the jail, attach the current process to it, as with the <code>jail_attach</code>() system call.</dd> 
<dt><code>JAIL_DYING</code></dt> 
<dd>Allow setting a jail that is in the process of being removed.</dd>
</dl>
<p>The <code>jail_get</code>() system call retrieves jail parameters, using the same name-value list as <code>jail_set</code>() in the <var>iov</var> and <var>niov</var> arguments. The jail to read can be specified by either <var>jid</var> or <var>name</var> by including those parameters in the list. If they are included but are not intended to be the search key, they should be cleared (zero and the empty string respectively).</p>
<p>The special parameter <var>lastjid</var> can be used to retrieve a list of all jails. It will fetch the jail with the jid above and closest to the passed value. The first jail (usually but not always jid 1) can be found by passing a <var>lastjid</var> of zero.</p>
<p>The <var>flags</var> arguments consists of one or more following flags:</p>
<dl> 
<dt><code>JAIL_DYING</code></dt> 
<dd>Allow getting a jail that is in the process of being removed.</dd>
</dl>
<p>The <code>jail_attach</code>() system call attaches the current process to an existing jail, identified by <var>jid</var>.</p>
<p>The <code>jail_remove</code>() system call removes the jail identified by <var>jid</var>. It will kill all processes belonging to the jail, and remove any children of that jail.</p> <h2>RETURN VALUES</h2>
<p>If successful, <code>jail</code>(), <code>jail_set</code>(), and <code>jail_get</code>() return a non-negative integer, termed the jail identifier (JID). They return -1 on failure, and set <var>errno</var> to indicate the error.</p>
<p> <br/> The <code>jail_attach</code>() and <code>jail_remove</code>() functions return the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>jail</code>() system call will fail if:</p>
<dl> 
<dt>[<code>EPERM</code>]</dt> 
<dd>This process is not allowed to create a jail, either because it is not the super-user, or because it would exceed the jail's <var>children.max</var> limit.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd><var>jail</var> points to an address outside the allocated address space of the process.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The version number of the argument is not correct.</dd> 
<dt>[<code>EAGAIN</code>]</dt> 
<dd>No free JID could be found.</dd>
</dl>
<p>The <code>jail_set</code>() system call will fail if:</p>
<dl> 
<dt>[<code>EPERM</code>]</dt> 
<dd>This process is not allowed to create a jail, either because it is not the super-user, or because it would exceed the jail's <var>children.max</var> limit.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>A jail parameter was set to a less restrictive value then the current environment.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd><var>Iov</var>, or one of the addresses contained within it, points to an address outside the allocated address space of the process.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>The jail referred to by a <var>jid</var> or <var>name</var> parameter does not exist, and the <code>JAIL_CREATE</code> flag is not set.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>The jail referred to by a <var>jid</var> is not accessible by the process, because the process is in a different jail.</dd> 
<dt>[<code>EEXIST</code>]</dt> 
<dd>The jail referred to by a <var>jid</var> or <var>name</var> parameter exists, and the <code>JAIL_UPDATE</code> flag is not set.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>A supplied parameter is the wrong size.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>A supplied parameter is out of range.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>A supplied string parameter is not null-terminated.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>A supplied parameter name does not match any known parameters.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>One of the <code>JAIL_CREATE</code> or <code>JAIL_UPDATE</code> flags is not set.</dd> 
<dt>[<code>ENAMETOOLONG</code>]</dt> 
<dd>A supplied string parameter is longer than allowed.</dd> 
<dt>[<code>EAGAIN</code>]</dt> 
<dd>There are no jail IDs left.</dd>
</dl>
<p>The <code>jail_get</code>() system call will fail if:</p>
<dl> 
<dt>[<code>EFAULT</code>]</dt> 
<dd><var>Iov</var>, or one of the addresses contained within it, points to an address outside the allocated address space of the process.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>The jail referred to by a <var>jid</var> or <var>name</var> parameter does not exist.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>The jail referred to by a <var>jid</var> is not accessible by the process, because the process is in a different jail.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>The <var>lastjid</var> parameter is greater than the highest current jail ID.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>A supplied parameter is the wrong size.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>A supplied parameter name does not match any known parameters.</dd>
</dl>
<p>The <code>jail_attach</code>() and <code>jail_remove</code>() system calls will fail if:</p>
<dl> 
<dt>[<code>EPERM</code>]</dt> 
<dd>A user other than the super-user attempted to attach to or remove a jail.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The jail specified by <var>jid</var> does not exist.</dd>
</dl>
<p>Further <code>jail</code>(), <code>jail_set</code>(), and <code>jail_attach</code>() call <a href="/docs/linux/man/2-chroot/">chroot</a>(2) internally, so they can fail for all the same reasons. Please consult the <a href="/docs/linux/man/2-chroot/">chroot</a>(2) manual page for details.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-chdir/">chdir</a>(2), <a href="/docs/linux/man/2-chroot/">chroot</a>(2), jail(8)</p> <h2>HISTORY</h2>
<p>The <code>jail</code>() system call appeared in FreeBSD 4.0. The <code>jail_attach</code>() system call appeared in FreeBSD 5.1. The <code>jail_set</code>(), <code>jail_get</code>(), and <code>jail_remove</code>() system calls appeared in FreeBSD 8.0.</p> <h2>AUTHORS</h2>
<p>The jail feature was written by Poul-Henning Kamp for R&amp;D Associates who contributed it to FreeBSD. <br/> James Gritton added the extensible jail parameters and hierarchical jails.</p>

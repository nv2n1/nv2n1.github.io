---
title: "nng_sockaddr_abstract(5)"
name: "nng_sockaddr_abstract"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nng_sockaddr_abstract/"
description: "nng_sockaddr_abstract – abstract IPC socket address"
---

<p>nng_sockaddr_abstract – abstract IPC socket address</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
enum sockaddr_family {
    NNG_AF_ABSTRACT = 6,
};
typedef struct {
    uint16_t sa_family;
    uint16_t sa_len;
    char     sa_name[107];
} nng_sockaddr_abstract;</code></pre><h2>DESCRIPTION</h2><p> An nng_sockaddr_abstract is the flavor of nng_sockaddr used to represent addresses associated with IPC communication using “abstract” sockets.</p>
<p>Abstract sockets are only supported on Linux at present. These sockets have a name that is simply an array of bytes, with no special meaning. Abstract sockets also have no presence in the file system, do not honor any permissions, and are automatically cleaned up by the operating system when no longer in use.</p>

<p><br/>
<b>Note</b></p><p>Support for abstract sockets is a new feature in <i>NNG</i>, and it is only available on Linux. <br/> As such their use is not recommended for portable applications.</p>
 <p>The following structure members are present:</p>
<p>sa_family</p>
<p>This field will always have the value NNG_AF_ABSTRACT.</p>
<p>sa_len</p>
<p>This field provides the name of the length stored in sa_name.</p>
<p>sa_name</p>
<p>This field holds the name of the abstract socket. The bytes of name can have any value, including zero.</p>

<p><br/>
<b>Note</b></p><p>The name does <i>not</i> include the leading NUL byte used on Linux to discriminate between <br/> abstract and path name sockets.</p>
 <h3>Auto Bind</h3>
<p>An empty value (sa_len equal to zero) can be used on listening sockets to request the system allocate a name. On Linux systems, this will result in a name with either 5 or 8 hexadecimal ASCII characters. The name chosen can be obtained by retrieving the NNG_OPT_LOCADDR option on the listening entity.</p>

<p><br/>
<b>Note</b></p><p>Because a zero length name is used to indicate auto bind be used, it is impossible to specify <br/> an actual empty name. This name are not supported by <i>NNG</i>, although the underlying system can support it. The use of that name is inadvisable anyway.</p>
 <h2>SEE ALSO</h2>
<p>nng_sockaddr(5), nng_ipc(7) nng(7)</p>

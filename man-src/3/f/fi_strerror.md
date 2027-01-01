---
title: "fi_strerror(3)"
name: "fi_strerror"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fi_strerror/"
description: "fi_errno – fabric errors"
---

<p>fi_errno – fabric errors</p>
<p>fi_strerror - Convert fabric error into a printable string</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;rdma/fi_errno.h&gt;
const char *fi_strerror(int errno);
    </pre> </dd>
</dl><h2>ERRORS</h2>
<dl> 
<dt><i>FI_ENOENT</i></dt> 
<dd>No such file or directory.</dd> 
<dt><i>FI_EIO</i></dt> 
<dd>I/O error</dd> 
<dt><i>FI_E2BIG</i></dt> 
<dd>Argument list too long.</dd> 
<dt><i>FI_EBADF</i></dt> 
<dd>Bad file number.</dd> 
<dt><i>FI_EAGAIN</i></dt> 
<dd>Try again.</dd> 
<dt><i>FI_ENOMEM</i></dt> 
<dd>Out of memory.</dd> 
<dt><i>FI_EACCES</i></dt> 
<dd>Permission denied.</dd> 
<dt><i>FI_EBUSY</i></dt> 
<dd>Device or resource busy</dd> 
<dt><i>FI_ENODEV</i></dt> 
<dd>No such device</dd> 
<dt><i>FI_EINVAL</i></dt> 
<dd>Invalid argument</dd> 
<dt><i>FI_EMFILE</i></dt> 
<dd>Too many open files</dd> 
<dt><i>FI_ENOSPC</i></dt> 
<dd>No space left on device</dd> 
<dt><i>FI_ENOSYS</i></dt> 
<dd>Function not implemented</dd> 
<dt><i>FI_EWOULDBLOCK</i></dt> 
<dd>Operation would block</dd> 
<dt><i>FI_ENOMSG</i></dt> 
<dd>No message of desired type</dd> 
<dt><i>FI_ENODATA</i></dt> 
<dd>No data available</dd> 
<dt><i>FI_EOVERFLOW</i></dt> 
<dd>Value too large for defined data type</dd> 
<dt><i>FI_EMSGSIZE</i></dt> 
<dd>Message too long</dd> 
<dt><i>FI_ENOPROTOOPT</i></dt> 
<dd>Protocol not available</dd> 
<dt><i>FI_EOPNOTSUPP</i></dt> 
<dd>Operation not supported on transport endpoint</dd> 
<dt><i>FI_EADDRINUSE</i></dt> 
<dd>Address already in use</dd> 
<dt><i>FI_EADDRNOTAVAIL</i></dt> 
<dd>Cannot assign requested address</dd> 
<dt><i>FI_ENETDOWN</i></dt> 
<dd>Network is down</dd> 
<dt><i>FI_ENETUNREACH</i></dt> 
<dd>Network is unreachable</dd> 
<dt><i>FI_ECONNABORTED</i></dt> 
<dd>Software caused connection abort</dd> 
<dt><i>FI_ECONNRESET</i></dt> 
<dd>Connection reset by peer</dd> 
<dt><i>FI_ENOBUFS</i></dt> 
<dd>No buffer space available</dd> 
<dt><i>FI_EISCONN</i></dt> 
<dd>Transport endpoint is already connected</dd> 
<dt><i>FI_ENOTCONN</i></dt> 
<dd>Transport endpoint is not connected</dd> 
<dt><i>FI_ESHUTDOWN</i></dt> 
<dd>Cannot send after transport endpoint shutdown</dd> 
<dt><i>FI_ETIMEDOUT</i></dt> 
<dd>Operation timed out</dd> 
<dt><i>FI_ECONNREFUSED</i></dt> 
<dd>Connection refused</dd> 
<dt><i>FI_EHOSTDOWN</i></dt> 
<dd>Host is down</dd> 
<dt><i>FI_EHOSTUNREACH</i></dt> 
<dd>No route to host</dd> 
<dt><i>FI_EALREADY</i></dt> 
<dd>Operation already in progress</dd> 
<dt><i>FI_EINPROGRESS</i></dt> 
<dd>Operation now in progress</dd> 
<dt><i>FI_EREMOTEIO</i></dt> 
<dd>Remote I/O error</dd> 
<dt><i>FI_ECANCELED</i></dt> 
<dd>Operation Canceled</dd> 
<dt><i>FI_ENOKEY</i></dt> 
<dd>Required key not available</dd> 
<dt><i>FI_EKEYREJECTED</i></dt> 
<dd>Key was rejected by service</dd> 
<dt><i>FI_EOTHER</i></dt> 
<dd>Unspecified error</dd> 
<dt><i>FI_ETOOSMALL</i></dt> 
<dd>Provided buffer is too small</dd> 
<dt><i>FI_EOPBADSTATE</i></dt> 
<dd>Operation not permitted in current state</dd> 
<dt><i>FI_EAVAIL</i></dt> 
<dd>Error available</dd> 
<dt><i>FI_EBADFLAGS</i></dt> 
<dd>Flags not supported</dd> 
<dt><i>FI_ENOEQ</i></dt> 
<dd>Missing or unavailable event queue</dd> 
<dt><i>FI_EDOMAIN</i></dt> 
<dd>Invalid resource domain</dd> 
<dt><i>FI_ENOCQ</i></dt> 
<dd>Missing or unavailable completion queue</dd> 
<dt><i>FI_ECRC</i></dt> 
<dd>CRC error</dd> 
<dt><i>FI_ETRUNC</i></dt> 
<dd>Truncation error</dd> 
<dt><i>FI_ENOKEY</i></dt> 
<dd>Required key not available</dd> 
<dt><i>FI_ENOAV</i></dt> 
<dd>Missing or unavailable address vector</dd> 
<dt><i>FI_EOVERRUN</i></dt> 
<dd>Queue has been overrun</dd> 
<dt><i>FI_ENORX</i></dt> 
<dd>Receiver not ready, no receive buffers available</dd> 
<dt><i>FI_ENOMR</i></dt> 
<dd>Memory registration limit exceeded</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-fabric/">fabric</a>(7)</p> <h2>AUTHORS</h2>
<p>OpenFabrics.</p>

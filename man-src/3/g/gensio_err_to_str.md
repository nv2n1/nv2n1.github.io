---
title: "gensio_err_to_str(3)"
name: "gensio_err_to_str"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gensio_err_to_str/"
description: "gensio_err – Error reporting values for gensio functions"
---

<p>gensio_err – Error reporting values for gensio functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gensio/gensio_err.h&gt;
const char *gensio_err_to_str(int err)</code></pre><h2>DESCRIPTION</h2>
<p>The return values for gensio functions that return errors and the reported values in callbacks from the gensio library are all gensio errors. Possible values are:</p>
<dl> 
 
<dd>GE_NOERR No error <br/> GE_NOMEM Out of memory <br/> GE_NOTSUP Operation not supported <br/> GE_INVAL Invalid data to parameter <br/> GE_NOTFOUND Value or file not found <br/> GE_EXISTS Value already exists <br/> GE_OUTOFRANGE Value out of range <br/> GE_INCONSISTENT Parameters inconsistent in call <br/> GE_NODATA No data was available for the function <br/> GE_OSERR OS error, see logs <br/> GE_INUSE Object was already in use <br/> GE_INPROGRESS Operation is in progress <br/> GE_NOTREADY Object was not ready for operation <br/> GE_TOOBIG Value was too large for data <br/> GE_TIMEDOUT Operation timed out <br/> GE_RETRY Retry operation later <br/> GE_KEYNOTFOUND Unable to find the given key <br/> GE_CERTREVOKED Key was revoked <br/> GE_CERTEXPIRED Key was expired <br/> GE_KEYINVALID Key is not valid <br/> GE_NOCERT Certificate not provided <br/> GE_CERTINVALID Certificate is not valid <br/> GE_PROTOERR Protocol error <br/> GE_COMMERR Communication error <br/> GE_IOERR Internal I/O error <br/> GE_REMCLOSE Remote end closed connection <br/> GE_HOSTDOWN Host could not be reached <br/> GE_CONNREFUSE Connection refused <br/> GE_DATAMISSING Data was missing <br/> GE_CERTNOTFOUND Unable to find given certificate <br/> GE_AUTHREJECT Authentication tokens rejected <br/> GE_ADDRINUSE Address already in use <br/> GE_INTERRUPTED Operation was interrupted by a signal <br/> GE_SHUTDOWN Operation on shutdown file descriptor <br/> GE_LOCALCLOSED Local side closed connection <br/> GE_PERM Permission denied <br/> GE_APPERR Application error <br/> GE_UNKNOWN_NAME_ERROR Unknown name server lookup failure <br/> GE_NAME_ERROR Unable to find a valid name on the name server <br/> GE_NAME_SERVER_FAILURE Serious name server failure <br/> GE_NAME_INVALID Invalid name server information <br/> GE_NAME_NET_NOT_UP Network address for the given name is not available</dd>
</dl>
<p><b>gensio_err_to_str</b> converts an integer error value to the given string.</p> <h2>SEE ALSO</h2>
<p>gensio(5), gensio_err(3), gensio_log(3)</p>

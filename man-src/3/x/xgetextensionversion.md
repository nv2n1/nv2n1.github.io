---
title: "xgetextensionversion(3)"
name: "xgetextensionversion"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xgetextensionversion/"
description: "XGetExtensionVersion – query the version of the input extension."
---

<p>XGetExtensionVersion – query the version of the input extension.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;X11/extensions/XInput.h&gt;
XExtensionVersion *XGetExtensionVersion( Display *display,
                                         char *name);
display
       Specifies the connection to the X server.
name
       Specifies the extension to be queried. The input
       extension name is defined in the header file XI.h.</code></pre><h2>DESCRIPTION</h2> <pre>The XGetExtensionVersion request is deprecated and should not
be used in XI2 applications. Clients issuing a XGetExtensionVersion
request will not be able to use XI2 features.</pre>  <pre>The XGetExtensionVersion request queries the version of the input
extension, and returns an XExtensionVersion structure. This structure
contains a major_version and minor_version number which can be compared
with constants defined in XI.h. Support for additional protocol
requests added to the input extension after its initial release
is indicated by a version number corresponding to the added
requests. Each version contains all the protocol requests
contained by previous versions.</pre>  <pre>You should use XFree to free the XExtensionVersion structure.</pre> <h2>STRUCTURES</h2> <pre>This request returns an XExtensionVersion structure.</pre>  <pre>typedef struct {
    int present;
    short major_version;
    short minor_version;
} XExtensionVersion;</pre>

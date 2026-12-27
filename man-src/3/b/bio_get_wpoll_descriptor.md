---
title: "BIO_get_wpoll_descriptor(3)"
name: "bio_get_wpoll_descriptor"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio_get_wpoll_descriptor/"
description: "BIO_get_rpoll_descriptor, BIO_get_wpoll_descriptor – obtain a structure which can be used to determine when a BIO object can next be read or written"
---

<p>BIO_get_rpoll_descriptor, BIO_get_wpoll_descriptor – obtain a structure which can be used to determine when a BIO object can next be read or written</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bio.h&gt;
 typedef struct bio_poll_descriptor_st {
     uint32_t type;
     union {
         int        fd;
         void       *custom;
         uintptr_t  custom_ui;
     } value;
 } BIO_POLL_DESCRIPTOR;
 int BIO_get_rpoll_descriptor(BIO *b, BIO_POLL_DESCRIPTOR *desc);
 int BIO_get_wpoll_descriptor(BIO *b, BIO_POLL_DESCRIPTOR *desc);</code></pre><h2>DESCRIPTION</h2>
<p><b>BIO_get_rpoll_descriptor()</b> and <b>BIO_get_wpoll_descriptor()</b>, on success, fill <i>*desc</i> with a poll descriptor. A poll descriptor is a tagged union structure which represents some kind of OS or non-OS resource which can be used to synchronise on I/O availability events.</p>
<p><b>BIO_get_rpoll_descriptor()</b> outputs a descriptor which can be used to determine when the BIO can (potentially) next be read, and <b>BIO_get_wpoll_descriptor()</b> outputs a descriptor which can be used to determine when the BIO can (potentially) next be written.</p>
<p>It is permissible for <b>BIO_get_rpoll_descriptor()</b> and <b>BIO_get_wpoll_descriptor()</b> to output the same descriptor.</p>
<p>Poll descriptors can represent different kinds of information. A typical kind of resource which might be represented by a poll descriptor is an OS file descriptor which can be used with APIs such as <b>select()</b>.</p>
<p>The kinds of poll descriptor defined by OpenSSL are:</p>
<dl> 
<dt>BIO_POLL_DESCRIPTOR_TYPE_NONE</dt> 
<dd>Represents the absence of a valid poll descriptor. It may be used by <b>BIO_get_rpoll_descriptor()</b> or <b>BIO_get_wpoll_descriptor()</b> to indicate that the BIO is not pollable for readability or writeability respectively. <p>For this type, no field within the <i>value</i> field of the <b>BIO_POLL_DESCRIPTOR</b> is valid.</p> </dd> 
<dt>BIO_POLL_DESCRIPTOR_TYPE_SOCK_FD</dt> 
<dd>The poll descriptor represents an OS socket resource. The field <i>value.fd</i> in the <b>BIO_POLL_DESCRIPTOR</b> is valid if it is not set to -1. <p>The resource is whatever kind of handle is used by a given OS to represent sockets, which may vary by OS. For example, on Windows, the value is a <b>SOCKET</b> for use with the Winsock API. On POSIX-like platforms, it is a file descriptor.</p> <p>Where a poll descriptor of this type is output by <b>BIO_get_rpoll_descriptor()</b>, it should be polled for readability to determine when the BIO might next be able to successfully complete a <b>BIO_read()</b> operation; likewise, where a poll descriptor of this type is output by <b>BIO_get_wpoll_descriptor()</b>, it should be polled for writeability to determine when the BIO might next be able to successfully complete a <b>BIO_write()</b> operation.</p> </dd> 
<dt>BIO_POLL_DESCRIPTOR_CUSTOM_START</dt> 
<dd>Type values beginning with this value (inclusive) are reserved for application allocation for custom poll descriptor types. Any of the definitions in the union field <i>value</i> can be used by the application arbitrarily as opaque values.</dd>
</dl>
<p>Because poll descriptors are a tagged union structure, they can represent different kinds of information. New types of poll descriptor may be defined, including by applications, according to their needs.</p> <h2>RETURN VALUES</h2>
<p>The functions <b>BIO_get_rpoll_descriptor()</b> and <b>BIO_get_wpoll_descriptor()</b> return 1 on success and 0 on failure.</p>
<p>These functions are permitted to succeed and initialise <i>*desc</i> with a poll descriptor of type <b>BIO_POLL_DESCRIPTOR_TYPE_NONE</b> to indicate that the BIO is not pollable for readability or writeability respectively.</p> <h2>SEE ALSO</h2>
<p><b>SSL_handle_events</b>(3), <b>SSL_get_event_timeout</b>(3), <b>SSL_get_rpoll_descriptor</b>(3), <b>SSL_get_wpoll_descriptor</b>(3), <b>bio</b>(7)</p> <h2>HISTORY</h2>
<p>The <b>BIO_get_rpoll_descriptor()</b> and <b>BIO_get_wpoll_descriptor()</b> functions were added in OpenSSL 3.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2022-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

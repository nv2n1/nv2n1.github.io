---
title: "zhttp_client(3)"
name: "zhttp_client"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zhttp_client/"
description: "zhttp_client – Class for provides a simple http client"
---

<p>zhttp_client – Class for provides a simple http client</p> <h2>SYNOPSIS</h2>
<pre><code>//  This is a draft class, and may change without notice. It is disabled in
//  stable builds by default. If you use this in applications, please ask
//  for it to be pushed to stable state. Use --enable-drafts to enable.
#ifdef CZMQ_BUILD_DRAFT_API
//  *** Draft method, for development use, may change without warning ***
//  Create a new http client
CZMQ_EXPORT zhttp_client_t *
    zhttp_client_new (bool verbose);
//  *** Draft method, for development use, may change without warning ***
//  Destroy an http client
CZMQ_EXPORT void
    zhttp_client_destroy (zhttp_client_t **self_p);
//  *** Draft method, for development use, may change without warning ***
//  Self test of this class.
CZMQ_EXPORT void
    zhttp_client_test (bool verbose);
#endif // CZMQ_BUILD_DRAFT_API
Please add '@interface' section in './../src/zhttp_client.c'.</code></pre><h2>DESCRIPTION</h2>
<p>zhttp_client - provides a simple http client</p>
<p>Please add <i>@discuss</i> section in <i>./../src/zhttp_client.c</i>.</p> <h2>EXAMPLE</h2>
<p><b>From zhttp_client_test method</b>.</p>
 <pre>zhttp_client_t *self = zhttp_client_new (verbose);
assert (self);
zhttp_request_t* request = zhttp_request_new ();
zhttp_request_set_url (request, url);
zhttp_request_set_method (request, &quot;GET&quot;);
int rc = zhttp_request_send (request, self, /*timeout*/ 10000, /* user args*/ NULL, NULL);
assert (rc == 0);
void *user_arg;
void *user_arg2;
zhttp_response_t* response = zhttp_response_new ();
rc = zhttp_response_recv (response, self, &amp;user_arg, &amp;user_arg2);
assert (rc == 0);
assert (streq (zhttp_response_content (response), &quot;Hello World!&quot;));
zhttp_client_destroy (&amp;self);
zhttp_request_destroy (&amp;request);
zhttp_response_destroy (&amp;response);</pre>  <h2>AUTHORS</h2>
<p>The czmq manual was written by the authors in the AUTHORS file.</p> <h2>RESOURCES</h2>
<p>Main web site: <b></b></p>
<p>Report bugs to the email &lt;<b>zeromq-dev@lists.zeromq.org</b>[1]&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) the Contributors as noted in the AUTHORS file. This file is part of CZMQ, the high-level C binding for 0MQ: http://czmq.zeromq.org. This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0. If a copy of the MPL was not distributed with this file, You can obtain one at http://mozilla.org/MPL/2.0/. LICENSE included with the czmq distribution.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>zeromq-dev@lists.zeromq.org</dd>
</dl>
<p>mailto:zeromq-dev@lists.zeromq.org</p>

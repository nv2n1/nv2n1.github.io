---
title: "zhttp_server(3)"
name: "zhttp_server"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zhttp_server/"
description: "zhttp_server – Class for no title found"
---

<p>zhttp_server – Class for no title found</p> <h2>SYNOPSIS</h2>
<pre><code>//  This is a draft class, and may change without notice. It is disabled in
//  stable builds by default. If you use this in applications, please ask
//  for it to be pushed to stable state. Use --enable-drafts to enable.
#ifdef CZMQ_BUILD_DRAFT_API
//  *** Draft method, for development use, may change without warning ***
//  Create a new http server
CZMQ_EXPORT zhttp_server_t *
    zhttp_server_new (zhttp_server_options_t *options);
//  *** Draft method, for development use, may change without warning ***
//  Destroy an http server
CZMQ_EXPORT void
    zhttp_server_destroy (zhttp_server_t **self_p);
//  *** Draft method, for development use, may change without warning ***
//  Return the port the server is listening on.
CZMQ_EXPORT int
    zhttp_server_port (zhttp_server_t *self);
//  *** Draft method, for development use, may change without warning ***
//  Self test of this class.
CZMQ_EXPORT void
    zhttp_server_test (bool verbose);
#endif // CZMQ_BUILD_DRAFT_API
Please add '@interface' section in './../src/zhttp_server.c'.</code></pre><h2>DESCRIPTION</h2>
<p>zhttp_server -</p>
<p>Please add <i>@discuss</i> section in <i>./../src/zhttp_server.c</i>.</p> <h2>EXAMPLE</h2>
<p><b>From zhttp_server_test method</b>.</p>
 <pre>int port = 40000 + (randof (10000));
zhttp_server_options_t *options = zhttp_server_options_new ();
zhttp_server_options_set_port (options, port);
zhttp_server_t *server = zhttp_server_new (options);
assert (server);
zsock_t *worker = zsock_new_dealer (zhttp_server_options_backend_address (options));
zhttp_request_t *request = zhttp_request_new ();
void *connection = zhttp_request_recv (request, worker);
assert (connection);
assert (streq (zhttp_request_method (request), &quot;POST&quot;));
assert (streq (zhttp_request_url (request), &quot;/&quot;));
assert (streq (zhttp_request_content (request), &quot;Hello!&quot;));
zhttp_response_t *response = zhttp_response_new ();
zhttp_response_set_content_const (response, &quot;Welcome!&quot;);
zhttp_response_set_status_code (response, 200);
rc = zhttp_response_send (response, worker, &amp;connection);
assert (rc == 0);
zhttp_request_destroy (&amp;request);
zhttp_response_destroy (&amp;response);
zsock_destroy (&amp;worker);
zhttp_server_destroy (&amp;server);
zhttp_server_options_destroy (&amp;options);</pre>  <h2>AUTHORS</h2>
<p>The czmq manual was written by the authors in the AUTHORS file.</p> <h2>RESOURCES</h2>
<p>Main web site: <b></b></p>
<p>Report bugs to the email &lt;<b>zeromq-dev@lists.zeromq.org</b>[1]&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) the Contributors as noted in the AUTHORS file. This file is part of CZMQ, the high-level C binding for 0MQ: http://czmq.zeromq.org. This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0. If a copy of the MPL was not distributed with this file, You can obtain one at http://mozilla.org/MPL/2.0/. LICENSE included with the czmq distribution.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>zeromq-dev@lists.zeromq.org</dd>
</dl>
<p>mailto:zeromq-dev@lists.zeromq.org</p>

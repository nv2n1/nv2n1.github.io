---
title: "zhttp_server_options(3)"
name: "zhttp_server_options"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zhttp_server_options/"
description: "zhttp_server_options – Class for class description"
---

<p>zhttp_server_options – Class for class description</p> <h2>SYNOPSIS</h2>
<pre><code>//  This is a draft class, and may change without notice. It is disabled in
//  stable builds by default. If you use this in applications, please ask
//  for it to be pushed to stable state. Use --enable-drafts to enable.
#ifdef CZMQ_BUILD_DRAFT_API
//  *** Draft method, for development use, may change without warning ***
//  Create a new zhttp_server_options.
CZMQ_EXPORT zhttp_server_options_t *
    zhttp_server_options_new (void);
//  *** Draft method, for development use, may change without warning ***
//  Create options from config tree.
CZMQ_EXPORT zhttp_server_options_t *
    zhttp_server_options_from_config (zconfig_t *config);
//  *** Draft method, for development use, may change without warning ***
//  Destroy the zhttp_server_options.
CZMQ_EXPORT void
    zhttp_server_options_destroy (zhttp_server_options_t **self_p);
//  *** Draft method, for development use, may change without warning ***
//  Get the server listening port.
CZMQ_EXPORT int
    zhttp_server_options_port (zhttp_server_options_t *self);
//  *** Draft method, for development use, may change without warning ***
//  Set the server listening port
CZMQ_EXPORT void
    zhttp_server_options_set_port (zhttp_server_options_t *self, int port);
//  *** Draft method, for development use, may change without warning ***
//  Get the address sockets should connect to in order to receive requests.
CZMQ_EXPORT const char *
    zhttp_server_options_backend_address (zhttp_server_options_t *self);
//  *** Draft method, for development use, may change without warning ***
//  Set the address sockets should connect to in order to receive requests.
CZMQ_EXPORT void
    zhttp_server_options_set_backend_address (zhttp_server_options_t *self, const char *address);
//  *** Draft method, for development use, may change without warning ***
//  Self test of this class.
CZMQ_EXPORT void
    zhttp_server_options_test (bool verbose);
#endif // CZMQ_BUILD_DRAFT_API
Please add '@interface' section in './../src/zhttp_server_options.c'.</code></pre><h2>DESCRIPTION</h2>
<p>zhttp_server_options -</p>
<p>Please add <i>@discuss</i> section in <i>./../src/zhttp_server_options.c</i>.</p> <h2>EXAMPLE</h2>
<p><b>From zhttp_server_options_test method</b>.</p>
 <pre>Please add '@selftest' section in './../src/zhttp_server_options.c'.</pre>  <h2>AUTHORS</h2>
<p>The czmq manual was written by the authors in the AUTHORS file.</p> <h2>RESOURCES</h2>
<p>Main web site: <b></b></p>
<p>Report bugs to the email &lt;<b>zeromq-dev@lists.zeromq.org</b>[1]&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) the Contributors as noted in the AUTHORS file. This file is part of CZMQ, the high-level C binding for 0MQ: http://czmq.zeromq.org. This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0. If a copy of the MPL was not distributed with this file, You can obtain one at http://mozilla.org/MPL/2.0/. LICENSE included with the czmq distribution.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>zeromq-dev@lists.zeromq.org</dd>
</dl>
<p>mailto:zeromq-dev@lists.zeromq.org</p>

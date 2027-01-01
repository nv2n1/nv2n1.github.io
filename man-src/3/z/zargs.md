---
title: "zargs(3)"
name: "zargs"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zargs/"
description: "zargs – Class for Platform independent command line argument parsing helpers"
---

<p>zargs – Class for Platform independent command line argument parsing helpers</p> <h2>SYNOPSIS</h2>
<pre><code>//  This is a draft class, and may change without notice. It is disabled in
//  stable builds by default. If you use this in applications, please ask
//  for it to be pushed to stable state. Use --enable-drafts to enable.
#ifdef CZMQ_BUILD_DRAFT_API
//  *** Draft method, for development use, may change without warning ***
//  Create a new zargs from command line arguments.
CZMQ_EXPORT zargs_t *
    zargs_new (int argc, char **argv);
//  *** Draft method, for development use, may change without warning ***
//  Destroy zargs instance.
CZMQ_EXPORT void
    zargs_destroy (zargs_t **self_p);
//  *** Draft method, for development use, may change without warning ***
//  Return program name (argv[0])
CZMQ_EXPORT const char *
    zargs_progname (zargs_t *self);
//  *** Draft method, for development use, may change without warning ***
//  Return number of positional arguments
CZMQ_EXPORT size_t
    zargs_arguments (zargs_t *self);
//  *** Draft method, for development use, may change without warning ***
//  Return first positional argument or NULL
CZMQ_EXPORT const char *
    zargs_first (zargs_t *self);
//  *** Draft method, for development use, may change without warning ***
//  Return next positional argument or NULL
CZMQ_EXPORT const char *
    zargs_next (zargs_t *self);
//  *** Draft method, for development use, may change without warning ***
//  Return first named parameter value, or NULL if there are no named
//  parameters, or value for which zargs_param_empty (arg) returns true.
CZMQ_EXPORT const char *
    zargs_param_first (zargs_t *self);
//  *** Draft method, for development use, may change without warning ***
//  Return next named parameter value, or NULL if there are no named
//  parameters, or value for which zargs_param_empty (arg) returns true.
CZMQ_EXPORT const char *
    zargs_param_next (zargs_t *self);
//  *** Draft method, for development use, may change without warning ***
//  Return current parameter name, or NULL if there are no named parameters.
CZMQ_EXPORT const char *
    zargs_param_name (zargs_t *self);
//  *** Draft method, for development use, may change without warning ***
//  Return value of named parameter or NULL is it has no value (or was not specified)
CZMQ_EXPORT const char *
    zargs_get (zargs_t *self, const char *name);
//  *** Draft method, for development use, may change without warning ***
//  Return value of one of parameter(s) or NULL is it has no value (or was not specified)
CZMQ_EXPORT const char *
    zargs_getx (zargs_t *self, const char *name, ...);
//  *** Draft method, for development use, may change without warning ***
//  Returns true if named parameter was specified on command line
CZMQ_EXPORT bool
    zargs_has (zargs_t *self, const char *name);
//  *** Draft method, for development use, may change without warning ***
//  Returns true if named parameter(s) was specified on command line
CZMQ_EXPORT bool
    zargs_hasx (zargs_t *self, const char *name, ...);
//  *** Draft method, for development use, may change without warning ***
//  Print an instance of zargs.
CZMQ_EXPORT void
    zargs_print (zargs_t *self);
//  *** Draft method, for development use, may change without warning ***
//  Self test of this class.
CZMQ_EXPORT void
    zargs_test (bool verbose);
#endif // CZMQ_BUILD_DRAFT_API
Please add '@interface' section in './../src/zargs.c'.</code></pre><h2>DESCRIPTION</h2>
<p>zargs - Platform independent command line argument parsing helpers</p>
<p>Platform independent command line argument parsing helpers</p>
<p>There are two kind of elements provided by this class foo --named-parameter --parameter with_value positional arguments -a gain-parameter zargs keeps poision only for arguments, parameters are to be accessed like hash.</p>
<p>It DOES: * provide easy to use CLASS compatible API for accessing argv * is platform independent * provide getopt_long style — argument, which delimits parameters from arguments * makes parameters positon independent</p>
<p>It does NOT * change argv * provide a &quot;declarative&quot; way to define command line interface</p>
<p>In future it SHALL * hide several formats of command line to one (-Idir, --include=dir, --include dir are the same from API pov)</p>
<p>Please add <i>@discuss</i> section in <i>./../src/zargs.c</i>.</p> <h2>EXAMPLE</h2>
<p><b>From zargs_test method</b>.</p>
 <pre>//  Simple create/destroy test
char *argv1[] = {&quot;progname&quot;, &quot;--named1&quot;, &quot;-n1&quot;, &quot;val1&quot;, &quot;positional1&quot;, &quot;--with&quot;, &quot;value&quot;, &quot;--with2=value2&quot;, &quot;-W3value3&quot;, &quot;--&quot;, &quot;--thisis&quot;, &quot;considered&quot;, &quot;positional&quot;, NULL};
zargs_t *self = zargs_new (13, argv1);
assert (self);
assert (streq (zargs_progname (self), &quot;progname&quot;));
assert (streq (zargs_first (self), &quot;positional1&quot;));
assert (streq (zargs_next (self), &quot;--thisis&quot;));
assert (streq (zargs_next (self), &quot;considered&quot;));
assert (streq (zargs_next (self), &quot;positional&quot;));
assert (!zargs_next (self));
assert (zargs_has (self, &quot;--named1&quot;));
assert (zargs_has (self, &quot;-n1&quot;));
assert (!zargs_has (self, &quot;--not at all&quot;));
assert (!(zargs_get (self, &quot;--named1&quot;)));
assert (streq (zargs_get (self, &quot;-n1&quot;), &quot;val1&quot;));
// common usages - test for -h/--help
bool has_help = zargs_hasx (self, &quot;--help&quot;, &quot;-h&quot;, NULL);
assert (!has_help);
zargs_destroy (&amp;self);</pre>  <h2>AUTHORS</h2>
<p>The czmq manual was written by the authors in the AUTHORS file.</p> <h2>RESOURCES</h2>
<p>Main web site: <b></b></p>
<p>Report bugs to the email &lt;<b>zeromq-dev@lists.zeromq.org</b>[1]&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) the Contributors as noted in the AUTHORS file. This file is part of CZMQ, the high-level C binding for 0MQ: http://czmq.zeromq.org. This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0. If a copy of the MPL was not distributed with this file, You can obtain one at http://mozilla.org/MPL/2.0/. LICENSE included with the czmq distribution.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>zeromq-dev@lists.zeromq.org</dd>
</dl>
<p>mailto:zeromq-dev@lists.zeromq.org</p>

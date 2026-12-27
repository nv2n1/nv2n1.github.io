---
title: "brlapi_describedkeycode_t(3)"
name: "brlapi_describedkeycode_t"
section: "3"
letter: "b"
url: "/docs/linux/man/3-brlapi_describedkeycode_t/"
description: "brlapi_describedKeyCode_t"
---

<p>brlapi_describedKeyCode_t</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;brlapi.h&gt;</code></pre><h3>Data Fields</h3><p>const char * type const char * command unsigned int argument unsigned int flags const char * flag [64 - BRLAPI_KEY_FLAGS_SHIFT] brlapi_expandedKeyCode_t values</p><h2>Detailed Description</h2>
<p>Structure holding the components of a key code as returned by <b>brlapi_describeKeyCode()</b></p> <h2>Field Documentation</h2> <h3>unsigned int brlapi_describedKeyCode_t::argument</h3>
<p>the argument value</p> <h3>const char* brlapi_describedKeyCode_t::command</h3>
<p>the command name</p> <h3>const char* brlapi_describedKeyCode_t::flag[64 - <b>BRLAPI_KEY_FLAGS_SHIFT</b>]</h3>
<p>the flag names</p> <h3>unsigned int brlapi_describedKeyCode_t::flags</h3>
<p>the flag count</p> <h3>const char* brlapi_describedKeyCode_t::type</h3>
<p>the type name</p> <h3><b>brlapi_expandedKeyCode_t</b> brlapi_describedKeyCode_t::values</h3>
<p>the actual values of the components</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for BrlAPI from the source code.</p>

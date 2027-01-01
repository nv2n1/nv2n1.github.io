---
title: "log4c_LOG4C_LOCATION_INFO_INITIALIZER(3)"
name: "log4c_log4c_location_info_initializer"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log4c_log4c_location_info_initializer/"
description: "location_info.h – The internal representation of caller location information."
---

<p>location_info.h – The internal representation of caller location information.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;log4c/defs.h&gt;</code></pre><h3>Data Structures</h3><p>struct log4c_location_info_t logging location information</p><h3>Macros</h3><pre><code>#define LOG4C_LOCATION_INFO_INITIALIZER(user_data)
#define log4c_location __log4c_location(__LINE__)</code></pre><h2>Detailed Description</h2>
<p>The internal representation of caller location information.</p>
<p>When a affirmative logging decision is made a <b>log4c_location_info_t</b> is created and is passed around the different log4c components.</p> <h2>Macro Definition Documentation</h2> <h3>#define log4c_location __log4c_location(__LINE__)</h3>
<p>This macro returns the literal representation of a logging event location</p> <h3>#define LOG4C_LOCATION_INFO_INITIALIZER( user_data)</h3>
<p><b>Value:</b></p>
<pre>{ __FILE__, __LINE__, &quot;(nil)&quot;, user_data }</pre>

<p><b>log4c_location_info_t</b> initializer</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for log4c from the source code.</p>

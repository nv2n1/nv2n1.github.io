---
title: "waffle_error_to_string(3)"
name: "waffle_error_to_string"
section: "3"
letter: "w"
url: "/docs/linux/man/3-waffle_error_to_string/"
description: "waffle_error, waffle_error_get_info, waffle_error_get_code, waffle_error_to_string – Thread-local error state"
---

<p>waffle_error, waffle_error_get_info, waffle_error_get_code, waffle_error_to_string – Thread-local error state</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;waffle.h&gt;
enum waffle_error {...};
struct waffle_error_info {
    enum waffle_error code;
    const char *message;
    size_t message_length;
};
      
const struct waffle_error_info* waffle_error_get_info(void);
enum waffle_error waffle_error_get_code(void);
const char* waffle_error_to_string(enum waffle_errore);</code></pre><h2>DESCRIPTION</h2>
<p>Waffle functions usually return either a <b>bool</b>, in which false indicates failure, or a pointer, in which null indicates failure. In addition to returning a flag indicating failure, most functions also clear and then set some thread-local error state.</p>
<p>The only functions that do not alter waffle's error state are listed here and are explicitly documented as such. All functions listed here can be called before waffle has been successfully initialized with <b><a href="/docs/linux/man/3-waffle_init/">waffle_init</a></b>(3)</p>
<p><b>struct waffle_error_info</b></p>
<p>This struct contains the user-visible portion of waffle's thread-local error state.</p><p><i>code</i> may be any token from <b>enum waffle_error</b>.</p>
<p><i>message</i> often contains a descriptive message about the error. It is never null, though it may be the empty string.</p>
<p><i>message_length</i> is the length of <i>message</i> according to <b><a href="/docs/linux/man/3-strlen/">strlen</a></b>(3).</p> <p><b>waffle_error_to_string()</b></p>
<p>Convert a <b>waffle_error</b> token to a string. For example, convert <b>WAFFLE_ERROR_UNKNOWN</b> to &quot;WAFFLE_ERROR_UNKNOWN&quot;. Return null if the token is not a valid error token.</p><p>This function always sets the error code to <b>WAFFLE_ERROR_NONE</b>.</p> <p><b>waffle_error_get_info()</b></p>
<p>Get information about the current thread's error state.</p><p>This function never returns null. The returned pointer becomes invalid when the thread-local error state changes.</p>
<p>This function does not alter waffle's error state.</p> <p><b>waffle_error_get_code()</b></p>
<p>Get the current thread's error code. Calling this function is equivalent to obtaining the error code with waffle_error_get_info()-&gt;code.</p><p>This function does not alter waffle's error state.</p> <p><b>enum waffle_error</b></p>
<p>For reference, below is the complete list of waffle's error codes.</p><p><b>WAFFLE_NO_ERROR</b> = 0x00</p>
<p>The function succeeded.</p>
<p><b>WAFFLE_ERROR_FATAL</b> = 0x01</p>
<p>Waffle encountered a fatal error. All future waffle calls result in undefined behavior.</p>
<p><b>WAFFLE_ERROR_UNKNOWN</b> = 0x02</p>
<p>Waffle encountered an error for which it lacks an error code. This is usually produced when an underlying native call, such as <b><a href="/docs/linux/man/3-xopendisplay/">XOpenDisplay</a></b>(3), fails for an unknown reason.</p>
<p><b>WAFFLE_ERROR_INTERNAL</b> = 0x03</p>
<p>You found a bug in waffle. Please report it. The error message, obtained by <b>waffle_error_get_info()</b>, should contain a description of the bug.</p>
<p><b>WAFFLE_ERROR_BAD_ALLOC</b> = 0x04</p>
<p>Waffle failed to allocate memory.</p>
<p><b>WAFFLE_ERROR_NOT_INITIALIZED</b> = 0x05</p>
<p>The failed function requires waffle to be initialized with <b><a href="/docs/linux/man/3-waffle_init/">waffle_init</a></b>(3).</p>
<p><b>WAFFLE_ERROR_ALREADY_INITIALIZED</b> = 0x06</p>
<p>If waffle has already been initialized by a successful call to <b><a href="/docs/linux/man/3-waffle_init/">waffle_init</a></b>(3), then subsequent calls to <b>waffle_init()</b> produce this error.</p>
<p><b>WAFFLE_ERROR_BAD_ATTRIBUTE</b> = 0x08</p>
<p>An unrecognized attribute name or attribute value was passed in an attribute list.</p>
<p><b>WAFFLE_ERROR_BAD_PARAMETER</b> = 0x10</p>
<p>The failed function was passed an invalid argument.</p>
<p><b>WAFFLE_ERROR_BAD_DISPLAY_MATCH</b> = 0x11</p>
<p>The waffle objects passed to the failed function belong to different displays.</p>
<p><b>WAFFLE_ERROR_UNSUPPORTED_ON_PLATFORM</b> = 0x12</p>
<p>The requested action is unsupported on the current system or platform, but is otherwise valid.</p><p>For example, attempting to choose a <b>waffle_config</b> whose API is OpenGL ES1 on a system that doesn't OpenGL ES1 will produce this error.</p> <p><b>WAFFLE_ERROR_BUILT_WITHOUT_SUPPORT</b> = 0x13</p>
<p>Waffle was built without support for the requested action.</p><p>For example, if waffle was built without support for GBM, then calling waffle_init() with attribute WAFFLE_PLATFORM=WAFFLE_PLATFORM_GBM will produce this error.</p>  <h2>ISSUES</h2>
<p>Please report bugs or and feature requests to <b>https://gitlab.freedesktop.org/mesa/waffle/issues</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-waffle/">waffle</a></b>(7)</p> <h2>AUTHOR</h2>
<p><b>Chad Versace</b> &lt;chad.versace@linux.intel.com&gt;</p>
<p>Former maintainer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2013 Intel <br/>
</p>
<p>This manual page is licensed under the Creative Commons Attribution-ShareAlike 3.0 United States License (CC BY-SA 3.0). To view a copy of this license, visit <b>http://creativecommons.org.license/by-sa/3.0/us</b>.</p>

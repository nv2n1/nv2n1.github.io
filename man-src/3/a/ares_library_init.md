---

title: "ares_library_init(3)"
name: "ares_library_init"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_library_init/"
description: "ares_library_init – c-ares library initialization"
---

<p>ares_library_init – c-ares library initialization</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
int ares_library_init(int flags)
int ares_library_init_mem(int flags,
                          void *(*amalloc)(size_t),
                          void (*afree)(void *ptr),
                          void (*arealloc)(void *ptr, size_t size))</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ares_library_init</b> function performs initializations internally required by the c-ares library that must take place before any other function provided by c-ares can be used in a program.</p>
<p>This function must be called at least once within the life of a program, before the program actually executes any other c-ares library function. Initializations done by this function remain effective until a number of calls to <i><a href="/docs/linux/man/3-ares_library_cleanup/">ares_library_cleanup</a>(3)</i> equal to the number of calls to this function are performed.</p>
<p>Successive calls to this function do nothing further, only the first call done when c-ares is in an uninitialized state is actually effective.</p>
<p>The <i>flags</i> parameter is a bit pattern that tells c-ares exactly which features should be initialized, as described below. Set the desired bits by ORing the values together. In normal operation you should specify <i>ARES_LIB_INIT_ALL</i>. Don't use any other value unless you are familiar with it and trying to control some internal c-ares feature.</p>
<p>The <b>ares_library_init_mem</b> function allows the caller to provide memory management functions that the c-ares library will be use instead of <i><a href="/docs/linux/man/3-malloc/">malloc</a>(3)</i>, <i><a href="/docs/linux/man/3-free/">free</a>(3)</i> and <i><a href="/docs/linux/man/3-realloc/">realloc</a>(3)</i>.</p>
<p><b>This function is not thread safe.</b> You have to call it once the program has started, but this call must be done before the program starts any other thread. This is required to avoid potential race conditions in library initialization, and also due to the fact that <i><a href="/docs/linux/man/3-ares_library_init/">ares_library_init</a>(3)</i> might call functions from other libraries that are thread unsafe, and could conflict with any other thread that is already using these other libraries.</p>
<p>On Windows platforms, the library user should ensure that <i>WSAStartup()</i> is called before the c-ares library is initialized and used.</p>
<p>Win32/64 application DLLs shall not call <i><a href="/docs/linux/man/3-ares_library_init/">ares_library_init</a>(3)</i> from the DllMain function. Doing so will produce deadlocks and other problems.</p> <h2>FLAGS</h2>
<dl> 
<dt><b>ARES_LIB_INIT_ALL</b></dt> 
<dd>Initialize everything possible. This sets all known bits.</dd> 
<dt><b>ARES_LIB_INIT_WIN32</b></dt> 
<dd>Initialize Win32/64 specific libraries. As of c-ares 1.19.0, this is ignored as there are no currently dynamically loaded libraries.</dd> 
<dt><b>ARES_LIB_INIT_NONE</b></dt> 
<dd>Initialize nothing extra. This sets no bit.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i><a href="/docs/linux/man/3-ares_library_init/">ares_library_init</a>(3)</i> returns 0. Otherwise, a non-zero error number is returned to indicate the error. Except for <i><a href="/docs/linux/man/3-ares_strerror/">ares_strerror</a>(3)</i>, you shall not call any other c-ares function upon <i><a href="/docs/linux/man/3-ares_library_init/">ares_library_init</a>(3)</i> failure.</p> <h2>AVAILABILITY</h2>
<p>This function was first introduced in c-ares version 1.7.0 along with the definition of preprocessor symbol <i>CARES_HAVE_ARES_LIBRARY_INIT</i> as an indication of the availability of this function. Its recursive behavior, which requires a matching number of calls to <i><a href="/docs/linux/man/3-ares_library_cleanup/">ares_library_cleanup</a>(3)</i> in order to deinitialize the library, is present since c-ares version 1.10.0. Earlier versions would deinitialize the library on the first call to <i><a href="/docs/linux/man/3-ares_library_cleanup/">ares_library_cleanup</a>(3)</i>.</p>
<p>Since the introduction of this function it is absolutely mandatory to call it for any Win32/64 program using c-ares.</p>
<p>Non-Win32/64 systems can still use c-ares version 1.7.0 without calling <i><a href="/docs/linux/man/3-ares_library_init/">ares_library_init</a>(3)</i> due to the fact that <i>currently</i> it is nearly a do-nothing function on non-Win32/64 platforms at this point.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ares_library_cleanup/">ares_library_cleanup</a></b>(3), <b><a href="/docs/linux/man/3-ares_strerror/">ares_strerror</a></b>(3)</p>

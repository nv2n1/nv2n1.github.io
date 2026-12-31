---

title: "iv_fd_set_handler_out(3)"
name: "iv_fd_set_handler_out"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iv_fd_set_handler_out/"
description: "iv_fd_register, iv_fd_register_try, iv_fd_unregister, iv_fd_registered, iv_fd_set_handler_in, iv_fd_set_handler_err, iv_fd_set_handler_out – deal with ivykis file descriptors"
---

<p>iv_fd_register, iv_fd_register_try, iv_fd_unregister, iv_fd_registered, iv_fd_set_handler_in, iv_fd_set_handler_err, iv_fd_set_handler_out – deal with ivykis file descriptors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;iv.h&gt;
struct iv_fd {
        int             fd;
        void            *cookie;
        void            (*handler_in)(void *);
        void            (*handler_out)(void *);
        void            (*handler_err)(void *);
};
void IV_FD_INIT(struct iv_fd *fd);
void iv_fd_register(struct iv_fd *fd);
int iv_fd_register_try(struct iv_fd *fd);
void iv_fd_unregister(struct iv_fd *fd);
int iv_fd_registered(const struct iv_fd *fd);
void iv_fd_set_handler_in(struct iv_fd *fd, void (*handler)(void *));
void iv_fd_set_handler_out(struct iv_fd *fd, void (*handler)(void *));
void iv_fd_set_handler_err(struct iv_fd *fd, void (*handler)(void *));</code></pre><h2>DESCRIPTION</h2>
<p>The functions <b>iv_fd_register</b> and <b>iv_fd_unregister</b> register, respectively unregister, a file descriptor with the current thread's ivykis event loop. Calling <b>iv_fd_registered</b> on a file descriptor returns true if that file descriptor is currently registered with ivykis.</p>
<p>When a file descriptor that is registered with ivykis becomes ready for input or output, or an error condition occurs on that file descriptor, and a callback function for that event has been specified, that callback function will be called in the thread that the file descriptor was registered in.</p>
<p>And conversely, when a file descriptor that is already ready for input or output or already has an error condition set is registered with ivykis, and the corresponding callback function pointer is not NULL, the callback function will be called in the next iteration of the current thread's ivykis event loop.</p>
<p>Before a file descriptor is registered, it must have been initialised by calling <b>IV_FD_INIT</b> on it, and must have had its <b>-&gt;fd</b> member field set to a valid OS file descriptor. The <b>-&gt;handler_in, -&gt;handler_out</b> and <b>-&gt;handler_err</b> member fields point to callback functions that are to be called when the specified file descriptor becomes ready for input or output or an error condition occurs. If any handler function is set to <b>NULL,</b> it indicates that the application is not interested in being notified of the corresponding event.</p>
<p>An application is not allowed to change the <b>-&gt;fd</b> member while a file descriptor is registered.</p>
<p><b>iv_fd_set_handler_in</b> changes the callback function to be called when descriptor <b>fd</b> becomes ready for input. An application is not allowed to directly change the <b>-&gt;handler_in</b> member after the file descriptor has been registered, this function has to be used instead. Conversely, it is not allowed to use this function before the file descriptor has been registered.</p>
<p><b>iv_fd_set_handler_out</b> is analogous to <b>iv_fd_set_handler_in,</b> only it deals with the callback function for output readiness <b>(-&gt;handler_out).</b></p>
<p><b>iv_fd_set_handler_err</b> is analogous to <b>iv_fd_set_handler_in</b> and <b>iv_fd_set_handler_out,</b> only it deals with the callback function for error conditions <b>(-&gt;handler_err).</b></p>
<p>When a handler function was NULL, and was set to a non-NULL value by calling <b>iv_fd_set_handler_in, iv_fd_set_handler_out</b> or <b>iv_fd_set_handler_err,</b> and the file descriptor was already ready for input or output, or already had an error condition set, an event is generated, and the specified callback function will be called in the next iteration of the current thread's event loop. The application does not need to poll the file descriptor to see if a condition was already raised.</p>
<p>Callback functions are passed a <b>cookie</b> value as their first and sole argument. If the application wishes to use this facility for transferring data to the callback function, it should set the <b>-&gt;cookie</b> member of a file descriptor to a value of type <b>void *.</b> This value can be modified directly by the application at any time without calling a helper function.</p>
<p>When a file descriptor is registered with ivykis, it is transparently set to nonblocking mode, and configured to be closed on <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3).</p>
<p>An application is allowed to unregister a file descriptor from within any callback function, including callback functions triggered by that file descriptor itself, and even to free the memory corresponding to that file descriptor from any callback function, but a <b>struct iv_fd</b> can only be unregistered in the thread that it was registered from.</p>
<p>It is allowed to register the same underlying OS file descriptor in multiple threads, but a given <b>struct iv_fd</b> can only be registered in one thread at a time.</p>
<p><b>iv_fd_register</b> does not return errors to the caller, and in case of an error while registering the file descriptor, for example if it isn't open or is unpollable, <b>iv_fatal</b>(2) will be invoked. If it is not known whether registering the file descriptor with the kernel will be successful or not, use <b>iv_fd_register_try</b> instead, which is a variant on <b>iv_fd_register</b> which returns a nonzero value in case of a registration error. Since <b>iv_fd_register_try</b> disables various internal optimisations, it is recommended to use <b>iv_fd_register</b> whenever possible.</p>
<p>See <b><a href="/docs/linux/man/3-iv_examples/">iv_examples</a></b>(3) for programming examples.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ivykis/">ivykis</a></b>(3), <b><a href="/docs/linux/man/3-iv_examples/">iv_examples</a></b>(3)</p>

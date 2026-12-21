---

title: "getcontext(3)"
name: "getcontext"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getcontext/"
description: "getcontext, setcontext – get or set the user context"
---

<p>getcontext, setcontext – get or set the user context</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ucontext.h&gt;
int getcontext(ucontext_t *ucp);
int setcontext(const ucontext_t *ucp);</code></pre><h2>DESCRIPTION</h2>
<p>In a System V-like environment, one has the two types <i>mcontext_t</i> and <i>ucontext_t</i> defined in <i>&lt;ucontext.h&gt;</i> and the four functions <b>getcontext</b>(), <b>setcontext</b>(), <b><a href="/docs/linux/man/3-makecontext/">makecontext</a></b>(3), and <b><a href="/docs/linux/man/3-swapcontext/">swapcontext</a></b>(3) that allow user-level context switching between multiple threads of control within a process.</p>
<p>The <i>mcontext_t</i> type is machine-dependent and opaque. The <i>ucontext_t</i> type is a structure that has at least the following fields:</p>

<pre>typedef struct ucontext_t {
    struct ucontext_t *uc_link;
    sigset_t          uc_sigmask;
    stack_t           uc_stack;
    mcontext_t        uc_mcontext;
    ...
} ucontext_t;
</pre><p>with <i>sigset_t</i> and <i>stack_t</i> defined in <i>&lt;signal.h&gt;</i>. Here <i>uc_link</i> points to the context that will be resumed when the current context terminates (in case the current context was created using <b><a href="/docs/linux/man/3-makecontext/">makecontext</a></b>(3)), <i>uc_sigmask</i> is the set of signals blocked in this context (see <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2)), <i>uc_stack</i> is the stack used by this context (see <b><a href="/docs/linux/man/2-sigaltstack/">sigaltstack</a></b>(2)), and <i>uc_mcontext</i> is the machine-specific representation of the saved context, that includes the calling thread's machine registers.</p>
<p>The function <b>getcontext</b>() initializes the structure pointed to by <i>ucp</i> to the currently active context.</p>
<p>The function <b>setcontext</b>() restores the user context pointed to by <i>ucp</i>. A successful call does not return. The context should have been obtained by a call of <b>getcontext</b>(), or <b><a href="/docs/linux/man/3-makecontext/">makecontext</a></b>(3), or received as the third argument to a signal handler (see the discussion of the <b>SA_SIGINFO</b> flag in <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2)).</p>
<p>If the context was obtained by a call of <b>getcontext</b>(), program execution continues as if this call just returned.</p>
<p>If the context was obtained by a call of <b><a href="/docs/linux/man/3-makecontext/">makecontext</a></b>(3), program execution continues by a call to the function <i>func</i> specified as the second argument of that call to <b><a href="/docs/linux/man/3-makecontext/">makecontext</a></b>(3). When the function <i>func</i> returns, we continue with the <i>uc_link</i> member of the structure <i>ucp</i> specified as the first argument of that call to <b><a href="/docs/linux/man/3-makecontext/">makecontext</a></b>(3). When this member is NULL, the thread exits.</p>
<p>If the context was obtained by a call to a signal handler, then old standard text says that &quot;program execution continues with the program instruction following the instruction interrupted by the signal&quot;. However, this sentence was removed in SUSv2, and the present verdict is &quot;the result is unspecified&quot;.</p> <h2>RETURN VALUE</h2>
<p>When successful, <b>getcontext</b>() returns 0 and <b>setcontext</b>() does not return. On error, both return -1 and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p>None defined.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getcontext (), setcontext ()</td> <td>Thread safety</td> <td>MT-Safe race:ucp</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>SUSv2, POSIX.1-2001.</p>
<p>POSIX.1-2008 removes these functions, citing portability issues, and recommending that applications be rewritten to use POSIX threads instead.</p> <h2>NOTES</h2>
<p>The earliest incarnation of this mechanism was the <b><a href="/docs/linux/man/3-setjmp/">setjmp</a></b>(3)/<b><a href="/docs/linux/man/3-longjmp/">longjmp</a></b>(3) mechanism. Since that does not define the handling of the signal context, the next stage was the <b><a href="/docs/linux/man/3-sigsetjmp/">sigsetjmp</a></b>(3)/<b><a href="/docs/linux/man/3-siglongjmp/">siglongjmp</a></b>(3) pair. The present mechanism gives much more control. On the other hand, there is no easy way to detect whether a return from <b>getcontext</b>() is from the first call, or via a <b>setcontext</b>() call. The user has to invent their own bookkeeping device, and a register variable won't do since registers are restored.</p>
<p>When a signal occurs, the current user context is saved and a new context is created by the kernel for the signal handler. Do not leave the handler using <b><a href="/docs/linux/man/3-longjmp/">longjmp</a></b>(3): it is undefined what would happen with contexts. Use <b><a href="/docs/linux/man/3-siglongjmp/">siglongjmp</a></b>(3) or <b>setcontext</b>() instead.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/2-sigaltstack/">sigaltstack</a></b>(2), <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2), <b><a href="/docs/linux/man/3-longjmp/">longjmp</a></b>(3), <b><a href="/docs/linux/man/3-makecontext/">makecontext</a></b>(3), <b><a href="/docs/linux/man/3-sigsetjmp/">sigsetjmp</a></b>(3), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p>

---
title: "libunwind-setjmp(3)"
name: "libunwind-setjmp"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libunwind-setjmp/"
description: "libunwind-setjmp – libunwind-based non-local gotos"
---

<p>libunwind-setjmp -- libunwind-based non-local gotos</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;setjmp.h&gt;
int setjmp(jmp_buf env);
void longjmp(jmp_buf env, int val);
int _setjmp(jmp_buf env);
void _longjmp(jmp_buf env, int val);
int sigsetjmp(sigjmp_buf env, int savemask);
void siglongjmp(sigjmp_buf env, int val);</code></pre><h2>DESCRIPTION</h2>
<p>The unwind-setjmp library offers a libunwind-based implementation of non-local gotos. This implementation is intended to be a drop-in replacement for the normal, system-provided routines of the same name. The main advantage of using the unwind-setjmp library is that setting up a non-local goto via one of the setjmp() routines is very fast. Typically, just 2 or 3 words need to be saved in the jump-buffer (plus one call to <a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a>(2), in the case of sigsetjmp). On the other hand, executing a non-local goto by calling one of the longjmp() routines tends to be much slower than with the system-provided routines. In fact, the time spent on a longjmp() will be proportional to the number of call frames that exist between the points where setjmp() and longjmp() were called. For this reason, the unwind-setjmp library is beneficial primarily in applications that frequently call setjmp() but only rarely call longjmp().</p> <h2>CAVEATS</h2>
<dl> 
<dt><b>*</b></dt> 
<dd>The correct operation of this library depends on the presence of correct unwind information. On newer platforms, this is rarely an issue. On older platforms, care needs to be taken to ensure that each of the functions whose stack frames may have to be unwound during a longjmp() have correct unwind information (on those platforms, there is usually a compiler-switch, such as <b>-funwind-tables</b>, to request the generation of unwind information).</dd> 
<dt><b>*</b></dt> 
<dd>The contents of jmp_buf and sigjmp_buf as setup and used by these routines is completely different from the ones used by the system-provided routines. Thus, a jump-buffer created by the libunwind-based setjmp()/_setjmp may only be used in a call to the libunwind-based longjmp()/_longjmp(). The analogous applies for sigjmp_buf with sigsetjmp() and siglongjmp().</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>-l</b>unwind-setjmp</dt> 
<dd>The library an application should be linked against to ensure it uses the libunwind-based non-local goto routines.</dd>
</dl> <h2>SEE ALSO</h2>
<p>libunwind(3libunwind), <a href="/docs/linux/man/3-setjmp/">setjmp</a>(3), <a href="/docs/linux/man/3-longjmp/">longjmp</a>(3), _setjmp(3), _longjmp(3), <a href="/docs/linux/man/3-sigsetjmp/">sigsetjmp</a>(3), <a href="/docs/linux/man/3-siglongjmp/">siglongjmp</a>(3)</p> <h2>AUTHOR</h2>
<p>David Mosberger-Tang <br/> Email: <b>dmosberger@gmail.com</b> <br/> WWW: <b>http://www.nongnu.org/libunwind/</b>.</p>

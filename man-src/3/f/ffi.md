---

title: "ffi(3)"
name: "ffi"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi/"
description: "FFI – Foreign Function Interface"
---

<p><code>FFI</code> – Foreign Function Interface</p> <h2>LIBRARY</h2>
<p>libffi, -lffi</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ffi.h&gt;
ffi_status
ffi_prep_cif(ffi_cif *cif, ffi_abi abi, unsigned int nargs, ffi_type *rtype, ffi_type **atypes);
void
ffi_prep_cif_var(ffi_cif *cif, ffi_abi abi, unsigned int nfixedargs, unsigned int ntotalargs, ffi_type *rtype, ffi_type **atypes);
void
ffi_call(ffi_cif *cif, void (*fn)(void), void *rvalue, void **avalue);</code></pre><h2>DESCRIPTION</h2>
<p>The foreign function interface provides a mechanism by which a function can generate a call to another function at runtime without requiring knowledge of the called function's interface at compile time.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ffi_prep_cif/">ffi_prep_cif</a>(3), <a href="/docs/linux/man/3-ffi_prep_cif_var/">ffi_prep_cif_var</a>(3), <a href="/docs/linux/man/3-ffi_call/">ffi_call</a>(3)</p>

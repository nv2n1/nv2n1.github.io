---

title: "ffi_prep_cif(3)"
name: "ffi_prep_cif"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi_prep_cif/"
description: "ffi_prep_cif – Prepare a ffi_cif structure for use with ffi_call"
---

<p><code>ffi_prep_cif</code> – Prepare a <code>ffi_cif</code> structure for use with <code>ffi_call</code></p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ffi.h&gt;
ffi_status
ffi_prep_cif(ffi_cif *cif, ffi_abi abi, unsigned int nargs, ffi_type *rtype, ffi_type **atypes);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ffi_prep_cif</code> function prepares a <code>ffi_cif</code> structure for use with <code>ffi_call</code> <var>abi</var> specifies a set of calling conventions to use. <var>atypes</var> is an array of <var>nargs</var> pointers to <code>ffi_type</code> structs that describe the data type, size and alignment of each argument. <var>rtype</var> points to an <code>ffi_type</code> that describes the data type, size and alignment of the return value. Note that to call a variadic function <code>ffi_prep_cif_var</code> must be used instead.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, <code>ffi_prep_cif</code> returns <code>FFI_OK</code>. It will return <code>FFI_BAD_TYPEDEF</code> if <var>cif</var> is <code>NULL</code> or <var>atypes</var> or <var>rtype</var> is malformed. If <var>abi</var> does not refer to a valid ABI, <code>FFI_BAD_ABI</code> will be returned. Available ABIs are defined in <code>&lt;ffitarget.h&gt;</code>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ffi/">ffi</a>(3), <a href="/docs/linux/man/3-ffi_call/">ffi_call</a>(3), <a href="/docs/linux/man/3-ffi_prep_cif_var/">ffi_prep_cif_var</a>(3)</p>

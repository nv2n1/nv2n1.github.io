---
title: "recursive_session_key_scan(3)"
name: "recursive_session_key_scan"
section: "3"
letter: "r"
url: "/docs/linux/man/3-recursive_session_key_scan/"
description: "recursive_key_scan, recursive_session_key_scan – apply a function to all keys in a keyring tree"
---

<p>recursive_key_scan, recursive_session_key_scan – apply a function to all keys in a keyring tree</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;keyutils.h&gt;
typedef int (*recursive_key_scanner_t)(key_serial_t parent,
    key_serial_t key, char *desc, int desc_len, void *data);
long recursive_key_scan(key_serial_t keyring,
    recursive_key_scanner_t func, void *data);
long recursive_session_key_scan(recursive_key_scanner_t func,
    void *data);</code></pre><h2>DESCRIPTION</h2>
<p><b>recursive_key_scan</b>() performs a depth-first recursive scan of the specified <i>keyring</i> tree and applies <i>func</i> to every link found in the accessible keyrings in that tree. <i>data</i> is passed to each invocation of func.</p>
<p>The return values of <i>func</i> are summed and returned as the overall return value. Errors are ignored. Inaccessible keyrings are not scanned, but links to them are still passed to func.</p>
<p><b>recursive_session_key_scan</b>() works exactly like <b>recursive_key_scan</b>() with the caller's session keyring specified as the starting keyring.</p>
<p>The callback function is called for each link found in all the keyrings in the nominated tree and so may be called multiple times for a particular key if that key has multiple links to it.</p>
<p>The callback function is passed the following parameters:</p>
<dl> 
<dt><b>parent</b></dt> 
<dd>The keyring containing the link or 0 for the initial key.</dd> 
<dt><b>key</b></dt> 
<dd>The key to which the link points.</dd> 
<dt><b>desc</b> and <b>desc_len</b></dt> 
<dd>A pointer to the raw description and its length as retrieved with <b>keyctl_describe_alloc</b>(). These will be NULL and -1 respectively if the description couldn't be retrieved and <i>errno</i> will retain the error from <b>keyctl_describe_alloc</b>().</dd> 
<dt><b>data</b></dt> 
<dd>The data passed to the scanner function.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>These functions return the sum of the results of the callback functions they invoke.</p> <h2>ERRORS</h2>
<p>Ignored.</p> <h2>LINKING</h2>
<p>When linking, <b>-lkeyutils</b> should be specified to the linker.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <b>keyctl_describe_alloc</b>(3), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7)</p>

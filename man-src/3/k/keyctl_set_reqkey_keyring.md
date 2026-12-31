---

title: "keyctl_set_reqkey_keyring(3)"
name: "keyctl_set_reqkey_keyring"
section: "3"
letter: "k"
url: "/docs/linux/man/3-keyctl_set_reqkey_keyring/"
description: "keyctl_set_reqkey_keyring – set the implicit destination keyring"
---

<p>keyctl_set_reqkey_keyring – set the implicit destination keyring</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;keyutils.h&gt;
long keyctl_set_reqkey_keyring(int reqkey_defl);</code></pre><h2>DESCRIPTION</h2>
<p><b>keyctl_set_reqkey_keyring</b>() sets the default destination for implicit key requests for the current thread and returns the old setting.</p>
<p>After this operation has been issued, keys acquired by implicit key requests, such as might be performed by <b>open</b>() on an AFS or NFS filesystem, will be linked by default to the specified keyring by this function.</p>
<p>The valid values of <i>reqkey_defl</i> are:</p>
<dl> 
<dt><b>KEY_REQKEY_DEFL_NO_CHANGE</b></dt> 
<dd>This makes no change to the current setting.</dd> 
<dt><b>KEY_REQKEY_DEFL_THREAD_KEYRING</b></dt> 
<dd>This makes the thread-specific keyring the default destination.</dd> 
<dt><b>KEY_REQKEY_DEFL_PROCESS_KEYRING</b></dt> 
<dd>This makes the process-specific keyring the default destination.</dd> 
<dt><b>KEY_REQKEY_DEFL_SESSION_KEYRING</b></dt> 
<dd>This makes the session keyring the default destination.</dd> 
<dt><b>KEY_REQKEY_DEFL_USER_KEYRING</b></dt> 
<dd>This makes the UID-specific keyring the default destination.</dd> 
<dt><b>KEY_REQKEY_DEFL_USER_SESSION_KEYRING</b></dt> 
<dd>This makes the UID-specific session keyring the default destination.</dd> 
<dt><b>KEY_REQKEY_DEFL_DEFAULT</b></dt> 
<dd>This selects the default behaviour which is to use the thread-specific keyring if there is one, otherwise the process-specific keyring if there is one, otherwise the session keyring if there is one, otherwise the UID-specific session keyring.</dd>
</dl>
<p>This setting is inherited across <b>fork</b>() and <b>exec</b>().</p>
 <h2>RETURN VALUE</h2>
<p>On success <b>keyctl_set_reqkey_keyring</b>() returns the serial number of the keyring which was the previous default for the current thread. On error, the value <b>-1</b> will be returned and <i>errno</i> will have been set to an appropriate error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The value of <i>reqkey_defl</i> is invalid.</dd>
</dl> <h2>LINKING</h2>
<p>This is a library function that can be found in <i>libkeyutils</i>. When linking, <b>-lkeyutils</b> should be specified to the linker.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/2-add_key/">add_key</a></b>(2), <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2), <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <b><a href="/docs/linux/man/7-keyutils/">keyutils</a></b>(7), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7), <b><a href="/docs/linux/man/8-request-key/">request-key</a></b>(8)</p>

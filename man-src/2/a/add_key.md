---

title: "add_key(2)"
name: "add_key"
section: "2"
letter: "a"
url: "/docs/linux/man/2-add_key/"
description: "add_key – add a key to the kernel's key management facility"
---

<p>add_key – add a key to the kernel's key management facility</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;keyutils.h&gt;
key_serial_t add_key(size_t size;
                     const char *type, const char *description,
                     const void payload[size], size_t size,
                     key_serial_t keyring);</code></pre><p>Note: There is no glibc wrapper for this system call; see NOTES.</p><h2>DESCRIPTION</h2>
<p><b>add_key</b>() creates or updates a key of the given <i>type</i> and <i>description</i>, instantiates it with the <i>payload</i> of size <i>size</i>, attaches it to the nominated <i>keyring</i>, and returns the key's serial number.</p>
<p>The key may be rejected if the provided data is in the wrong format or it is invalid in some other way.</p>
<p>If the destination <i>keyring</i> already contains a key that matches the specified <i>type</i> and <i>description</i>, then, if the key type supports it, that key will be updated rather than a new key being created; if not, a new key (with a different ID) will be created and it will displace the link to the extant key from the keyring.</p>
<p>The destination <i>keyring</i> serial number may be that of a valid keyring for which the caller has <i>write</i> permission. Alternatively, it may be one of the following special keyring IDs:</p>
<dl> 
<dt><b>KEY_SPEC_THREAD_KEYRING</b></dt> 
<dd>This specifies the caller's thread-specific keyring (<b><a href="/docs/linux/man/7-thread-keyring/">thread-keyring</a></b>(7)).</dd> 
<dt><b>KEY_SPEC_PROCESS_KEYRING</b></dt> 
<dd>This specifies the caller's process-specific keyring (<b><a href="/docs/linux/man/7-process-keyring/">process-keyring</a></b>(7)).</dd> 
<dt><b>KEY_SPEC_SESSION_KEYRING</b></dt> 
<dd>This specifies the caller's session-specific keyring (<b><a href="/docs/linux/man/7-session-keyring/">session-keyring</a></b>(7)).</dd> 
<dt><b>KEY_SPEC_USER_KEYRING</b></dt> 
<dd>This specifies the caller's UID-specific keyring (<b><a href="/docs/linux/man/7-user-keyring/">user-keyring</a></b>(7)).</dd> 
<dt><b>KEY_SPEC_USER_SESSION_KEYRING</b></dt> 
<dd>This specifies the caller's UID-session keyring (<b><a href="/docs/linux/man/7-user-session-keyring/">user-session-keyring</a></b>(7)).</dd>
</dl> <h3>Key types</h3>
<p>The key <i>type</i> is a string that specifies the key's type. Internally, the kernel defines a number of key types that are available in the core key management code. Among the types that are available for user-space use and can be specified as the <i>type</i> argument to <b>add_key</b>() are the following:</p>
<dl> 
<dt><i>&quot;keyring&quot;</i></dt> 
<dd>Keyrings are special key types that may contain links to sequences of other keys of any type. If this interface is used to create a keyring, then <i>payload</i> should be NULL and <i>size</i> should be zero.</dd> 
<dt><i>&quot;user&quot;</i></dt> 
<dd>This is a general purpose key type whose payload may be read and updated by user-space applications. The key is kept entirely within kernel memory. The payload for keys of this type is a blob of arbitrary data of up to 32,767 bytes.</dd> 
<dt><i>&quot;logon&quot;</i> (since Linux 3.3)</dt> 
<dd>This key type is essentially the same as <i>&quot;user&quot;</i>, but it does not permit the key to read. This is suitable for storing payloads that you do not want to be readable from user space.</dd>
</dl>
<p>This key type vets the <i>description</i> to ensure that it is qualified by a &quot;service&quot; prefix, by checking to ensure that the <i>description</i> contains a ':' that is preceded by other characters.</p>
<dl> 
<dt><i>&quot;big_key&quot;</i> (since Linux 3.13)</dt> 
<dd>This key type is similar to <i>&quot;user&quot;</i>, but may hold a payload of up to 1 MiB. If the key payload is large enough, then it may be stored encrypted in tmpfs (which can be swapped out) rather than kernel memory.</dd>
</dl>
<p>For further details on these key types, see <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7).</p> <h2>RETURN VALUE</h2>
<p>On success, <b>add_key</b>() returns the serial number of the key it created or updated. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The keyring wasn't available for modification by the user.</dd> 
<dt><b>EDQUOT</b></dt> 
<dd>The key quota for this user would be exceeded by creating this key or linking it to the keyring.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>One or more of <i>type</i>, <i>description</i>, and <i>payload</i> points outside process's accessible address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The size of the string (including the terminating null byte) specified in <i>type</i> or <i>description</i> exceeded the limit (32 bytes and 4096 bytes respectively).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The payload data was invalid.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>type</i> was <i>&quot;logon&quot;</i> and the <i>description</i> was not qualified with a prefix string of the form <i>&quot;service:&quot;</i>.</dd> 
<dt><b>EKEYEXPIRED</b></dt> 
<dd>The keyring has expired.</dd> 
<dt><b>EKEYREVOKED</b></dt> 
<dd>The keyring has been revoked.</dd> 
<dt><b>ENOKEY</b></dt> 
<dd>The keyring doesn't exist.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory to create a key.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The <i>type</i> started with a period ('.'). Key types that begin with a period are reserved to the implementation.</dd> 
<dt><b>EPERM</b></dt> 
<dd><i>type</i> was <i>&quot;keyring&quot;</i> and the <i>description</i> started with a period ('.'). Keyrings with descriptions (names) that begin with a period are reserved to the implementation.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.10.</p> <h2>NOTES</h2>
<p>glibc does not provide a wrapper for this system call. A wrapper is provided in the <i>libkeyutils</i> library. (The accompanying package provides the <i>&lt;keyutils.h&gt;</i> header file.) When employing the wrapper in that library, link with <i>-lkeyutils</i>.</p> <h2>EXAMPLES</h2>
<p>The program below creates a key with the type, description, and payload specified in its command-line arguments, and links that key into the session keyring. The following shell session demonstrates the use of the program:</p>

<pre>$<b> ./a.out user mykey &quot;Some payload&quot;</b>;
Key ID is 64a4dca
$<b> grep '64a4dca' /proc/keys</b>;
064a4dca I--Q---    1 perm 3f010000  1000  1000 user    mykey: 12
</pre><h3>Program source</h3>

<pre>#include &lt;keyutils.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
int
main(int argc, char *argv[])
{
    key_serial_t key;
    if (argc != 4) {
        fprintf(stderr, &quot;Usage: %s type description payload\n&quot;,
                argv[0]);
        exit(EXIT_FAILURE);
    }
    key = add_key(argv[1], argv[2], argv[3], strlen(argv[3]),
                  KEY_SPEC_SESSION_KEYRING);
    if (key == -1) {
        perror(&quot;add_key&quot;);
        exit(EXIT_FAILURE);
    }
    printf(&quot;Key ID is %jx\n&quot;, (uintmax_t) key);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2), <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7), <b><a href="/docs/linux/man/7-keyutils/">keyutils</a></b>(7), <b><a href="/docs/linux/man/7-persistent-keyring/">persistent-keyring</a></b>(7), <b><a href="/docs/linux/man/7-process-keyring/">process-keyring</a></b>(7), <b><a href="/docs/linux/man/7-session-keyring/">session-keyring</a></b>(7), <b><a href="/docs/linux/man/7-thread-keyring/">thread-keyring</a></b>(7), <b><a href="/docs/linux/man/7-user-keyring/">user-keyring</a></b>(7), <b><a href="/docs/linux/man/7-user-session-keyring/">user-session-keyring</a></b>(7)</p>
<p>The kernel source files <i>Documentation/security/keys/core.rst</i> and <i>Documentation/keys/request-key.rst</i>.</p>

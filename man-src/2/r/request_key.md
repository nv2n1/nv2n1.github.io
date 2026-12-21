---

title: "request_key(2)"
name: "request_key"
section: "2"
letter: "r"
url: "/docs/linux/man/2-request_key/"
description: "request_key – request a key from the kernel's key management facility"
---

<p>request_key – request a key from the kernel's key management facility</p> <h2>LIBRARY</h2>
<p>Linux Key Management Utilities (<i>libkeyutils</i>, <i>-lkeyutils</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;keyutils.h&gt;
key_serial_t request_key(const char *type, const char *description,
                         const char *_Nullable callout_info,
                         key_serial_t dest_keyring);</code></pre><h2>DESCRIPTION</h2>
<p><b>request_key</b>() attempts to find a key of the given <i>type</i> with a description (name) that matches the specified <i>description</i>. If such a key could not be found, then the key is optionally created. If the key is found or created, <b>request_key</b>() attaches it to the keyring whose ID is specified in <i>dest_keyring</i> and returns the key's serial number.</p>
<p><b>request_key</b>() first recursively searches for a matching key in all of the keyrings attached to the calling process. The keyrings are searched in the order: thread-specific keyring, process-specific keyring, and then session keyring.</p>
<p>If <b>request_key</b>() is called from a program invoked by <b>request_key</b>() on behalf of some other process to generate a key, then the keyrings of that other process will be searched next, using that other process's user ID, group ID, supplementary group IDs, and security context to determine access.</p>
<p>The search of the keyring tree is breadth-first: the keys in each keyring searched are checked for a match before any child keyrings are recursed into. Only keys for which the caller has <i>search</i> permission be found, and only keyrings for which the caller has <i>search</i> permission may be searched.</p>
<p>If the key is not found and <i>callout</i> is NULL, then the call fails with the error <b>ENOKEY</b>.</p>
<p>If the key is not found and <i>callout</i> is not NULL, then the kernel attempts to invoke a user-space program to instantiate the key. The details are given below.</p>
<p>The <i>dest_keyring</i> serial number may be that of a valid keyring for which the caller has <i>write</i> permission, or it may be one of the following special keyring IDs:</p>
<dl> 
<dt><b>KEY_SPEC_THREAD_KEYRING</b></dt> 
<dd>This specifies the caller's thread-specific keyring (see <b><a href="/docs/linux/man/7-thread-keyring/">thread-keyring</a></b>(7)).</dd> 
<dt><b>KEY_SPEC_PROCESS_KEYRING</b></dt> 
<dd>This specifies the caller's process-specific keyring (see <b><a href="/docs/linux/man/7-process-keyring/">process-keyring</a></b>(7)).</dd> 
<dt><b>KEY_SPEC_SESSION_KEYRING</b></dt> 
<dd>This specifies the caller's session-specific keyring (see <b><a href="/docs/linux/man/7-session-keyring/">session-keyring</a></b>(7)).</dd> 
<dt><b>KEY_SPEC_USER_KEYRING</b></dt> 
<dd>This specifies the caller's UID-specific keyring (see <b><a href="/docs/linux/man/7-user-keyring/">user-keyring</a></b>(7)).</dd> 
<dt><b>KEY_SPEC_USER_SESSION_KEYRING</b></dt> 
<dd>This specifies the caller's UID-session keyring (see <b><a href="/docs/linux/man/7-user-session-keyring/">user-session-keyring</a></b>(7)).</dd>
</dl>
<p>When the <i>dest_keyring</i> is specified as 0 and no key construction has been performed, then no additional linking is done.</p>
<p>Otherwise, if <i>dest_keyring</i> is 0 and a new key is constructed, the new key will be linked to the &quot;default&quot; keyring. More precisely, when the kernel tries to determine to which keyring the newly constructed key should be linked, it tries the following keyrings, beginning with the keyring set via the <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2) <b>KEYCTL_SET_REQKEY_KEYRING</b> operation and continuing in the order shown below until it finds the first keyring that exists:</p>
<dl> 
<dt>•</dt> 
<dd>The requestor keyring (<b>KEY_REQKEY_DEFL_REQUESTOR_KEYRING</b>, since Linux 2.6.29).</dd> 
<dt>•</dt> 
<dd>The thread-specific keyring (<b>KEY_REQKEY_DEFL_THREAD_KEYRING</b>; see <b><a href="/docs/linux/man/7-thread-keyring/">thread-keyring</a></b>(7)).</dd> 
<dt>•</dt> 
<dd>The process-specific keyring (<b>KEY_REQKEY_DEFL_PROCESS_KEYRING</b>; see <b><a href="/docs/linux/man/7-process-keyring/">process-keyring</a></b>(7)).</dd> 
<dt>•</dt> 
<dd>The session-specific keyring (<b>KEY_REQKEY_DEFL_SESSION_KEYRING</b>; see <b><a href="/docs/linux/man/7-session-keyring/">session-keyring</a></b>(7)).</dd> 
<dt>•</dt> 
<dd>The session keyring for the process's user ID (<b>KEY_REQKEY_DEFL_USER_SESSION_KEYRING</b>; see <b><a href="/docs/linux/man/7-user-session-keyring/">user-session-keyring</a></b>(7)). This keyring is expected to always exist.</dd> 
<dt>•</dt> 
<dd>The UID-specific keyring (<b>KEY_REQKEY_DEFL_USER_KEYRING</b>; see <b><a href="/docs/linux/man/7-user-keyring/">user-keyring</a></b>(7)). This keyring is also expected to always exist.</dd>
</dl>
<p>If the <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2) <b>KEYCTL_SET_REQKEY_KEYRING</b> operation specifies <b>KEY_REQKEY_DEFL_DEFAULT</b> (or no <b>KEYCTL_SET_REQKEY_KEYRING</b> operation is performed), then the kernel looks for a keyring starting from the beginning of the list.</p> <h3>Requesting user-space instantiation of a key</h3>
<p>If the kernel cannot find a key matching <i>type</i> and <i>description</i>, and <i>callout</i> is not NULL, then the kernel attempts to invoke a user-space program to instantiate a key with the given <i>type</i> and <i>description</i>. In this case, the following steps are performed:</p>
<dl> 
<dt>(1)</dt> 
<dd>The kernel creates an uninstantiated key, U, with the requested <i>type</i> and <i>description</i>.</dd> 
<dt>(2)</dt> 
<dd>The kernel creates an authorization key, V, that refers to the key U and records the facts that the caller of <b>request_key</b>() is:</dd>
</dl> <dl> 
<dt>(2.1)</dt> 
<dd>the context in which the key U should be instantiated and secured, and</dd> 
<dt>(2.2)</dt> 
<dd>the context from which associated key requests may be satisfied.</dd>
<dd>The authorization key is constructed as follows:</dd></dl> <dl> 
<dt>•</dt> 
<dd>The key type is <i>&quot;.request_key_auth&quot;</i>.</dd> 
<dt>•</dt> 
<dd>The key's UID and GID are the same as the corresponding filesystem IDs of the requesting process.</dd> 
<dt>•</dt> 
<dd>The key grants <i>view</i>, <i>read</i>, and <i>search</i> permissions to the key possessor as well as <i>view</i> permission for the key user.</dd> 
<dt>•</dt> 
<dd>The description (name) of the key is the hexadecimal string representing the ID of the key that is to be instantiated in the requesting program.</dd> 
<dt>•</dt> 
<dd>The payload of the key is taken from the data specified in <i>callout_info</i>.</dd> 
<dt>•</dt> 
<dd>Internally, the kernel also records the PID of the process that called <b>request_key</b>().</dd>
</dl> <dl> 
<dt>(3)</dt> 
<dd>The kernel creates a process that executes a user-space service such as <b><a href="/docs/linux/man/8-request-key/">request-key</a></b>(8) with a new session keyring that contains a link to the authorization key, V.</dd> 
 
<dd>This program is supplied with the following command-line arguments:</dd>
</dl> <dl> 
<dt>[0]</dt> 
<dd>The string <i>&quot;/sbin/request-key&quot;</i>.</dd> 
<dt>[1]</dt> 
<dd>The string <i>&quot;create&quot;</i> (indicating that a key is to be created).</dd> 
<dt>[2]</dt> 
<dd>The ID of the key that is to be instantiated.</dd> 
<dt>[3]</dt> 
<dd>The filesystem UID of the caller of <b>request_key</b>().</dd> 
<dt>[4]</dt> 
<dd>The filesystem GID of the caller of <b>request_key</b>().</dd> 
<dt>[5]</dt> 
<dd>The ID of the thread keyring of the caller of <b>request_key</b>(). This may be zero if that keyring hasn't been created.</dd> 
<dt>[6]</dt> 
<dd>The ID of the process keyring of the caller of <b>request_key</b>(). This may be zero if that keyring hasn't been created.</dd> 
<dt>[7]</dt> 
<dd>The ID of the session keyring of the caller of <b>request_key</b>().</dd>
</dl> <dl> 
 
<dd><i>Note</i>: each of the command-line arguments that is a key ID is encoded in <i>decimal</i> (unlike the key IDs shown in <i>/proc/keys</i>, which are shown as hexadecimal values).</dd> 
<dt>(4)</dt> 
<dd>The program spawned in the previous step:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Assumes the authority to instantiate the key U using the <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2) <b>KEYCTL_ASSUME_AUTHORITY</b> operation (typically via the <b>keyctl_assume_authority</b>(3) function).</dd> 
<dt>•</dt> 
<dd>Obtains the callout data from the payload of the authorization key V (using the <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2) <b>KEYCTL_READ</b> operation (or, more commonly, the <b><a href="/docs/linux/man/3-keyctl_read/">keyctl_read</a></b>(3) function) with a key ID value of <b>KEY_SPEC_REQKEY_AUTH_KEY</b>).</dd> 
<dt>•</dt> 
<dd>Instantiates the key (or execs another program that performs that task), specifying the payload and destination keyring. (The destination keyring that the requestor specified when calling <b>request_key</b>() can be accessed using the special key ID <b>KEY_SPEC_REQUESTOR_KEYRING</b>.) Instantiation is performed using the <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2) <b>KEYCTL_INSTANTIATE</b> operation (or, more commonly, the <b><a href="/docs/linux/man/3-keyctl_instantiate/">keyctl_instantiate</a></b>(3) function). At this point, the <b>request_key</b>() call completes, and the requesting program can continue execution.</dd>
</dl> <p>If these steps are unsuccessful, then an <b>ENOKEY</b> error will be returned to the caller of <b>request_key</b>() and a temporary, negatively instantiated key will be installed in the keyring specified by <i>dest_keyring</i>. This will expire after a few seconds, but will cause subsequent calls to <b>request_key</b>() to fail until it does. The purpose of this negatively instantiated key is to prevent (possibly different) processes making repeated requests (that require expensive <b><a href="/docs/linux/man/8-request-key/">request-key</a></b>(8) upcalls) for a key that can't (at the moment) be positively instantiated.</p>
<p>Once the key has been instantiated, the authorization key (<b>KEY_SPEC_REQKEY_AUTH_KEY</b>) is revoked, and the destination keyring (<b>KEY_SPEC_REQUESTOR_KEYRING</b>) is no longer accessible from the <b><a href="/docs/linux/man/8-request-key/">request-key</a></b>(8) program.</p>
<p>If a key is created, then—regardless of whether it is a valid key or a negatively instantiated key—it will displace any other key with the same type and description from the keyring specified in <i>dest_keyring</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>request_key</b>() returns the serial number of the key it found or caused to be created. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The keyring wasn't available for modification by the user.</dd> 
<dt><b>EDQUOT</b></dt> 
<dd>The key quota for this user would be exceeded by creating this key or linking it to the keyring.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>One of <i>type</i>, <i>description</i>, or <i>callout_info</i> points outside the process's accessible address space.</dd> 
<dt><b>EINTR</b></dt> 
<dd>The request was interrupted by a signal; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The size of the string (including the terminating null byte) specified in <i>type</i> or <i>description</i> exceeded the limit (32 bytes and 4096 bytes respectively).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The size of the string (including the terminating null byte) specified in <i>callout_info</i> exceeded the system page size.</dd> 
<dt><b>EKEYEXPIRED</b></dt> 
<dd>An expired key was found, but no replacement could be obtained.</dd> 
<dt><b>EKEYREJECTED</b></dt> 
<dd>The attempt to generate a new key was rejected.</dd> 
<dt><b>EKEYREVOKED</b></dt> 
<dd>A revoked key was found, but no replacement could be obtained.</dd> 
<dt><b>ENOKEY</b></dt> 
<dd>No matching key was found.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory to create a key.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The <i>type</i> argument started with a period ('.').</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.10.</p>
<p>The ability to instantiate keys upon request was added in Linux 2.6.13.</p> <h2>EXAMPLES</h2>
<p>The program below demonstrates the use of <b>request_key</b>(). The <i>type</i>, <i>description</i>, and <i>callout_info</i> arguments for the system call are taken from the values supplied in the command-line arguments. The call specifies the session keyring as the target keyring.</p>
<p>In order to demonstrate this program, we first create a suitable entry in the file <i>/etc/request-key.conf</i>.</p>

<pre>$<b> sudo sh</b>;
#<b> echo 'create user mtk:* *   /bin/keyctl instantiate %k %c %S' \</b>
<b>          &gt; /etc/request-key.conf</b>;
#<b> exit</b>;
</pre><p>This entry specifies that when a new &quot;user&quot; key with the prefix &quot;mtk:&quot; must be instantiated, that task should be performed via the <b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1) command's <b>instantiate</b> operation. The arguments supplied to the <b>instantiate</b> operation are: the ID of the uninstantiated key (<i>%k</i>); the callout data supplied to the <b>request_key</b>() call (<i>%c</i>); and the session keyring (<i>%S</i>) of the requestor (i.e., the caller of <b>request_key</b>()). See <b>request-key.conf</b>(5) for details of these <i>%</i> specifiers.</p>
<p>Then we run the program and check the contents of <i>/proc/keys</i> to verify that the requested key has been instantiated:</p>

<pre>$<b> ./t_request_key user mtk:key1 &quot;Payload data&quot;</b>;
$<b> grep '2dddaf50' /proc/keys</b>;
2dddaf50 I--Q---  1 perm 3f010000  1000  1000 user  mtk:key1: 12
</pre><p>For another example of the use of this program, see <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2).</p> <h3>Program source</h3>

<pre>/* t_request_key.c */
#include &lt;keyutils.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int
main(int argc, char *argv[])
{
    key_serial_t key;
    if (argc != 4) {
        fprintf(stderr, &quot;Usage: %s type description callout-data\n&quot;,
                argv[0]);
        exit(EXIT_FAILURE);
    }
    key = request_key(argv[1], argv[2], argv[3],
                      KEY_SPEC_SESSION_KEYRING);
    if (key == -1) {
        perror(&quot;request_key&quot;);
        exit(EXIT_FAILURE);
    }
    printf(&quot;Key ID is %jx\n&quot;, (uintmax_t) key);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/2-add_key/">add_key</a></b>(2), <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7), <b><a href="/docs/linux/man/7-keyutils/">keyutils</a></b>(7), <b><a href="/docs/linux/man/7-persistent-keyring/">persistent-keyring</a></b>(7), <b><a href="/docs/linux/man/7-process-keyring/">process-keyring</a></b>(7), <b><a href="/docs/linux/man/7-session-keyring/">session-keyring</a></b>(7), <b><a href="/docs/linux/man/7-thread-keyring/">thread-keyring</a></b>(7), <b><a href="/docs/linux/man/7-user-keyring/">user-keyring</a></b>(7), <b><a href="/docs/linux/man/7-user-session-keyring/">user-session-keyring</a></b>(7), <b><a href="/docs/linux/man/8-request-key/">request-key</a></b>(8)</p>
<p>The kernel source files <i>Documentation/security/keys/core.rst</i> and <i>Documentation/keys/request-key.rst</i>.</p>

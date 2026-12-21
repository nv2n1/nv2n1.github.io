---

title: "keyctl(2)"
name: "keyctl"
section: "2"
letter: "k"
url: "/docs/linux/man/2-keyctl/"
description: "keyctl – manipulate the kernel's key management facility"
---

<p>keyctl – manipulate the kernel's key management facility</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/keyctl.h&gt;  /* Definition of KEY* constants */
#include &lt;sys/syscall.h&gt;   /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(SYS_keyctl, int op, ...);</code></pre><h2>DESCRIPTION</h2>
<p><b>keyctl</b>() allows user-space programs to perform key manipulation.</p>
<p>The operation performed by <b>keyctl</b>() is determined by the value of the <i>op</i> argument. Each of these operations is wrapped by the <i>libkeyutils</i> library (provided by the <i>keyutils</i> package) into individual functions (see <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3)) to permit the compiler to check types.</p>
<p>The permitted values for <i>op</i> are:</p>
<dl> 
<dt><b><a href="/docs/linux/man/2-keyctl_get_keyring_id/">KEYCTL_GET_KEYRING_ID</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-keyctl_join_session_keyring/">KEYCTL_JOIN_SESSION_KEYRING</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-keyctl_update/">KEYCTL_UPDATE</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-keyctl_revoke/">KEYCTL_REVOKE</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-keyctl_chown/">KEYCTL_CHOWN</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-keyctl_setperm/">KEYCTL_SETPERM</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-keyctl_describe/">KEYCTL_DESCRIBE</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-keyctl_clear/">KEYCTL_CLEAR</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-keyctl_link/">KEYCTL_LINK</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-keyctl_unlink/">KEYCTL_UNLINK</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-keyctl_search/">KEYCTL_SEARCH</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-keyctl_read/">KEYCTL_READ</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-keyctl_instantiate/">KEYCTL_INSTANTIATE</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-keyctl_instantiate_iov/">KEYCTL_INSTANTIATE_IOV</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-keyctl_negate/">KEYCTL_NEGATE</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-keyctl_reject/">KEYCTL_REJECT</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-keyctl_set_reqkey_keyring/">KEYCTL_SET_REQKEY_KEYRING</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-keyctl_set_timeout/">KEYCTL_SET_TIMEOUT</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-keyctl_assume_authority/">KEYCTL_ASSUME_AUTHORITY</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-keyctl_get_security/">KEYCTL_GET_SECURITY</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-keyctl_session_to_parent/">KEYCTL_SESSION_TO_PARENT</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-keyctl_invalidate/">KEYCTL_INVALIDATE</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-keyctl_get_persistent/">KEYCTL_GET_PERSISTENT</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-keyctl_dh_compute/">KEYCTL_DH_COMPUTE</a></b>(2const)</dt> 
 
<dt><b><a href="/docs/linux/man/2-keyctl_restrict_keyring/">KEYCTL_RESTRICT_KEYRING</a></b>(2const)</dt> 

</dl> <h2>RETURN VALUE</h2>
<p>For a successful call, the return value depends on the operation.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The requested operation wasn't permitted.</dd> 
<dt><b>EDQUOT</b></dt> 
<dd>The key quota for the caller's user would be exceeded by creating a key or linking it to the keyring.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>size of the string (including the terminating null byte) specified in <i>arg3</i> (the key type) or <i>arg4</i> (the key description) exceeded the limit (32 bytes and 4096 bytes respectively).</dd> 
<dt><b>EKEYEXPIRED</b></dt> 
<dd>An expired key was found or specified.</dd> 
<dt><b>EKEYREJECTED</b></dt> 
<dd>A rejected key was found or specified.</dd> 
<dt><b>EKEYREVOKED</b></dt> 
<dd>A revoked key was found or specified.</dd> 
<dt><b>ENOKEY</b></dt> 
<dd>No matching key was found or an invalid key was specified.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>One of kernel memory allocation routines failed during the execution of the syscall.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>A key of keyring type was expected but the ID of a key with a different type was provided.</dd>
</dl> <h2>VERSIONS</h2>
<p>A wrapper is provided in the <i>libkeyutils</i> library. (The accompanying package provides the <i>&lt;keyutils.h&gt;</i> header file.) However, rather than using this system call directly, you probably want to use the various library functions mentioned in the descriptions of individual operations above.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.10.</p> <h2>EXAMPLES</h2>
<p>The program below provide subset of the functionality of the <b><a href="/docs/linux/man/8-request-key/">request-key</a></b>(8) program provided by the <i>keyutils</i> package. For informational purposes, the program records various information in a log file.</p>
<p>As described in <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2), the <b><a href="/docs/linux/man/8-request-key/">request-key</a></b>(8) program is invoked with command-line arguments that describe a key that is to be instantiated. The example program fetches and logs these arguments. The program assumes authority to instantiate the requested key, and then instantiates that key.</p>
<p>The following shell session demonstrates the use of this program. In the session, we compile the program and then use it to temporarily replace the standard <b><a href="/docs/linux/man/8-request-key/">request-key</a></b>(8) program. (Note that temporarily disabling the standard <b><a href="/docs/linux/man/8-request-key/">request-key</a></b>(8) program may not be safe on some systems.) While our example program is installed, we use the example program shown in <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2) to request a key.</p>

<pre>$<b> cc -o key_instantiate key_instantiate.c -lkeyutils</b>;
$<b> sudo mv /sbin/request-key /sbin/request-key.backup</b>;
$<b> sudo cp key_instantiate /sbin/request-key</b>;
$<b> ./t_request_key user mykey somepayloaddata</b>;
Key ID is 20d035bf
$<b> sudo mv /sbin/request-key.backup /sbin/request-key</b>;
</pre><p>Looking at the log file created by this program, we can see the command-line arguments supplied to our example program:</p>

<pre>$<b> cat /tmp/key_instantiate.log</b>;
Time: Mon Nov  7 13:06:47 2016
Command line arguments:
  argv[0]:            /sbin/request-key
  operation:          create
  key_to_instantiate: 20d035bf
  UID:                1000
  GID:                1000
  thread_keyring:     0
  process_keyring:    0
  session_keyring:    256e6a6
Key description:      user;1000;1000;3f010000;mykey
Auth key payload:     somepayloaddata
Destination keyring:  256e6a6
Auth key description: .request_key_auth;1000;1000;0b010000;20d035bf
</pre><p>The last few lines of the above output show that the example program was able to fetch:</p>
<dl> 
<dt>•</dt> 
<dd>the description of the key to be instantiated, which included the name of the key (<i>mykey</i>);</dd> 
<dt>•</dt> 
<dd>the payload of the authorization key, which consisted of the data (<i>somepayloaddata</i>) passed to <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2);</dd> 
<dt>•</dt> 
<dd>the destination keyring that was specified in the call to <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2); and</dd> 
<dt>•</dt> 
<dd>the description of the authorization key, where we can see that the name of the authorization key matches the ID of the key that is to be instantiated (<i>20d035bf</i>).</dd>
</dl>
<p>The example program in <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2) specified the destination keyring as <b>KEY_SPEC_SESSION_KEYRING</b>. By examining the contents of <i>/proc/keys</i>, we can see that this was translated to the ID of the destination keyring (<i>0256e6a6</i>) shown in the log output above; we can also see the newly created key with the name <i>mykey</i> and ID <i>20d035bf</i>.</p>

<pre>$<b> cat /proc/keys | egrep 'mykey|256e6a6'</b>;
0256e6a6 I--Q---  194 perm 3f030000  1000  1000 keyring  _ses: 3
20d035bf I--Q---    1 perm 3f010000  1000  1000 user     mykey: 16
</pre><h3>Program source</h3>

<pre>/* key_instantiate.c */
#include &lt;errno.h&gt;
#include &lt;keyutils.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;time.h&gt;
#ifndef KEY_SPEC_REQUESTOR_KEYRING
#define KEY_SPEC_REQUESTOR_KEYRING      (-8)
#endif
int
main(int argc, char *argv[])
{
    int           akp_size;       /* Size of auth_key_payload */
    int           auth_key;
    char          dbuf[256];
    char          auth_key_payload[256];
    char          *operation;
    FILE          *fp;
    gid_t         gid;
    uid_t         uid;
    time_t        t;
    key_serial_t  key_to_instantiate, dest_keyring;
    key_serial_t  thread_keyring, process_keyring, session_keyring;
    if (argc != 8) {
        fprintf(stderr, &quot;Usage: %s op key uid gid thread_keyring &quot;
                        &quot;process_keyring session_keyring\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    fp = fopen(&quot;/tmp/key_instantiate.log&quot;, &quot;w&quot;);
    if (fp == NULL)
        exit(EXIT_FAILURE);
    setbuf(fp, NULL);
    t = time(NULL);
    fprintf(fp, &quot;Time: %s\n&quot;, ctime(&amp;t));
    /*
     * The kernel passes a fixed set of arguments to the program
     * that it execs; fetch them.
     */
    operation = argv[1];
    key_to_instantiate = atoi(argv[2]);
    uid = atoi(argv[3]);
    gid = atoi(argv[4]);
    thread_keyring = atoi(argv[5]);
    process_keyring = atoi(argv[6]);
    session_keyring = atoi(argv[7]);
    fprintf(fp, &quot;Command line arguments:\n&quot;);
    fprintf(fp, &quot;  argv[0]:            %s\n&quot;, argv[0]);
    fprintf(fp, &quot;  operation:          %s\n&quot;, operation);
    fprintf(fp, &quot;  key_to_instantiate: %jx\n&quot;,
            (uintmax_t) key_to_instantiate);
    fprintf(fp, &quot;  UID:                %jd\n&quot;, (intmax_t) uid);
    fprintf(fp, &quot;  GID:                %jd\n&quot;, (intmax_t) gid);
    fprintf(fp, &quot;  thread_keyring:     %jx\n&quot;,
            (uintmax_t) thread_keyring);
    fprintf(fp, &quot;  process_keyring:    %jx\n&quot;,
            (uintmax_t) process_keyring);
    fprintf(fp, &quot;  session_keyring:    %jx\n&quot;,
            (uintmax_t) session_keyring);
    fprintf(fp, &quot;\n&quot;);
    /*
     * Assume the authority to instantiate the key named in argv[2].
     */
    if (keyctl(KEYCTL_ASSUME_AUTHORITY, key_to_instantiate) == -1) {
        fprintf(fp, &quot;KEYCTL_ASSUME_AUTHORITY failed: %s\n&quot;,
                strerror(errno));
        exit(EXIT_FAILURE);
    }
    /*
     * Fetch the description of the key that is to be instantiated.
     */
    if (keyctl(KEYCTL_DESCRIBE, key_to_instantiate,
               dbuf, sizeof(dbuf)) == -1) {
        fprintf(fp, &quot;KEYCTL_DESCRIBE failed: %s\n&quot;, strerror(errno));
        exit(EXIT_FAILURE);
    }
    fprintf(fp, &quot;Key description:      %s\n&quot;, dbuf);
    /*
     * Fetch the payload of the authorization key, which is
     * actually the callout data given to request_key().
     */
    akp_size = keyctl(KEYCTL_READ, KEY_SPEC_REQKEY_AUTH_KEY,
                      auth_key_payload, sizeof(auth_key_payload));
    if (akp_size == -1) {
        fprintf(fp, &quot;KEYCTL_READ failed: %s\n&quot;, strerror(errno));
        exit(EXIT_FAILURE);
    }
    auth_key_payload[akp_size] = '\0';
    fprintf(fp, &quot;Auth key payload:     %s\n&quot;, auth_key_payload);
    /*
     * For interest, get the ID of the authorization key and
     * display it.
     */
    auth_key = keyctl(KEYCTL_GET_KEYRING_ID,
                      KEY_SPEC_REQKEY_AUTH_KEY);
    if (auth_key == -1) {
        fprintf(fp, &quot;KEYCTL_GET_KEYRING_ID failed: %s\n&quot;,
                strerror(errno));
        exit(EXIT_FAILURE);
    }
    fprintf(fp, &quot;Auth key ID:          %jx\n&quot;, (uintmax_t) auth_key);
    /*
     * Fetch key ID for the request_key(2) destination keyring.
     */
    dest_keyring = keyctl(KEYCTL_GET_KEYRING_ID,
                          KEY_SPEC_REQUESTOR_KEYRING);
    if (dest_keyring == -1) {
        fprintf(fp, &quot;KEYCTL_GET_KEYRING_ID failed: %s\n&quot;,
                strerror(errno));
        exit(EXIT_FAILURE);
    }
    fprintf(fp, &quot;Destination keyring:  %jx\n&quot;, (uintmax_t) dest_keyring);
    /*
     * Fetch the description of the authorization key.  This
     * allows us to see the key type, UID, GID, permissions,
     * and description (name) of the key.  Among other things,
     * we will see that the name of the key is a hexadecimal
     * string representing the ID of the key to be instantiated.
     */
    if (keyctl(KEYCTL_DESCRIBE, KEY_SPEC_REQKEY_AUTH_KEY,
               dbuf, sizeof(dbuf)) == -1)
    {
        fprintf(fp, &quot;KEYCTL_DESCRIBE failed: %s\n&quot;, strerror(errno));
        exit(EXIT_FAILURE);
    }
    fprintf(fp, &quot;Auth key description: %s\n&quot;, dbuf);
    /*
     * Instantiate the key using the callout data that was supplied
     * in the payload of the authorization key.
     */
    if (keyctl(KEYCTL_INSTANTIATE, key_to_instantiate,
               auth_key_payload, akp_size + 1, dest_keyring) == -1)
    {
        fprintf(fp, &quot;KEYCTL_INSTANTIATE failed: %s\n&quot;,
                strerror(errno));
        exit(EXIT_FAILURE);
    }
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/2-add_key/">add_key</a></b>(2), <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2), <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <b><a href="/docs/linux/man/3-recursive_key_scan/">recursive_key_scan</a></b>(3), <b>recursive_session_key_scan</b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7), <b><a href="/docs/linux/man/7-keyutils/">keyutils</a></b>(7), <b><a href="/docs/linux/man/7-persistent-keyring/">persistent-keyring</a></b>(7), <b><a href="/docs/linux/man/7-process-keyring/">process-keyring</a></b>(7), <b><a href="/docs/linux/man/7-session-keyring/">session-keyring</a></b>(7), <b><a href="/docs/linux/man/7-thread-keyring/">thread-keyring</a></b>(7), <b><a href="/docs/linux/man/7-user-keyring/">user-keyring</a></b>(7), <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7), <b><a href="/docs/linux/man/7-user-session-keyring/">user-session-keyring</a></b>(7), <b><a href="/docs/linux/man/8-request-key/">request-key</a></b>(8)</p>
<p>The kernel source files under <i>Documentation/security/keys/</i>.</p>

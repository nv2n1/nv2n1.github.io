---
title: "xaugetbestauthbyaddr(3)"
name: "xaugetbestauthbyaddr"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xaugetbestauthbyaddr/"
description: "Xau library: XauFileName, XauReadAuth, XauLockAuth, XauUnlockAuth, XauWriteAuth, XauDisposeAuth, XauGetAuthByAddr, XauGetBestAuthByAddr – X authority database routines"
---

<p>Xau library: XauFileName, XauReadAuth, XauLockAuth, XauUnlockAuth, XauWriteAuth, XauDisposeAuth, XauGetAuthByAddr, XauGetBestAuthByAddr – X authority database routines</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;X11/Xauth.h&gt;
typedef struct xauth {
        unsigned short  family;
        unsigned short  address_length;
        char    *address;
        unsigned short  number_length;
        char    *number;
        unsigned short  name_length;
        char    *name;
        unsigned short  data_length;
        char    *data;
} Xauth;
char *XauFileName (void);
Xauth *XauReadAuth (FILE *auth_file);
int XauWriteAuth (FILE *auth_file, Xauth *auth);
Xauth *XauGetAuthByAddr (unsigned short family, unsigned short
address_length, const char *address, unsigned short
number_length, const char *number, unsigned short
name_length, const char *name);
Xauth *XauGetBestAuthByAddr (unsigned short family, unsigned short
address_length, const char *address, unsigned short
number_length, const char *number, int types_length,
char **types, const int *type_lengths);
int XauLockAuth (const char *file_name, int retries, int
timeout, long dead);
int XauUnlockAuth (const char *file_name);
int XauDisposeAuth (Xauth *auth);</code></pre><h2>DESCRIPTION</h2>
<p><b>XauFileName</b> generates the default authorization file name by first checking the XAUTHORITY environment variable if set, else it returns $HOME/.Xauthority. This name is statically allocated and should not be freed.</p>
<p><b>XauReadAuth</b> reads the next entry from <i>auth_file</i>. The entry is <b>not</b> statically allocated and should be freed by calling <i>XauDisposeAuth</i>.</p>
<p><b>XauWriteAuth</b> writes an authorization entry to <i>auth_file</i>. It returns 1 on success, 0 on failure.</p>
<p><b>XauGetAuthByAddr</b> searches for an entry which matches the given network address/display number pair. The entry is <b>not</b> statically allocated and should be freed by calling <i>XauDisposeAuth</i>.</p>
<p><b>XauGetBestAuthByAddr</b> is similar to <b>XauGetAuthByAddr</b>, except that a list of acceptable authentication methods is specified. Xau will choose the file entry which matches the earliest entry in this list (e.g., the most secure authentication method). The <i>types</i> argument is an array of strings, one string for each authentication method. <i>types_length</i> specifies how many elements are in the <i>types</i> array. <i>types_lengths</i> is an array of integers representing the length of each string.</p>
<p><b>XauLockAuth</b> does the work necessary to synchronously update an authorization file. First it makes two file names, one with ``-c'' appended to <i>file_name</i>, the other with ``-l'' appended. If the ``-c'' file already exists and is more than <i>dead</i> seconds old, <i>XauLockAuth</i> removes it and the associated ``-l'' file. To prevent possible synchronization troubles with NFS, a <i>dead</i> value of zero forces the files to be removed. <i>XauLockAuth</i> makes <i>retries</i> attempts to create and link the file names, pausing <i>timeout</i> seconds between each attempt. <i>XauLockAuth</i> returns a collection of values depending on the results:</p>
<dl> 
<dt>LOCK_ERROR</dt> 
<dd>A system error occurred, either a file_name which is too long, or an unexpected failure from a system call. errno may prove useful.</dd> 
<dt>LOCK_TIMEOUT</dt> 
<dd><i>retries</i> attempts failed</dd> 
<dt>LOCK_SUCCESS</dt> 
<dd>The lock succeeded.</dd>
</dl>
<p><b>XauUnlockAuth</b> undoes the work of <i>XauLockAuth</i> by unlinking both the ``-c'' and ``-l'' file names.</p>
<p><b>XauDisposeAuth</b> frees storage allocated to hold an authorization entry.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-xauth/">xauth</a>(1), <a href="/docs/linux/man/1-xdm/">xdm</a>(1)</p> <h2>AUTHOR</h2>
<p>Keith Packard, MIT X Consortium</p>

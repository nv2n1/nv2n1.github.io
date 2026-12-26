---

title: "get_ordered_context_list_with_level(3)"
name: "get_ordered_context_list_with_level"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_ordered_context_list_with_level/"
description: "get_ordered_context_list, get_ordered_context_list_with_level, get_default_context, get_default_context_with_level, get_default_context_with_role, get_default_context_with_rolelevel, query_user_context, manual_user_enter_context, get_default_role – determine SELinux context(s) for user sessions"
---

<p>get_ordered_context_list, get_ordered_context_list_with_level, get_default_context, get_default_context_with_level, get_default_context_with_role, get_default_context_with_rolelevel, query_user_context, manual_user_enter_context, get_default_role - determine SELinux context(s) for user sessions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
  
  #include &lt;selinux/get_context_list.h&gt;
int get_ordered_context_list(const char *user,
    const char *fromcon, char ***list);
int get_ordered_context_list_with_level(const char
    *user, const char *level, const char
    *fromcon, char ***list);
int get_default_context(const char *user, const
    char *fromcon, char **newcon);
int get_default_context_with_level(const char
    *user, const char *level, const char
    *fromcon, char **newcon);
int get_default_context_with_role(const char
    *user, const char *role, const char
    *fromcon, char **newcon);
int get_default_context_with_rolelevel(const char
    *user, const char *role, const char
    *level, const char *fromcon, char
    **newcon);
int query_user_context(char **list, char
    **newcon);
int manual_user_enter_context(const char *user,
    char **newcon);
int get_default_type(const char *role, char
    **type);</code></pre><h2>DESCRIPTION</h2>
<p>This family of functions can be used to obtain either a prioritized list of all reachable security contexts for a given SELinux user or a single default (highest priority) context for a given SELinux user for use by login-like programs. These functions takes a SELinux user identity that must be defined in the SELinux policy as their input, not a Linux username. Most callers should typically first call <b><a href="/docs/linux/man/3-getseuserbyname/">getseuserbyname</a></b>(3) to look up the SELinux user identity and level for a given Linux username and then invoke one of <b>get_ordered_context_list_with_level</b>() or <b>get_default_context_with_level</b>() with the returned SELinux user and level as inputs.</p>
<p><b>get_ordered_context_list</b>() obtains the list of contexts for the specified SELinux <i>user</i> identity that are reachable from the specified <i>fromcon</i> context based on the global <i>/etc/selinux/{SELINUXTYPE}/contexts/default_contexts</i> file and the per-user <i>/etc/selinux/{SELINUXTYPE}/contexts/users/&lt;username&gt;</i> file if it exists. The <i>fromcon</i> parameter may be NULL to indicate that the current context should be used. The function returns the number of contexts in the list, or -1 upon errors. The list must be freed using the <b><a href="/docs/linux/man/3-freeconary/">freeconary</a></b>(3) function.</p>
<p><b>get_ordered_context_list_with_level</b>() invokes the <b>get_ordered_context_list</b>() function and applies the specified level.</p>
<p><b>get_default_context</b>() is the same as <b>get_ordered_context_list</b>() but only returns a single context which has to be freed with <b><a href="/docs/linux/man/3-freecon/">freecon</a></b>(3).</p>
<p><b>get_default_context_with_level</b>() invokes the <b>get_default_context</b>() function and applies the specified level.</p>
<p><b>get_default_context_with_role</b>() is the same as <b>get_default_context</b>() but only returns a context with the specified role, returning -1 if no such context is reachable for the user.</p>
<p><b>get_default_context_with_rolelevel</b>() invokes the <b>get_default_context_with_role</b>() function and applies the specified level.</p>
<p><b>query_user_context</b>() takes a list of contexts, queries the user via stdin/stdout as to which context they want, and returns a new context as selected by the user (which has to be freed with <b><a href="/docs/linux/man/3-freecon/">freecon</a></b>(3)).</p>
<p><b>manual_user_enter_context</b>() allows the user to manually enter a context as a fallback if a list of authorized contexts could not be obtained. Caller must free via <b><a href="/docs/linux/man/3-freecon/">freecon</a></b>(3).</p>
<p><b>get_default_type</b>() Get the default type (domain) for <i>role</i> and set <i>type</i> to refer to it, which has to be freed with free.</p> <h2>RETURN VALUE</h2>
<p><b>get_ordered_context_list</b>() and <b>get_ordered_context_list_with_level</b>() return the number of contexts in the list upon success or -1 upon errors. The other functions return 0 for success or -1 for errors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/3-freeconary/">freeconary</a></b>(3), <b><a href="/docs/linux/man/3-freecon/">freecon</a></b>(3), <b><a href="/docs/linux/man/3-security_compute_av/">security_compute_av</a></b>(3), <b><a href="/docs/linux/man/3-getseuserbyname/">getseuserbyname</a></b>(3)</p>

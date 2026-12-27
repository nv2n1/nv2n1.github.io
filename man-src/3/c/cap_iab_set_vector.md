---
title: "cap_iab_set_vector(3)"
name: "cap_iab_set_vector"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cap_iab_set_vector/"
description: "cap_iab_init, cap_iab_dup, cap_iab_get_proc, cap_iab_get_pid, cap_iab_set_proc, cap_iab_to_text, cap_iab_from_text, cap_iab_get_vector, cap_iab_compare, cap_iab_set_vector, cap_iab_fill, cap_proc_root – inheritable IAB tuple support functions"
---

<p>cap_iab_init, cap_iab_dup, cap_iab_get_proc, cap_iab_get_pid, cap_iab_set_proc, cap_iab_to_text, cap_iab_from_text, cap_iab_get_vector, cap_iab_compare, cap_iab_set_vector, cap_iab_fill, cap_proc_root – inheritable IAB tuple support functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/capability.h&gt;
cap_iab_t cap_iab_init(void);
cap_iab_t cap_iab_dup(cap_iab_t iab);
cap_iab_t cap_iab_get_proc(void);
cap_iab_t cap_iab_get_pid(pid_t pid);
int cap_iab_set_proc(cap_iab_t iab);
char *cap_iab_to_text(cap_iab_t iab);
cap_iab_t cap_iab_from_text(const char *text);
cap_flag_value_t cap_iab_get_vector(cap_iab_t iab, cap_iab_vector_t vec,
    cap_value_t val);
int cap_iab_compare(cap_iab_t a, cap_iab_t b);
int cap_iab_set_vector(cap_iab_t iab, cap_iab_vector_t vec, cap_value_t val,
    cap_flag_value_t enable);
int cap_iab_fill(cap_iab_t iab, cap_iab_vector_t vec,
    cap_t set, cap_flag_t flag);
char *cap_proc_root(const char *root);</code></pre><p>Link with -lcap.</p><h2>DESCRIPTION</h2>
<p>The functions defined in this man page concern the three naively inheritable process capability vectors: Inh, Amb and Bound. This <i>IAB</i> 3-tuple of capability vectors, captured in type <i>cap_iab_t</i> combine to pass capabilities from one process to another through <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) system calls. The convolution rules using the IAB tuple are a fail over set of rules when the executed file has no configured <i>file-capabilities</i>.</p>
<p>There are some constraints enforced by the kernel with respect to the three components of an IAB tuple and the Permitted process capability flag. They are: the Inh vector (<b>CAP_IAB_INH</b>) is entirely equal to the process Inheritable flag at all times; the Amb vector (<b>CAP_IAB_AMB</b>) contains no more capability values than the intersection of the Inh vector and the Permitted flag for the process; and the Bound (or <i>blocked</i>) vector (<b>CAP_IAB_BOUND</b>) is the twos-complement of the process bounding vector.</p>
<p>In some environments, it is considered desirable to <i>naively</i> inherit capabilities. That is pass capabilities, independent of the status of the executed binary, from parent to child through <b>exec*</b> system calls. The surviving capabilities become the Permitted flag for the post-exec process. This method of inheritance differs significantly from the handshake inheritance between a pre-exec* process and a file-capability bestowed executable of the traditional (POSIX.1e) capability mechanism.</p>
<p>The convolution rules for IAB style inheritance are: I'=I; A'=A&amp;I; P'=A&amp;I&amp;P. Where P etc are the pre-exec values and P' etc are the post-exec values.</p>
<p>With an understanding of these convolution rules, we can explain how <b><a href="/docs/linux/man/3-libcap/">libcap</a></b>(3) support for the IAB tuple is managed: the IAB API.</p>
<p><b>cap_iab_init</b>() returns an empty IAB value. That is a <i>mostly-harmless</i> tuple. It will not block any Permitted file capabilities through exec, but it won't bestow any either. The returned <i>cap_iab_t</i> should be freed with <b><a href="/docs/linux/man/3-cap_free/">cap_free</a></b>(3).</p>
<p><b>cap_iab_dup</b>() returns a copy of the specified IAB value. The returned cap_iab_t should be freed with <b><a href="/docs/linux/man/3-cap_free/">cap_free</a></b>(3).</p>
<p><b>cap_iab_get_proc</b>() returns a copy of the IAB value for the current process. The returned cap_iab_t should be freed with <b><a href="/docs/linux/man/3-cap_free/">cap_free</a></b>(3).</p>
<p><b>cap_iab_get_pid</b>() returns a copy of the IAB value for the specified process. The returned cap_iab_t should be freed with <b><a href="/docs/linux/man/3-cap_free/">cap_free</a></b>(3). This function defaults to searching <b>/proc/</b>&lt;PID&gt;<b>/status</b> for the IAB information, but that location can be overridden using the <b>cap_proc_root</b>() function.</p>
<p><b>cap_iab_set_proc</b>() can be used to set the IAB value carried by the current process. Such a setting will fail if the process is insufficiently capable. To raise I bits not present in the P flag, or newly apply B masking, requires <b>CAP_SETPCAP</b> is present in the Permitted flag (the function will temporarily raise it in the Effective flag if needed). In all cases, raised A values must be present in the intersection of Permitted and Inh values.</p>
<p><b>cap_iab_to_text</b>() will convert an IAB tuple to a canonical IAB text representation. The representation is slightly redundant but <b><a href="/docs/linux/man/3-libcap/">libcap</a></b>(3)<b>will</b>try<b>to</b>generate as short a representation as it is able.</p>
<p><b>cap_iab_from_text</b>() generates an IAB tuple from a text string (likely generated by the previous function). The returned IAB tuple should be freed with <b>cap_free</b>().</p>
<p><b>cap_iab_get_vector</b>() can be used to determine the specific capability value of an IAB vector.</p>
<p><b>cap_iab_compare</b>() can be used to compare two cap_iab_t tuples. When the return value is non-zero, the macro <b>CAP_IAB_DIFFERS</b>(<i>status</i>, <i>vector</i>) evaluates to non-zero if the returned status differs in its <i>vector</i> components.</p>
<p><b>cap_iab_set_vector</b>() can be used to set a specific vector value to the enable setting.</p>
<p><b>cap_iab_fill</b>() can be used to wholesale copy a <i>cap_t</i> flag value into the vec vector of the IAB tuple. Copying into Amb (<b>CAP_IAB_AMB</b>) in this way may implicitly raise Inh (<b>CAP_IAB_INH</b>) values in the IAB tuple. Similarly copying into the Inh vector may implicitly lower Amb values that are not present in the resulting Inh vector.</p>
<p><b>cap_proc_root</b>() can be used to determine the current location queried by <b>cap_iab_get_pid</b>(). Returned values should be released with <b><a href="/docs/linux/man/3-cap_free/">cap_free</a></b>(3). If the argument to <b>cap_proc_root</b>() is not <b>NULL</b>, a copy of it will become the replacement for <b>/proc</b>. Note, this function is <i>not</i> thread safe with respect to concurrent calls to <b>cap_iab_get_pid</b>().</p> <h2>ERRORS</h2>
<p>The functions returning <i>cap_iab_t</i> values or allocated memory in the form of a string return NULL on error.</p>
<p>Integer return values are -1 on error and 0 on success.</p>
<p>In the case of error consult <i>errno</i>.</p> <h2>NOTES</h2>
<p>Unlike the traditional <i>cap_t</i> capability set, the IAB tuple, taken together, is incompatible with filesystem capabilities created via tools like <b><a href="/docs/linux/man/8-setcap/">setcap</a></b>(8). That is, the Amb vector of the IAB tuple is rendered moot when an executable with a file capability is executed.</p>
<p>Further, there are libcap <b>cap_mode</b>(3)s that render the Amb vector and its method of process inheritance disabled.</p>
 <h2>HISTORY</h2>
<p>The IAB format for inheritable variants of capabilities was first developed as the configuration syntax for the <i>pam_cap.so</i> Linux-PAM module in libcap-2.29. It was introduced to extend the <i>simple</i> comma separated list of process Inheritable capabilities, that the module could besow on an authenticated process tree, to include enforced limits on the Bounding vector and introduce support for the Amibient vector of capability bits.</p>
<p>While the Inheritable and Bounding vectors were anticipated by the POSIX.1e draft that introduced capabilities, the Ambient vector is a Linux invention, and incompatible with the POSIX.1e file capability model. As such, it was felt that trying to meld together all of the 5 capability vectors into one text representation was not going to work. Instead the <i>pam_cap.so</i> config syntax was generalized into a whole set of libcap functions for bundling together all three naively inheritable capabilities: the IAB tuple. The support for this debuted in libcap-2.33.</p> <h2>REPORTING BUGS</h2>
<p>Please report bugs via:</p>
<dl> 
<dt>https://bugzilla.kernel.org/buglist.cgi?component=libcap&amp;list_id=1090757</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libcap/">libcap</a></b>(3), <b>cap_launch</b>(3), <b><a href="/docs/linux/man/3-cap_init/">cap_init</a></b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7) and <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3).</p>

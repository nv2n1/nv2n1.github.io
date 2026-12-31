---
title: "remctl_set_ccache(3)"
name: "remctl_set_ccache"
section: "3"
letter: "r"
url: "/docs/linux/man/3-remctl_set_ccache/"
description: "remctl_set_ccache – Set credential cache for remctl client connections"
---

<p>remctl_set_ccache – Set credential cache for remctl client connections</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;remctl.h&gt;
int remctl_set_ccache(struct remctl *r, const char *ccache);</code></pre><h2>DESCRIPTION</h2>
<p><b>remctl_set_ccache()</b> tells the the remctl client library to use <i>ccache</i> as the credential cache for authentication to a remctl server. It will affect any subsequent <b>remctl_open()</b> calls on the same struct remctl object (and may have broader effects; see WARNINGS below). <i>ccache</i> is normally a path to a file in the file system that holds Kerberos credentials, but may take other values depending on the underlying Kerberos implementation used by GSS-API.</p>
<p>Calling this function will normally override any KRB5CCNAME environment setting. If the caller wishes to honor that setting, it should either not call this function or check whether that environment variable is set first.</p> <h2>RETURN VALUE</h2>
<p><b>remctl_set_ccache()</b> returns true on success and false on failure. On failure, the caller should call <b>remctl_error()</b> to retrieve the error message.</p>
<p>This function will always return failure if the underlying GSS-API implementation against which the remctl client library was compiled does not support setting the Kerberos credential cache. The caller should be prepared for that. Falling back on setting the KRB5CCNAME environment variable is often a reasonable choice.</p> <h2>EXAMPLES</h2>
<p>Here's an example of attempting to use this function to set a ticket cache location and falling back on setting KRB5CCNAME in the environment if this function is not supported.</p>

<pre>    struct remctl r;
    r = remctl_new();
    if (r != NULL)
        if (!remctl_set_ccache(r, &quot;/tmp/krb5cc_example&quot;))
            putenv(&quot;KRB5CCNAME=/tmp/krb5cc_example&quot;);
</pre>
<p>This assumes that any failure is due to lack of support from the underlying library rather than some other cause.</p> <h2>COMPATIBILITY</h2>
<p>This interface was added in version 3.0, but that version would always change the ticket cache used by all GSS-API calls in the same process. Support for the <b>gss_krb5_import_cred()</b> method of isolating the changed ticket cache to only this remctl client object was added in version 3.5.</p> <h2>WARNINGS</h2>
<p>The effect of this function is only localized to this specific remctl client context if the remctl client library was built against a Kerberos as well as GSS-API library and the GSS-API library supported <b>gss_krb5_import_cred()</b>. Otherwise, it falls back to calling <b>gss_krb5_ccache_name()</b>, which sets the credential cache used by the underlying GSS-API library for every GSS-API operation in the current execution context (process or thread), not just for this remctl object or even just for remctl operations. This function may therefore change global execution state and may affect other GSS-API operations done elsewhere in the same process.</p> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;eagle@eyrie.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2011, 2013-2014 The Board of Trustees of the Leland Stanford Junior University</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved. This file is offered as-is, without any warranty.</p>
<p>SPDX-License-Identifier: FSFAP</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-remctl_new/">remctl_new</a></b>(3), <b><a href="/docs/linux/man/3-remctl_open/">remctl_open</a></b>(3), <b><a href="/docs/linux/man/3-remctl_error/">remctl_error</a></b>(3)</p>
<p>The current version of the remctl library and complete details of the remctl protocol are available from its web page at &lt;https://www.eyrie.org/~eagle/software/remctl/&gt;.</p>

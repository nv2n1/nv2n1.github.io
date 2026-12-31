---
title: "sefcontext_compile(8)"
name: "sefcontext_compile"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sefcontext_compile/"
description: "sefcontext_compile – compile file context regular expression files"
---

<p>sefcontext_compile – compile file context regular expression files</p> <h2>SYNOPSIS</h2>
<pre><code>sefcontext_compile [-o outputfile] [-p policyfile] inputfile</code></pre><h2>DESCRIPTION</h2>
<p><b>sefcontext_compile</b> is used to compile file context regular expressions into <b><a href="/docs/linux/man/3-pcre/">pcre</a></b>(3) format.</p>
<p>The compiled file is used by libselinux file labeling functions.</p>
<p>By default <b>sefcontext_compile</b> writes the compiled pcre file with the <b>.bin</b> suffix appended (e.g. <i>inputfile</i><b>.bin</b>).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b></dt> 
<dd>Specify an <i>outputfile</i> that must be a fully qualified file name as the <b>.bin</b> suffix is not automatically added.</dd> 
<dt><b>-p</b></dt> 
<dd>Specify a binary <i>policyfile</i> that will be used to validate the context entries in the <i>inputfile</i> <br/> If an invalid context is found the pcre formatted file will not be written and an error will be returned.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On error -1 is returned. On success 0 is returned.</p>
 <h2>EXAMPLES</h2>
<p><b>Example 1:</b> <br/> sefcontext_compile /etc/selinux/default/contexts/files/file_contexts</p>
<p>Results in the following file being generated:</p>
<p>/etc/selinux/default/contexts/files/file_contexts.bin</p>
<p><b>Example 2:</b> <br/> sefcontext_compile -o new_fc.bin /etc/selinux/default/contexts/files/file_contexts</p>
<p>Results in the following file being generated in the cwd:</p>
<p>new_fc.bin</p> <h2>AUTHOR</h2>
<p>Dan Walsh, &lt;dwalsh@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/8-semanage/">semanage</a></b>(8),</p>

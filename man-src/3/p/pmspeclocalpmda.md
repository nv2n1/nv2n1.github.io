---
title: "pmSpecLocalPMDA(3)"
name: "pmspeclocalpmda"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmspeclocalpmda/"
description: "pmSpecLocalPMDA – process command-line argument for the table of DSO PMDAs"
---

<p><b>pmSpecLocalPMDA</b> - process command-line argument for the table of DSO PMDAs</p> <h2>C SYNOPSIS</h2>
<p><b>#include &quot;pmapi.h&quot;</b> <br/> #include &quot;libpcp.h&quot;</p>
<p>char *pmSpecLocalPMDA(const char *<i>spec</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>For Performance Co-Pilot (PCP) applications, contexts of type <b>PM_CONTEXT_LOCAL</b> are used by clients that wish to fetch metrics directly from one or more PMDAs on the local host without involving <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1).</p>
<p><b>pmSpecLocalPMDA</b> provides a convenience wrapper to be used by applications that wish to use a command line argument (usually with <b>-K</b>) to control the DSO PMDAs that are available for a <b>PM_CONTEXT_LOCAL</b> context.</p>
<p>The <i>spec</i> argument specifies actions for one or more DSO PMDAs using up to four fields separated by commas (``,''), namely:</p>
<ul> <li>an opcode with one of the values <b>add</b> (add a new entry), <b>del</b> (delete an existing entry) or <b>clear</b> (clear all entries from the table).</li> <li>the PMDA's domain number</li> <li>the path to the PMDA DSO (may be absolute or relative to the $PCP_VAR_DIR/pmdas directory and the DSO suffix is optional), and</li> <li>the name of the PMDA's initialization routine.</li>
</ul>
<p>All fields are required to add a new entry. To delete an entry the opcode is required plus either or both of the domain number and path fields. To clear all entries, only the opcode is required.</p>
<p>If <i>spec</i> is parsed successfully, then the DSO table is updated with the extracted fields.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>pmSpecLocalPMDA</b> will return NULL.</p>
<p>On error or failure, <b>pmSpecLocalPMDA</b> will return a pointer to a static error message.</p> <h2>EXAMPLES</h2>
<p>Some examples of valid <i>spec</i> strings:</p>
<dl> 
<dt>clear</dt> 
<dd>Delete all entries from the DSO table.</dd> 
<dt>add,123,foo/foo_pmda,foo_init</dt> 
<dd>Add the ``foo'' PMDA using domain 123. The PMDA's DSO is most likely in below the directory <b>$PCP_PMDAS_DIR</b> and named <i>foo/foo_pmda.so</i> (for ELF-style platforms) or <i>foo/foo_pmda.dylib</i> (for BSD-style platforms) or <i>foo\foo_pmda.dll</i> (for Windows-style platforms). The initialization routine for the ``foo'' PMDA is <i>foo_init</i>().</dd> 
<dt>del,123</dt> 
<dd>Delete the entry for the DSO with domain 123.</dd> 
<dt>del,,foo/foo_pmda</dt> 
<dd>Delete the entry with a pathname to the DSO that matches <i>foo/foo_pmda</i>.</dd> 
<dt>del,123,foo/foo_pmda</dt> 
<dd>Delete the entry for the DSO with either domain 123 and/or a pathname to the DSO that matches <i>foo/foo_pmda</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3).</p>

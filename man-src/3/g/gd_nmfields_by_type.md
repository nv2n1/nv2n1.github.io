---
title: "gd_nmfields_by_type(3)"
name: "gd_nmfields_by_type"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_nmfields_by_type/"
description: "gd_nentries, gd_nfields, gd_nfields_by_type gd_nmfields, gd_nmfields_by_type, gd_nmvectors, gd_nvectors – count field entries in a Dirfile"
---

<p>gd_nentries, gd_nfields, gd_nfields_by_type gd_nmfields, gd_nmfields_by_type, gd_nmvectors, gd_nvectors – count field entries in a Dirfile</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
unsigned int gd_nentries(DIRFILE *dirfile, const char *parent, unsigned int type, unsigned int flags);
unsigned int gd_nfields(DIRFILE *dirfile);
unsigned int gd_nfields_by_type(DIRFILE *dirfile, gd_entype_t type);
unsigned int gd_nmfields(DIRFILE *dirfile, const char *parent);
unsigned int gd_nmfields_by_type(DIRFILE *dirfile, const char *parent, gd_entype_t type);
unsigned int gd_nmvectors(DIRFILE *dirfile, const char *parent);
unsigned int gd_nvectors(DIRFILE *dirfile);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_nentries</b>() function queries a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> and counts the number of metadata entries satisfying the provided criteria. If <i>parent</i> is non-NULL, metafields under the field specified by <i>parent</i> are considered; otherwise, top-level fields are considered, and metafields ignored.</p>
<p>The <i>type</i> argument should be one of the following symbols indicating an explicit entry type to count:</p>
<dl> 
 
<dd><b>GD_BIT_ENTRY</b>, <b>GD_CARRAY_ENTRY</b>, <b>GD_CONST_ENTRY</b>, <b>GD_DIVIDE_ENTRY</b>, <b>GD_INDEX_ENTRY</b>, <b>GD_INDIR_ENTRY</b>, <b>GD_LINCOM_ENTRY</b>, <b>GD_LINTERP_ENTRY</b>, <b>GD_MPLEX_ENTRY</b>, <b>GD_MULTIPLY_ENTRY</b>, <b>GD_PHASE_ENTRY</b>, <b>GD_POLYNOM_ENTRY</b>, <b>GD_RAW_ENTRY</b>, <b>GD_RECIP_ENTRY</b>, <b>GD_SARRAY_ENTRY</b>, <b>GD_SBIT_ENTRY</b>, <b>GD_SINDIR_ENTRY</b>, <b>GD_STRING_ENTRY</b>, <b>GD_WINDOW_ENTRY</b>.</dd>
</dl>
<p>(<b>GD_INDEX_ENTRY</b> is a special field type for the implicit <i>INDEX</i> field) or else one of the following special symbols:</p>
<dl> 
<dt><b>GD_ALL_ENTRIES (=0)</b></dt> 
<dd>Count entries of all types.</dd> 
<dt><b>GD_ALIAS_ENTRIES</b></dt> 
<dd>Count only aliases. This is the only way to get a count including aliases which do not point to valid field codes.</dd> 
<dt><b>GD_SCALAR_ENTRIES</b></dt> 
<dd>Count only scalar field types (<b>CONST</b>, <b>CARRAY</b>, <b>SARRAY</b>, <b>STRING</b>).</dd> 
<dt><b>GD_VECTOR_ENTRIES</b></dt> 
<dd>Count only numeric-valued vector field types (all field types except <b>SINDIR</b> and the scalar field types listed above).</dd>
</dl>
<p>The <i>flags</i> argument should be zero or more of the following flags, bitwise or'd together:</p>
<dl> 
<dt><b>GD_ENTRIES_HIDDEN</b></dt> 
<dd>Include hidden entries (see <b>gd_hidden</b>(3)) in the count: normally hidden entries are skipped;</dd> 
<dt><b>GD_ENTRIES_NOALIAS</b></dt> 
<dd>Exclude aliases from the count: normally aliases are considered the same as their target (that is: a field with <i>n</i> aliases, plus its canonical name, will be counted <i>n</i>+1 times).  </dd>
</dl>
<p>This function has a subset of the functionality of the <b>gd_match_entries</b>(3) function (q.v.).</p>
 <h3>Special Cases</h3>
<p>The call</p>
<p><b>gd_nfields(</b><i>dirfile</i><b>);</b></p>
<p>is equivalent to</p>
<p><b>gd_nentries(</b><i>dirfile</i><b>, NULL, GD_ALL_ENTRIES, 0);</b></p>
<p>The call</p>
<p><b>gd_nfields_by_type(</b><i>dirfile</i><b>, </b><i>type</i><b>);</b></p>
<p>is equivalent to</p>
<p><b>gd_nentries(</b><i>dirfile</i><b>, NULL, </b><i>type</i><b>, 0);</b></p>
<p>The call</p>
<p><b>gd_nmfields(</b><i>dirfile</i><b>, </b><i>parent</i><b>);</b></p>
<p>is equivalent to</p>
<p><b>gd_nentries(</b><i>dirfile</i><b>, </b><i>parent</i><b>, GD_ALL_ENTRIES, 0);</b></p>
<p>The call</p>
<p><b>gd_nmfields_by_type(</b><i>dirfile</i><b>, </b><i>parent</i><b>, </b><i>type</i><b>);</b></p>
<p>is equivalent to</p>
<p><b>gd_nentries(</b><i>dirfile</i><b>, </b><i>parent</i><b>, </b><i>type</i><b>, 0);</b></p>
<p>The call</p>
<p><b>gd_nmvectors(</b><i>dirfile</i><b>, </b><i>parent</i><b>);</b></p>
<p>is equivalent to</p>
<p><b>gd_nentries(</b><i>dirfile</i><b>, </b><i>parent</i><b>, GD_VECTOR_ENTRIES, 0);</b></p>
<p>The call</p>
<p><b>gd_nvectors(</b><i>dirfile</i><b>);</b></p>
<p>is equivalent to</p>
<p><b>gd_nentries(</b><i>dirfile</i><b>, NULL, GD_VECTOR_ENTRIES, 0);</b></p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, these functions return an unsigned in indicating the number of entries in the database satisfying the supplied criteria.</p>
<p>On error, these functions return zero and store a negative-valued error code in the <b>DIRFILE</b> object which may be retrieved by a subsequent call to <b>gd_error</b>(3). Possible error codes are:</p>
<dl> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The supplied parent field code was not found, or referred to a metafield itself.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_ENTRY</b></dt> 
<dd>The <i>type</i> parameter supplied was not one of the symbols listed above.</dd>
</dl>
<p>A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>get_nfields</b>() function appeared in GetData-0.3.0.</p>
<p>The <b>get_nfields_by_type</b>(), <b>get_nmfields</b>(), <b>get_nmfields_by_type</b>(), <b>get_nmvectors</b>(), and <b>get_nvectors</b>() functions appeared in GetData-0.4.0.</p>
<p>In GetData-0.7.0, these functions were renamed to <b>gd_nfields</b>(), <b>gd_nfields_by_type</b>(), <b>gd_nmfields</b>(), <b>gd_nmfields_by_type</b>(), <b>gd_nmvectors</b>(), and <b>gd_nvectors</b>().</p>
<p>The <b>gd_nentries</b>() function appeared in GetData-0.8.0.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-dirfile/">dirfile</a>(5), <b>gd_open</b>(3), <b>gd_entry_list</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_hidden</b>(3), <b>gd_match_entries</b>(3)</p>

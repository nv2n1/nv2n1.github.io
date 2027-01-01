---
title: "gd_madd(3)"
name: "gd_madd"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_madd/"
description: "gd_add, gd_madd – add a field to a Dirfile"
---

<p>gd_add, gd_madd – add a field to a Dirfile</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_add(DIRFILE *dirfile, const gd_entry_t *entry);
int gd_madd(DIRFILE *dirfile, const gd_entry_t *entry, const char *parent);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_add</b>() function adds the field described by <i>entry</i> to the dirfile specified by <i>dirfile</i>. The <b>gd_madd</b>() function behaves similarly, but adds the field as a metafield under the field indicated by the field code <i>parent</i>.</p>
<p>The form of <i>entry</i> is described in detail on the <b>gd_entry</b>(3) man page. All relevant members of <i>entry</i> for the field type specified must be properly initialised. If <i>entry</i> specifies a <b>CONST</b> or <b>CARRAY</b> field, the field's data will be set to zero. If <i>entry</i> specifies a <b>STRING</b> field, the field data will be set to the empty string.</p>
<p>The only flags in the <i>entry</i><b>-&gt;</b><i>flags</i> member which are honoured are <b>GD_EN_HIDDEN</b>, which should be set or cleared to set the hiddenness of the entry (see <b>gd_hidden</b>(3)), and <b>GD_EN_COMPSCAL</b>, which indicates whether scalar parameters are initialised from the complex valued or purely real member, which both are present (<b>LINCOM</b>, <b>POLYNOM</b>, <b>RECIP</b>).</p>
<p>A metafield may be added either by calling <b>gd_madd</b>() with <i>entry</i><b>-&gt;</b><i>field</i> containing only the metafield's name, or else by calling <b>gd_add</b>() with the fully formed &quot;<i>&lt;parent-field&gt;</i>/<i>&lt;meta-field&gt;</i>&quot; field code in <i>entry</i><b>-&gt;</b><i>field.</i> Regardless of which interface is used, when adding a metafield the value of <i>entry</i><b>-&gt;</b><i>fragment_index</i> is ignored and GetData will add the new metafield to the same format specification fragment in which the parent field is defined. If the specified parent field name is an alias, the canonical name of the field will be substituted.</p>
<p>Fields added with this interface may contain either literal parameters or parameters based on scalar fields. If an element of the <i>entry</i><b>-&gt;</b><i>scalar</i> array defined for the specified field type is non-NULL, this element will be used as the scalar field code, and the corresponding numerical member will be ignored, and need not be initialised. Conversely, if numerical parameters are intended, the corresponding <i>entry</i><b>-&gt;</b><i>scalar</i> elements should be set to NULL. If using an element of a <b>CARRAY</b> field, <i>entry</i><b>-&gt;</b><i>scalar_ind</i> should also be set.</p>
 <h2>RETURN VALUE</h2>
<p>On success, <b>gd_add</b>() and <b>gd_madd</b>() return zero. On error, a negative-valued error code is returned. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ACCMODE</b></dt> 
<dd>The specified dirfile was opened read-only.</dd> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The field name provided in <i>entry</i><b>-&gt;</b><i>field</i> contained invalid characters; or it or an input field did not contain the affected fragment's prefix or suffix. Alternately, the <i>parent</i> field code was not found, or was already a metafield.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_ENTRY</b></dt> 
<dd>There was an error in the specification of the field described by <i>entry</i>, or the caller attempted to add a field of type <b>RAW</b> as a metafield.</dd> 
<dt><b>GD_E_BAD_INDEX</b></dt> 
<dd>The <i>entry</i><b>-&gt;</b><i>fragment_index</i> parameter was out of range.</dd> 
<dt><b>GD_E_BAD_TYPE</b></dt> 
<dd>The <i>entry</i><b>-&gt;</b><i>data_type</i> parameter provided with a <b>RAW</b> entry, or the <i>entry</i><b>-&gt;</b><i>const_type</i> parameter provided with a <b>CONST</b> or <b>CARRAY</b> entry, was invalid.</dd> 
<dt><b>GD_E_DUPLICATE</b></dt> 
<dd>The field name provided in <i>entry</i><b>-&gt;</b><i>field</i> duplicated that of an already existing field.</dd> 
<dt><b>GD_E_INTERNAL_ERROR</b></dt> 
<dd>An internal error occurred in the library while trying to perform the task. This indicates a bug in the library. Please report the incident to the GetData developers.</dd> 
<dt><b>GD_E_IO</b></dt> 
<dd>An I/O error occurred while creating an empty binary file to be associated with a newly added <b>RAW</b> field.</dd> 
<dt><b>GD_E_PROTECTED</b></dt> 
<dd>The metadata of the fragment was protected from change. Or, the creation of a <b>RAW</b> field was attempted and the data of the fragment was protected.</dd> 
<dt><b>GD_E_UNKNOWN_ENCODING</b></dt> 
<dd>The encoding scheme of the indicated format specification fragment is not known to the library. As a result, the library was unable to create an empty binary file to be associated with a newly added <b>RAW</b> field.</dd> 
<dt><b>GD_E_UNSUPPORTED</b></dt> 
<dd>The encoding scheme of the indicated format specification fragment does not support creating an empty binary file to be associated with a newly added <b>RAW</b> field.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The functions <b>dirfile_add</b>() and <b>dirfile_madd</b>() appeared in GetData-0.4.0.</p>
<p>In GetData-0.7.0, the functions were renamed to <b>gd_add</b>() and <b>gd_madd</b>().</p>
<p>In GetData-0.8.0, <b>gd_add</b>() first allowed adding metafields by providing the full (slashed) field name. This was the first version supporting fragment affixes, and in this version, <b>gd_add</b>() would apply the destination fragment's affixes to the supplied <i>entry</i><b>-&gt;</b><i>field</i> name. In GetData-0.8.1, this changed: <b>gd_add</b>() now assumes <i>entry</i><b>-&gt;</b><i>field</i> contains the full field name, including any necessary affixes.</p>
<p>In GetData-0.10.0, the error return from these functions changed from -1 to a negative-valued error code.</p>
<p>See <b>gd_entry</b>(3) for the history of the <b>gd_entry_t</b> structure.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_add_bit</b>(3), <b>gd_add_carray</b>(3), <b>gd_add_const</b>(3), <b>gd_add_divide</b>(3), <b>gd_add_lincom</b>(3), <b>gd_add_linterp</b>(3), <b>gd_add_multiply</b>(3), <b>gd_add_phase</b>(3), <b>gd_add_polynom</b>(3), <b>gd_add_raw</b>(3), <b>gd_add_recip</b>(3), <b>gd_add_sbit</b>(3), <b>gd_add_spec</b>(3), <b>gd_add_string</b>(3), <b>gd_entry</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_madd_bit</b>(3), <b>gd_madd_carray</b>(3), <b>gd_madd_const</b>(3), <b>gd_madd_divide</b>(3), <b>gd_madd_lincom</b>(3), <b>gd_madd_linterp</b>(3), <b>gd_madd_multiply</b>(3), <b>gd_madd_phase</b>(3), <b>gd_madd_polynom</b>(3), <b>gd_madd_recip</b>(3), <b>gd_madd_sbit</b>(3), <b>gd_madd_spec</b>(3), <b>gd_madd_string</b>(3), <b>gd_metaflush</b>(3), <b>gd_open</b>(3), <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)</p>

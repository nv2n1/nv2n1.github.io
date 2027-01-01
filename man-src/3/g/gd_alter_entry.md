---
title: "gd_alter_entry(3)"
name: "gd_alter_entry"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_alter_entry/"
description: "gd_alter_entry – modify the metadata of a Dirfile field"
---

<p>gd_alter_entry – modify the metadata of a Dirfile field</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_alter_entry(DIRFILE *dirfile, const char *field_code, const gd_entry_t *entry, int recode);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_alter_entry</b>() function modifies the field specified by <i>field_code</i> in the dirfile specified by <i>dirfile</i> to correspond to the new parameters specified by <i>entry</i>. In addition to specifying a regular field, <i>field_code</i> may also refer to a metafield by specifying it using its full (slashed) field code. However, <i>field_code</i> should never contain a representation suffix.</p>
<p>The form of <i>entry</i> is described in detail in the <b><a href="/docs/linux/man/3-get_entry/">get_entry</a></b>(3) man page. The <i>entry</i><b>-&gt;</b><i>field</i> and <i>entry</i><b>-&gt;</b><i>fragment_index</i> members are ignored by this function and need not be initialised. All other members appropriate to the field type of <i>field_code</i> should be initialised, except as noted below. To change the fragment index of a field, use <b>gd_move</b>(3). To change the name of a field, use <b>gd_rename</b>(3).</p>
<p>The only flags in the <i>entry</i><b>-&gt;</b><i>flags</i> member which are honoured are <b>GD_EN_HIDDEN</b>, which should be set or cleared to set the hiddenness of the entry (see <b>gd_hidden</b>(3)), and <b>GD_EN_COMPSCAL</b>, which indicates whether scalar parameters are initialised from the complex valued or purely real member, which both are present (<b>LINCOM</b>, <b>POLYNOM</b>, <b>RECIP</b>).</p>
<p>If <i>field_code</i> specifies a <b>RAW</b> field and the <i>recode</i> argument is non-zero, the binary file associated with the field will be converted for changes in data type and samples-per-frame. In this case, the field's I/O pointer will be reset to the beginning-of-frame. If <i>recode</i> is zero, no binary file conversion will take place.</p>
<p>If <i>field_code</i> specifies a <b>LINTERP</b> field and the <i>recode</i> argument is non-zero, the look-up table file will be moved if <i>entry</i><b>-&gt;</b><i>table</i> specifies a different path. If a file with the new pathname already exists, it will be overwritten. If the field specified by <i>field_code</i> is of type other than <b>RAW</b> or <b>LINTERP</b>, the <i>recode</i> argument is ignored.</p>
<p>If <i>field_code</i> specified a <b>LINCOM</b> or <b>POLYNOM</b> field, the value of <i>entry</i><b>-&gt;</b><i>comp_scal</i> indicates whether the purely real scalar lists (<i>entry</i>-&gt;<i>a</i>, or <i>entry</i>-&gt;<i>b</i> and <i>entry</i>-&gt;<i>m</i>) or the complex valued lists (<i>entry</i>-&gt;<i>ca</i>, or <i>entry</i>-&gt;<i>cb</i> and <i>entry</i>-&gt;<i>cm</i>) will be used. The unused counterparts need not be initialised.</p>
<p>The <i>entry</i><b>-&gt;</b><i>field_type</i> member must correspond to the field type of <i>field_code</i>. This interface cannot be used to change the type of a given field. To do so, delete the old field first with <b>gd_delete</b>(3), and then create a new field of the desired type with <b>gd_add</b>(3).</p>
<p>Some entry members have special values which indicate no change should be made to the member. These special values are:</p>
<dl> 
<dt><b>NULL:</b></dt> 
<dd>any of the string members;</dd> 
<dt><b>0:</b></dt> 
<dd><i>spf</i>, <i>n_fields</i>, <i>numbits</i>, <i>cdividend</i>, <i>dividend</i>, or <i>array_len</i>;</dd> 
<dt><b>-1:</b></dt> 
<dd><i>bitnum</i> or <i>period</i>;</dd> 
<dt><b>GD_NULL:</b></dt> 
<dd><i>data_type</i> or <i>const_type</i>;</dd> 
<dt><b>GD_WINDOP_UNK:</b></dt> 
<dd><i>windop</i>.</dd>
</dl>
<p>All <i>entry</i><b>-&gt;</b><i>scalar</i> elements relevant for the given field type must be initialised to one of the following values:</p>
<ul> <li>a pointer to a field code indicating a new scalar field to be used for the corresponding field parameter. If the parameter was previously a literal number, it will be replaced by the specified field code. If the parameter was previously a field code, the new field code will replace the old one. If the field code specifies a <b>CARRAY</b> field, the corresponding <i>entry</i><b>-&gt;</b><i>scalar_ind</i> element should also be set.</li> <li>a pointer to the empty string (&quot;&quot;). In this case, no change is made to the field code for the corresponding field parameter: if one already existed, it is kept, otherwise the corresponding literal numerical parameter is used. If the value of the corresponding numerical <i>entry</i> member is the special value listed above indicating no change, no change is made to the field parameter at all. <b>NB:</b> In this case, GetData also ignores the corresponding <i>entry</i><b>-&gt;</b><i>scalar_ind</i> element, even if it differs from the current value. To change a <i>scalar_ind</i> element without changing the corresponding <i>scalar</i>, set that <i>scalar</i> element to its current value (at which point GetData operates as per the previous bullet).</li> <li>the NULL pointer. If the corresponding field parameter was previously a field code, the field code will be deleted and a literal number used instead. In the special case when a scalar element is NULL and the corresponding numerical <i>entry</i> member contains a special value indicating no change listed above, GetData will de-reference the previous field code value and convert it into a literal number before removing the field code from the entry.</li>
</ul>
<p>If this function is used to increase the length of a <b>CARRAY</b> field, the added elements will be uninitialised. Use <b>gd_put_carray_slice</b>(3) or equivalent to initialise them.</p>
 <h2>RETURN VALUE</h2>
<p>On success, <b>gd_alter_entry</b>() return zero. On error, a negative-valued error code is returned. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ACCMODE</b></dt> 
<dd>The specified dirfile was opened read-only.</dd> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The field specified by <i>field_code</i> was not found or a supplied field code did not contain the appropriate prefix or suffix. This error may also result from attempting to dereference a scalar field code which indicates a non-existent field.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_ENTRY</b></dt> 
<dd>One or more of the parameters specified in <i>entry</i> was invalid.</dd> 
<dt><b>GD_E_BAD_FIELD_TYPE</b></dt> 
<dd>The <i>entry</i><b>-&gt;</b><i>field_type</i> parameter did not correspond to the type of the field specified by <i>field_code</i>, or an attempt was made to modify the immutable <i>INDEX</i> field. This error may also result from attempting to dereference a scalar field code which does not indicate a <b>CONST</b> or <b>CARRAY</b> field.</dd> 
<dt><b>GD_E_BAD_TYPE</b></dt> 
<dd>The <i>entry</i><b>-&gt;</b><i>data_type</i> parameter provided with a <b>RAW</b> entry, or the <i>entry</i><b>-&gt;</b><i>const_type</i> parameter provided with a <b>CONST</b> or <b>CARRAY</b> entry, was invalid.</dd> 
<dt><b>GD_E_IO</b></dt> 
<dd>An I/O error occurred while translating the binary file associated with a modified <b>RAW</b> field, or an I/O error occurred while attempting to rename a <b>LINTERP</b> table file.</dd> 
<dt><b>GD_E_PROTECTED</b></dt> 
<dd>The metadata of the fragment was protected from change. Or, a request to translate the binary file associated with a <b>RAW</b> field was attempted, but the data of the fragment was protected.</dd> 
<dt><b>GD_E_UNKNOWN_ENCODING</b></dt> 
<dd>The encoding scheme of the indicated format specification fragment is not known to the library. As a result, the library was unable to translate the binary file be associated with a modified <b>RAW</b> field.</dd> 
<dt><b>GD_E_UNSUPPORTED</b></dt> 
<dd>The encoding scheme of the indicated format specification fragment does not support translating the binary file associated with a modified <b>RAW</b> field.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The function <b>dirfile_alter_entry</b>() appeared in GetData-0.5.0.</p>
<p>In GetData-0.7.0, this function was renamed to <b>gd_alter_entry</b>().</p>
<p>In GetData-0.8.0, the first version supporting fragment affixes, this function would apply the destination fragment's affixes to the supplied <i>entry</i><b>-&gt;</b><i>field</i> name. In GetData-0.8.1, this changed: <b>gd_alter_entry</b>() now assumes <i>entry</i><b>-&gt;</b><i>field</i> contains the full field name, including any necessary affixes.</p>
<p>In GetData-0.10.0, the error return changed from -1 to a negative-valued error code.</p>
<p>See <b>gd_entry</b>(3) for the history of the <b>gd_entry_t</b> structure.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_alter_bit</b>(3), <b>gd_alter_carray</b>(3), <b>gd_alter_const</b>(3), <b>gd_alter_divide</b>(3), <b>gd_alter_lincom</b>(3), <b>gd_alter_linterp</b>(3), <b>gd_alter_multiply</b>(3), <b>gd_alter_phase</b>(3), <b>gd_alter_polynom</b>(3), <b>gd_alter_raw</b>(3), <b>gd_alter_recip</b>(3), <b>gd_alter_spec</b>(3), <b>gd_delete</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_hidden</b>(3), <b>gd_malter_spec</b>(3), <b>gd_metaflush</b>(3), <b>gd_move</b>(3), <b>gd_open</b>(3), <b>gd_put_carray_slice</b>(3), <b>gd_rename</b>(3), <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)</p>

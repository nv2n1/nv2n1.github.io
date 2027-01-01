---
title: "af_freeattrbuf(3)"
name: "af_freeattrbuf"
section: "3"
letter: "a"
url: "/docs/linux/man/3-af_freeattrbuf/"
description: "af_retattr, af_retnumattr, af_retuserattr, af_rettimeattr, af_setattr, af_allattrs, af_isstdval, af_freeattr, af_freeattrbuf – AtFS attribute handling"
---

<p>af_retattr, af_retnumattr, af_retuserattr, af_rettimeattr, af_setattr, af_allattrs, af_isstdval, af_freeattr, af_freeattrbuf – AtFS attribute handling</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;atfs.h&gt;
char *af_retattr (Af_key *aso, char *attrName)
int af_retnumattr (Af_key *aso, char *attrName)
Af_user af_retuserattr (Af_key *aso, char *attrName)
time_t af_rettimeattr (Af_key *aso, char *attrName)
int af_setattr (Af_key *aso, int mode, char *attrName)
int af_allattrs (Af_key *aso, Af_attrs *attrBuf)
void af_freeattr (char *attrValue);
void af_freeattrbuf (Af_attrs *attrBuf);
int af_isstdval (char *attrValue);</code></pre><h2>DESCRIPTION</h2>
<p><i>af_retattr</i> returns the value of any ASO attribute in string representation. The <i>attrName</i> argument denotes either a standard attribute (according to the list below) or a user defined attribute. Standard attributes are converted to a meaningful string representation if necessary. If the attribute name given to af_retattr contains an equal sign (this may be the case with user defined attributes), only the part before the equal sign will be interpreted as name. If the named attribute is a user defined attribute carrying multiple values, these will be returned in <i>one</i> string, with the values separated by newline ('\n') characters. If the named attribute does not exist, af_retattr returns a null pointer. If the value is empty, an empty string is returned. <b>Note:</b> The result string of af_retattr may reside in static memory which is overwritten on subsequent calls of af_retattr.</p>
<p><i>af_retnumattr</i>, <i>af_retuserattr</i>, and <i>af_rettimeattr</i> return the value of the named attribute as integer, user structure or time value. These functions only apply to standard attributes with a matching type.</p>
<p><i>Af_setattr</i> sets, modifies, or deletes user defined attributes of the ASO identified by <i>aso</i>. The <i>attr</i> parameter is a string of the form: <i>name=value</i>. The name may consist of any characters (even non-printable) but it may not contain Ctrl-A (\001) characters. The first equal sign that appears in the string is interpreted as the delimiter between name and value. If the string does not contain an equal sign, it is interpreted as just an attribute name without value. The <i>mode</i> parameter is one of the following:</p>
<dl> 
<dt>AF_ADD</dt> 
<dd>Attach the given attribute to the identified ASO. If an attribute with the given name already exists, add just the value to the existing attribute. Subsequent calls of af_setattr with the same attribute name construct attributes with multiple (any number) values.</dd> 
<dt>AF_REMOVE</dt> 
<dd>Remove the named attribute. This mode requires only the attribute name to be given as attr parameter. Removal of single values is not supported.</dd> 
<dt>AF_REPLACE</dt> 
<dd>Replace an existing user defined attribute. The replacement fails, if no attribute with the given name exists.</dd>
</dl>
<p><i>af_allattrs</i> returns the complete attribute buffer (<i>attrBuf</i>) of the ASO identified by <i>aso</i> including standard and user defined attributes. The af_retrieve(3) manual page shows the structure of the attribute buffer.</p>
<p><i>af_freeattr</i> and <i>af_freeattrbuf</i> release memory eventually allocated during a af_retattr or af_allattrs call. As the result of af_retattr may reside either in static or dynamic (<a href="/docs/linux/man/3-malloc/">malloc</a>(3)) memory, you should not use <a href="/docs/linux/man/3-free/">free</a>(3) for releasing attribute value memory.</p>
<p><i>af_isstdval</i> returns TRUE if the given <i>attrValue</i> string is the return value of an af_retattr call where the result was written to static rather than allocated memory. Otherwise it returns FALSE.</p> <h2>AtFS STANDARD ATTRIBUTES</h2>
<p>The following is an alphabetically ordered list of all known standard attributes. AF_ATT... are string constants that may be used as <i>attrName</i> argument for any of the function calls described on this manual page. In parenthesis behind each symbolic constant, the type of the attribute is shown.</p>
<dl> 
<dt>AF_ATTAUTHOR (user)</dt> 
<dd>The versions author.</dd> 
<dt>AF_ATTATIME (time)</dt> 
<dd>The date of last access (read or write) to the version contents.</dd> 
<dt>AF_ATTBOUND (string)</dt> 
<dd>The version name in bound version notation (e.g. <i>foo.c[1.2]</i>).</dd> 
<dt>AF_ATTBOUNDPATH (string)</dt> 
<dd>Absolute pathname of the version in bound version notation (e.g. <i>/usr/andy/foo.c[1.2]</i>).</dd> 
<dt>AF_ATTCTIME (time)</dt> 
<dd>The date of last status change. Updated, when an attributes value is changed.</dd> 
<dt>AF_ATTDSIZE (numeric)</dt> 
<dd>The size of the delta if there is any. If the version is not stored as delta, -1 is returned.</dd> 
<dt>AF_ATTGEN (numeric)</dt> 
<dd>The generation number.</dd> 
<dt>AF_ATTHOST (string)</dt> 
<dd>The host from where the version was accessed (this attribute is quite useless, as this is always the current host).</dd> 
<dt>AF_ATTLOCKER (user)</dt> 
<dd>The user who has set a lock on the version (if any).</dd> 
<dt>AF_ATTLTIME (time)</dt> 
<dd>The date of last lock change. This is empty, when there was never a lock set.</dd> 
<dt>AF_ATTMODE (numeric)</dt> 
<dd>The version file type and protection. Same as st_mode in struct stat (see <a href="/docs/linux/man/2-stat/">stat</a>(2)).</dd> 
<dt>AF_ATTMTIME (time)</dt> 
<dd>The date of the last contents modification.</dd> 
<dt>AF_ATTNAME (string)</dt> 
<dd>The AtFS name of the version. This has the filename extension, if there is any, stripped off.</dd> 
<dt>AF_ATTOWNER (user)</dt> 
<dd>The versions owner.</dd> 
<dt>AF_ATTREV (numeric)</dt> 
<dd>The revision number.</dd> 
<dt>AF_ATTSIZE (numeric)</dt> 
<dd>The file size. This may be independent of the real storage size, as most saved versions are stored as deltas (see also AF_ATTDSIZE).</dd> 
<dt>AF_ATTSPATH (string)</dt> 
<dd>The UNIX pathname leading to the version. This may be different when accessing the version from different hosts.</dd> 
<dt>AF_ATTSTATE (numeric)</dt> 
<dd>The version state. States are numbered 0 trough 5 from <i>busy</i> to <i>frozen</i>.</dd> 
<dt>AF_ATTSTIME (time)</dt> 
<dd>The save date. This date is not set for busy versions.</dd> 
<dt>AF_ATTTYPE (string)</dt> 
<dd>The filename extension (the string behind the rightmost period in the versions full name). See af_misc(3) for details.</dd> 
<dt>AF_ATTUNIXNAME (string)</dt> 
<dd>The full UNIX name (without path).</dd> 
<dt>AF_ATTUNIXPATH (string)</dt> 
<dd>The full UNIX path.</dd> 
<dt>AF_ATTVERSION (string)</dt> 
<dd>The complete version number <i>generation.revision</i> .</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-stat/">stat</a>(2), <a href="/docs/linux/man/3-free/">free</a>(3), af_misc(3), af_retrieve(3)</p> <h2>DIAGNOSTICS</h2>
<p>Upon error, -1 or a nil pointer (depending on the return type) is returned and <i>af_errno</i> is set to the corresponding error number.</p> <h2>LIMITS</h2>
<p>Although AtFS promises the storage of an arbitrary number of user defined attributes, the current implementation limits their number to 255. af_setattr sets the corresponding error condition if the limit is reached.</p>

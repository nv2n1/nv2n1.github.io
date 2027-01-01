---
title: "atFreeAttrs(3)"
name: "atfreeattrs"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atfreeattrs/"
description: "atRetAttr, atSetAttr, atAttrName, atAttrValue, atAllAttrs, atFreeAttrs – attribute handling"
---

<p>atRetAttr, atSetAttr, atAttrName, atAttrValue, atAllAttrs, atFreeAttrs – attribute handling</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;atfs.h&gt;
#include &lt;atfstk.h&gt;
char* atRetAttr (Af_key *aso, char *attributeName);
void atFreeAttr (char *attributeValue);
int atSetAttr (Af_key *aso, char *attribute, int mode);
int atSetAttrFile (Af_key *aso, char *filename);
char* atAttrName (char *attribute);
char* atAttrValue (char *attribute);
int atMatchAttr (Af_key *aso, char *attribute);</code></pre><h2>DESCRIPTION</h2>
<p>The AtFS Toolkit Library extends the AtFS attribute handling. It introduces additional standard attribute names and a list of attribute value types.</p>
<p><i>atRetAttr</i> returns a string representation of the value(s) of the <i>aso</i> attribute named <i>attributeName</i>. If the attribute value is preceded by a value special character (see list below), it will be evaluated accordingly. When the evaluation fails, the original attribute value, including value special character, is returned. When the attribute value is empty, an empty string is returned. When the attribute does not exist or on any other error condition, a null pointer is returned.</p>
<p>Attribute citations (like 7.0<i>) in attribute values will</i> <i>always be expanded by atRetAttr. There is no way to disable attribute</i> <i>expansion. If you need the raw, unexpanded attribute value, use</i> <i>af_retattr (manual page af_attrs(3)).</i></p>
<p>The attribute value returned by atRetAttr either resides in static memory (in case of AtFS standard attributes) or in allocated memory. Use <i>atFreeAttr</i> on each attribute value returned by atRetAttr when this not needed any longer. This will recycle allocated memory if possible.</p>
<p><i>atSetAttr</i> sets the attribute <i>attribute</i> for <i>aso</i>. It calls af_setattr (manual page af_attrs(3)) and hence understands the <i>mode</i>s AF_ADD, AF_REMOVE, and AF_REPLACE. Alternatively, the mode argument is ignored, when the equal sign between attribute name and value is preceded by either a plus (+) or a minus (-) sign for adding and deleting attribute values. The value special character <i>at</i> (@) will also be evaluated. atSetAttr opens the file and reads its contents. If either the opening or reading fails, the attribute setting is aborted and returns FALSE. On successful execution, atSetAttr returns TRUE, otherwise FALSE.</p>
<p><i>atSetAttrFile</i> evaluates a file containing attributes. If opens the named file (<i>filename</i>) and interprets each line in the file as attribute argument to atSetAttr.</p>
<p><i>atAttrName</i> fills a static memory buffer with the name of the given <i>attribute</i> and returns a pointer to this buffer. Subsequent calls of atAttrName overwrite previous results.</p>
<p><i>atAttrValue</i> returns a pointer to the value part of <i>attribute</i>.</p>
<p><i>atMatchAttr</i> checks if <i>aso</i> has the given <i>attribute</i>. Result values are TRUE or FALSE. If just an attribute name is given, atMatchAttr returns a positive result if the attribute exists in the asos attribute list or, in the case that it is a standard attribute, if it's value is non null. A full attribute (name and value) must match an attribute in the asos attribute list. The value of the given attribute argument may be a (<a href="/docs/linux/man/1-sh/">sh</a>(1)) pattern.</p> <h2>ATTRIBUTE FORMAT</h2>
<p>Attributes have the general format name=value<i>. Additionally, a</i> <i>plus or minus sign may precede and a value special character may</i> <i>follow the equal sign (&lt;name&gt;[+-]=[^@!*]&lt;value&gt;</i>).</p>
<dl> 
<dt>plus (+)</dt> 
<dd>A plus sign preceding the equal sign indicates, that the value shall be added to existing values (no matter if there are any).</dd> 
<dt>minus (-)</dt> 
<dd>With the minus sign, the value shall be removed from the list of values, if it exists.</dd>
</dl>
<p>The following is the complete list of value special characters recognized by AtFStk.</p>
<dl> 
<dt>circumflex (^)</dt> 
<dd>The value is regarded as a <i>reference</i> to a file or ASO carrying the real attribute value as contents.</dd> 
<dt>at (@)</dt> 
<dd>An attribute value starting with an at (@) is considered to be a file name from where the real attribute value is to be taken. In contrary to the circumflex notation above, this causes the file read only once, when setting the attribute value.</dd> 
<dt>exclam (!)</dt> 
<dd>This introduces <i>execution</i> attributes. The attribute value is regarded as command to be passed to a shell process. On access, the command will be executed and its output will be catched as real attribute value.</dd> 
<dt>asterisk (*)</dt> 
<dd>This denotes a pointer attribute modeling relationships between attributed software objects. When atSetAttr finds an attribute value with an asterisk as first character it interprets the remaining value string as version identifier and tries to bind it using atBindVersion (manual page atbind(3)). On success, the network path (see atNetworkPath(3)) of the identifies ASO will be stored as attribute value together with the leading asterisk. atRetAttr maps pointer attributes to local pathnames using atLocalPath (manual page atnetwork(3)).</dd>
</dl> <h2>STANDARD ATTRIBUTES</h2>
<p>There are a number of <i>standard attributes</i> defined by the AtFS toolkit library and by AtFS (Attribute Filesystem) for each ASO. For a list of the AtFS standard attributes see the af_attrs(3) manual page. This is a list of all standard attribute names defined in AtFStk.</p>
<dl> 
<dt>Header</dt> 
<dd>A compound attribute consisting of a <i>$Header:</i> Label followed by the bound file name (AF_ATTBOUND), the version date (vtime - see below), the versions author and state and a trailing dollar sign ($). Example: <br/> <b>$Header: attrs.c[1.1] Tue Dec 1 17:01:10 1992 andy@cs.tu-berlin.de proposed $</b></dd> 
<dt>Log</dt> 
<dd>The versions modification history from the very beginning. This might be long.</dd> 
<dt>note</dt> 
<dd>The modification note of the version as set by the author.</dd> 
<dt>pred, succ</dt> 
<dd>The physical predecessor/successor version as stored in AtFS. If there is none, the string <i>n/a</i> (not available) is returned.</dd> 
<dt>vtime</dt> 
<dd>The version date. For busy versions, this is the date of last modification, for saved versions, it is the saving date.</dd> 
<dt>xpon, xpoff</dt> 
<dd>Pseudo attribute turning attribute expansion on and off (see above).</dd>
</dl>
<p>Some other names are mapped to the appropriate AtFS standard name:</p>
<pre>
	<i>AtFStk name	AtFS name (constant definition)	AtFStk name	AtFS name (constant definition)</i>

	atime	AF_ATTATIME	revision	AF_ATTREV
	author	AF_ATTAUTHOR	self	AF_ATTBOUND
	ctime	AF_ATTCTIME	selfpath	AF_ATTBOUNDPATH
	dsize	AF_ATTDSIZE	size	AF_ATTSIZE
	generation	AF_ATTGEN	state	AF_ATTSTATE
	host	AF_ATTHOST	stime	AF_ATTSTIME
	lock	AF_ATTLOCKER	syspath	AF_ATTSPATH
	ltime	AF_ATTLTIME	type	AF_ATTTYPE
	mtime	AF_ATTMTIME	unixname	AF_ATTUNIXNAME
	name	AF_ATTNAME	version	AF_ATTVERSION
	owner	AF_ATTOWNER</pre>
<p>atSetAttr may also be used to set standard attributes where possible. Attributes that may be altered are</p>
<pre>
	<i>Attribute</i>	<i>Mapped to AtFS function</i>

	author	af_chauthor (af_protect(3))
	generation, revision, version	af_svnum (af_version(3))
	mode	af_chmod (af_protect(3))
	owner	af_chowner (af_protect(3))
	state	af_sstate (af_version(3))
	note	af_snote (af_note(3))</pre> <h2>RETURN VALUES</h2>
<p>On error, the <i>atError</i> variable is set to a nun null value, and <i>atErrMsg</i> holds a diagnostic message. <i>atRetAttr</i> returns a null pointer on error, or if the desired attribute does not exist. <i>atSetAttr</i> and <i>atSetAttrFile</i> return FALSE on any error condition. <i>atMatchAttr</i> returns FALSE if an error occurred or if the attribute does not match.</p> <h2>SEE ALSO</h2>
<p>af_attrs(3), atbind(3), atnetwork(3)</p>

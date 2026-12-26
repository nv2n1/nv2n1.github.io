---
title: "xtfindfile(3)"
name: "xtfindfile"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtfindfile/"
description: "XtFindFile – search for a file using substitutions in the path list"
---

<p>XtFindFile – search for a file using substitutions in the path list</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>char * XtFindFile(const char *<i>path</i>, Substitution <i>substitutions</i>, Cardinal <i>num_substitutions</i>, XtFilePredicate <i>predicate</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>path</i></dt> 
<dd>Specifies a path of file names, including substitution characters.</dd> 
<dt><i>substitutions</i></dt> 
<dd>Specifies a list of substitutions to make into a path.</dd> 
<dt><i>num_substitutions</i></dt> 
<dd>Specifies the number of substitutions passed in.</dd> 
<dt><i>predicate</i></dt> 
<dd>Specifies a procedure to call to judge a potential file name, or NULL.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <i>path</i> parameter specifies a string that consists of a series of potential file names delimited by colons. Within each name, the percent character specifies a string substitution selected by the following character. The character sequence “%:” specifies an embedded colon that is not a delimiter; the sequence is replaced by a single colon. The character sequence “%%” specifies a percent character that does not introduce a substitution; the sequence is replaced by a single percent character. If a percent character is followed by any other character, <b>XtFindFile</b> looks through the specified <i>substitutions</i> for that character in the <i>match</i> field and if found replaces the percent and match characters with the string in the corresponding <i>substitution</i> field. A <i>substitution</i> field entry of NULL is equivalent to a pointer to an empty string. If the operating system does not interpret multiple embedded name separators in the path (i.e., “/” in POSIX) the same way as a single separator, <b>XtFindFile</b> will collapse multiple separators into a single one after performing all string substitutions. Except for collapsing embedded separators, the contents of the string substitutions are not interpreted by <b>XtFindFile</b> and may therefore contain any operating-system-dependent characters, including additional name separators. Each resulting string is passed to the predicate procedure until a string is found for which the procedure returns <b>True</b>; this string is the return value for <b>XtFindFile</b>. If no string yields a <b>True</b> return from the predicate, <b>XtFindFile</b> returns NULL.</p>
<p>If the <i>predicate</i> parameter is NULL, an internal procedure that checks if the file exists, is readable, and is not a directory will be used.</p>
<p>It is the responsibility of the caller to free the returned string using <b>XtFree</b> when it is no longer needed.</p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>

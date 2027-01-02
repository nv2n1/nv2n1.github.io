---
title: "yodlmanpage(7)"
name: "yodlmanpage"
section: "7"
letter: "y"
url: "/docs/linux/man/7-yodlmanpage/"
description: "yodlmanpage – Yodl’s `manpage’ document type"
---

<p>yodlmanpage – Yodl’s `manpage’ document type</p> <h2>SYNOPSIS</h2>
<p>The manpage document type was specifically implemented to write Unix-style manual pages. Other Yodl document formats, such as article, report and book are documented in the Yodl guide and in the manpage for yodlmacros.</p><h2>DESCRIPTION</h2>
<p>This manual page briefly describes the <b>manpage</b> document type of the <b>Yodl</b> document language. This document type is specific enough that it warrants a separate manpage.</p>
<p><b>Yodl</b> mapage documents can be converted to `groff’ documents (using `yodl2man’), to `html’ documents (using `yodl2html’), or to plain ascii text documents (using `yodl2txt’).</p>
<p><b>manpage</b> documents do not use the `standard’ sectioning commands (e.g., <b>sect</b>() and <b>subsect</b>()), but have specific <b>manpage...</b>() macros. You can however use (and are encouraged to..) other `normal’ macros, such as <b>description</b>(...) or <b>itemization</b>(...) for lists, or <b>bf</b>() for boldface and <b>em</b>() for emphasis. As for fonts, the following is suggested:</p>
<dl> 
<dt>o</dt> 
<dd>Use <b>em</b>(<i>text</i>) when <i>text</i> is a variable, or a placeholder, etc..</dd> 
<dt>o</dt> 
<dd>Use <b>bf</b>(<i>text</i>) when <i>text</i> is literal, such as a command, a filename, a directory. Each <b>manpage</b> document in Yodl must be organized as follows:</dd> 
<dt>o</dt> 
<dd><b>manpage</b>(<i>name</i>) (<i>section</i>) (<i>date</i>) (<i>package</i>) (<i>source</i>): This is the preamble of the document. It states whatever the page describes, the section where it belongs, the release date, the package that it belongs to, and the source of the package. The <i>section</i> number should be (according to the Linux manpage on man): 1 for commands, 2 for system calls, 3 for library calls, 4 for special files, 5 for file formats, 6 for games, 7 for macro packages and conventions, 8 for system management commands, and 9 for other special subjects (e.g., kernel commands).</dd> 
<dt>o</dt> 
<dd><b>manpagename</b>(<i>name</i>) (<i>short description</i>): The <i>name</i> is again whatever is described, the <i>short description</i> is what e.g., the <b>whatis</b> database uses for descriptions.</dd> 
<dt>o</dt> 
<dd><b>manpagesynopsis</b>(): a very short `usage’ information or similar. Keep this section short, e.g., a line with all program options is acceptable but without descriptions (these come later).</dd> 
<dt>o</dt> 
<dd><b>manpagedescription</b>(): the purpose of the program and such. This is also the place to document the workings.</dd> 
<dt>o</dt> 
<dd><b>manpageoptions</b>(): This is the place to document e.g. the flags that are stated in the <b>manpagesynopsis</b>(). This section is optional, but when present, must appear at this place.</dd> 
<dt>o</dt> 
<dd><b>manpagefiles</b>(): relevant files are described in this section.</dd> 
<dt>o</dt> 
<dd><b>manpageseealso</b>(): this section lists related manual pages.</dd> 
<dt>o</dt> 
<dd><b>manpagediagnostics</b>(): Error conditions, error messages, etc..</dd> 
<dt>o</dt> 
<dd><b>manpagebugs</b>(): This is where known bugs are described. This section is optional.</dd> 
<dt>o</dt> 
<dd><b>manpageauthor</b>(): stating the author and/or the maintainer.</dd> 
<dt>o</dt> 
<dd><b>manpagesection</b>(<i>NAME</i>): This macro starts a generic, non-required section. E.g., you might want a <b>manpagesection</b><b>(EXAMPLES)</b> in your document. As a typographic suggestion, use upper case for the <b>NAME</b> argument for consistency reasons.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>yodl</b>(1), <b>yodlbuiltins</b>(7), <b>yodlconverters</b>(1), <b>yodlletter</b>(7), <b>yodlmacros</b>(7), <b>yodlpost</b>(1), <b>yodlstriproff</b>(1), <b>yodltables</b>(7), <b>yodlverbinsert</b>(1).</p> <h2>BUGS</h2>
<p>-</p> <h2>AUTHOR</h2>
<p>Frank B. Brokken (f.b.brokken@rug.nl),</p>

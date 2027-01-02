---
title: "getudprefix(3)"
name: "getudprefix"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getudprefix/"
description: "getudprefix – return installation prefix of Unidata software"
---

<p>getudprefix – return installation prefix of Unidata software</p> <h2>SYNOPSIS</h2>
<pre><code>const char *getudprefix(void);</code></pre><h2>DESCRIPTION</h2>
<p>This function returns the pathname of the directory off of which most Unidata-supported software is installed. Thus, it may be used during program execution to help form needed pathnames. For example:</p>
 <pre>#include &lt;string.h&gt;
extern const char		*getudprefix(void);
char		pathbuf[256];
...
	(void)strcat(strcpy(pathbuf, getudprefix()), 
		&quot;/etc/udunits.dat&quot;);</pre> <p>The function returns the value of the environment variable <b>UDPREFIX</b>, if it exists; otherwise, the value of the environment variable <b>UDHOME</b> is returned, if it exists; otherwise, the home directory of the user database entry returned by `<b>getuduser()' is used, if it exists; otherwise, the empty string</b> <b>(</b><b>&quot;&quot;</b><b>) is returned.</b></p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>UDPREFIX</dt> 
<dd>Contains the pathname of the root of the installed, Unidata software.</dd> 
<dt>UDHOME</dt> 
<dd>Contains the pathname of the home directory of the Unidata user.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>getuduser</b>(3).</p>

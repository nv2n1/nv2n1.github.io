---
title: "gnu::format(3)"
name: "gnu-format"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnu-format/"
description: "gnu::format – specify the style of format string"
---

<p>gnu::format – specify the style of format string</p> <h2>SYNOPSIS</h2>
<pre><code>[[gnu::format(style, fmt-idx, first-idx)]]</code></pre><h2>DESCRIPTION</h2>
<p>This attribute can be applied to a function. It specifies that a function parameter is a format string, and specifies the style of the format string. This allows checking the syntax of the format string, as well as the types of the variadic arguments. The <i>style</i> can be one of the following.</p>
<dl> 
<dt><b>printf</b></dt> 
 
<dt><b>scanf</b></dt> 
 
<dt><b>strftime</b></dt> 
 
<dt><b>strfmon</b></dt> 

</dl>
<p><i>fmt-idx</i> is a 1-based index that specifies the position of the format string within the parameter list.</p>
<p><i>first-idx</i> is a 1-based index that specifies the position of the first argument that corresponds to the format string. If the first argument is part of a <i>va_list</i> argument, it should be specified as <b>0</b>.</p> <h2>VERSIONS</h2> <h3>GNU syntax</h3>
<dl> 
<dt><b>__attribute__((format(</b><i>style</i><b>, </b><i>fmt-idx</i><b>, </b><i>first-idx</i><b>)))</b></dt> 

</dl> <h3>Styles</h3>
<p>On some targets, other styles are additionally supported.</p>
<dl> 
<dt>MinGW</dt> 
 
<dt>Microsoft Windows</dt> 

</dl> <dl> 
<dt><b>ms_printf</b></dt> 
 
<dt><b>ms_scanf</b></dt> 
 
<dt><b>ms_strftime</b></dt> 

</dl>
<p>These correspond to the formats supported by the <i>msvcrt.dll</i> library.</p>
<p>GCC-only.</p> <dl> 
<dt>Solaris</dt> 

</dl> <dl> 
<dt><b>cmn_err</b></dt> 

</dl> <dl> 
<dt>Darwin</dt> 

</dl> <dl> 
<dt><b>CFString</b></dt> 

</dl> <dl> 
<dt>OpenBSD</dt> 

</dl> <dl> 
<dt><b>kprintf</b></dt> 
 
<dt><b>syslog</b></dt> 
 
<dt><b>syslog</b></dt> 
<dd>Clang-only.</dd>
</dl> <dl> 
<dt>FreeBSD</dt> 

</dl> <dl> 
<dt>freebsd_kprintf</dt> 
<dd>Clang-only.</dd>
</dl> <p>In some languages, other styles are additionally supported.</p>
<dl> 
<dt>Objective-C</dt> 

</dl> <dl> 
<dt><b>NSString</b></dt> 

</dl> <h3>Non-variadic functions</h3>
<p>Clang accepts the attribute on non-variadic functions as an extension.</p> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p>gcc, g++, clang 2.8, clang++ 2.8.</p> <h2>EXAMPLES</h2><pre>[[gnu::format(printf, 3, 0)]]
int
vstprintf(int size;
    char buf[restrict size], int size,
    const char *restrict fmt, va_list args)
{
	int len;
	if (size == 0) {
		errno = EOVERFLOW;
		return -1;
	}
	len = vsnprintf(buf, size, fmt, args);
	if (len &gt;= size) {
		errno = E2BIG;
		return -1;
	}
	return len;
}
[[gnu::format(printf, 3, 4)]]
int
stprintf(int size;
    char buf[restrict size], int size,
    const char *restrict fmt, ...)
{
	int len;
	va_list args;
	va_start(args, fmt);
	len = vstprintf(buf, size, fmt, args);
	va_end(args);
	return len;
}
</pre>

---
title: "sysconf(3)"
name: "sysconf"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sysconf/"
description: "sysconf – get configuration information at run time"
---

<p>sysconf – get configuration information at run time</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
long sysconf(int name);</code></pre><h2>DESCRIPTION</h2>
<p>POSIX allows an application to test at compile or run time whether certain options are supported, or what the value is of certain configurable constants or limits.</p>
<p>At compile time this is done by including <i>&lt;unistd.h&gt;</i> and/or <i>&lt;limits.h&gt;</i> and testing the value of certain macros.</p>
<p>At run time, one can ask for numerical values using the present function <b>sysconf</b>(). One can ask for numerical values that may depend on the filesystem in which a file resides using <b><a href="/docs/linux/man/3-fpathconf/">fpathconf</a></b>(3) and <b><a href="/docs/linux/man/3-pathconf/">pathconf</a></b>(3). One can ask for string values using <b>confstr</b>(3).</p>
<p>The values obtained from these functions are system configuration constants. They do not change during the lifetime of a process.</p>
<p>For options, typically, there is a constant <b>_POSIX_FOO</b> that may be defined in <i>&lt;unistd.h&gt;</i>. If it is undefined, one should ask at run time. If it is defined to -1, then the option is not supported. If it is defined to 0, then relevant functions and headers exist, but one has to ask at run time what degree of support is available. If it is defined to a value other than -1 or 0, then the option is supported. Usually the value (such as 200112L) indicates the year and month of the POSIX revision describing the option. glibc uses the value 1 to indicate support as long as the POSIX revision has not been published yet. The <b>sysconf</b>() argument will be <b>_SC_FOO</b>. For a list of options, see <b><a href="/docs/linux/man/7-posixoptions/">posixoptions</a></b>(7).</p>
<p>For variables or limits, typically, there is a constant <b>_FOO</b>, maybe defined in <i>&lt;limits.h&gt;</i>, or <b>_POSIX_FOO</b>, maybe defined in <i>&lt;unistd.h&gt;</i>. The constant will not be defined if the limit is unspecified. If the constant is defined, it gives a guaranteed value, and a greater value might actually be supported. If an application wants to take advantage of values which may change between systems, a call to <b>sysconf</b>() can be made. The <b>sysconf</b>() argument will be <b>_SC_FOO</b>.</p> <h3>POSIX.1 variables</h3>
<p>We give the name of the variable, the name of the <b>sysconf</b>() argument used to inquire about its value, and a short description.</p>
<p>First, the POSIX.1 compatible values.</p>
<dl> 
<dt><b>ARG_MAX</b> - <b>_SC_ARG_MAX</b></dt> 
<dd>The maximum length of the arguments to the <b><a href="/docs/linux/man/3-exec/">exec</a></b>(3) family of functions. Must not be less than <b>_POSIX_ARG_MAX</b> (4096).</dd> 
<dt><b>CHILD_MAX</b> - <b>_SC_CHILD_MAX</b></dt> 
<dd>The maximum number of simultaneous processes per user ID. Must not be less than <b>_POSIX_CHILD_MAX</b> (25).</dd> 
<dt><b>HOST_NAME_MAX</b> - <b>_SC_HOST_NAME_MAX</b></dt> 
<dd>Maximum length of a hostname, not including the terminating null byte, as returned by <b><a href="/docs/linux/man/2-gethostname/">gethostname</a></b>(2). Must not be less than <b>_POSIX_HOST_NAME_MAX</b> (255).</dd> 
<dt><b>LOGIN_NAME_MAX</b> - <b>_SC_LOGIN_NAME_MAX</b></dt> 
<dd>Maximum length of a login name, including the terminating null byte. Must not be less than <b>_POSIX_LOGIN_NAME_MAX</b> (9).</dd> 
<dt><b>NGROUPS_MAX</b> - <b>_SC_NGROUPS_MAX</b></dt> 
<dd>Maximum number of supplementary group IDs.</dd> 
<dt><b></b>clock ticks - <b>_SC_CLK_TCK</b></dt> 
<dd>The number of clock ticks per second. The corresponding variable is obsolete. It was of course called <b>CLK_TCK</b>. (Note: the macro <b>CLOCKS_PER_SEC</b> does not give information: it must equal 1000000.)</dd> 
<dt><b>OPEN_MAX</b> - <b>_SC_OPEN_MAX</b></dt> 
<dd>The maximum number of files that a process can have open at any time. Must not be less than <b>_POSIX_OPEN_MAX</b> (20).</dd> 
<dt><b>PAGESIZE</b> - <b>_SC_PAGESIZE</b></dt> 
<dd>Size of a page in bytes. Must not be less than 1.</dd> 
<dt><b>PAGE_SIZE</b> - <b>_SC_PAGE_SIZE</b></dt> 
<dd>A synonym for <b>PAGESIZE</b>/<b>_SC_PAGESIZE</b>. (Both <b>PAGESIZE</b> and <b>PAGE_SIZE</b> are specified in POSIX.)</dd> 
<dt><b>RE_DUP_MAX</b> - <b>_SC_RE_DUP_MAX</b></dt> 
<dd>The number of repeated occurrences of a BRE permitted by <b><a href="/docs/linux/man/3-regexec/">regexec</a></b>(3) and <b><a href="/docs/linux/man/3-regcomp/">regcomp</a></b>(3). Must not be less than <b>_POSIX2_RE_DUP_MAX</b> (255).</dd> 
<dt><b>STREAM_MAX</b> - <b>_SC_STREAM_MAX</b></dt> 
<dd>The maximum number of streams that a process can have open at any time. If defined, it has the same value as the standard C macro <b>FOPEN_MAX</b>. Must not be less than <b>_POSIX_STREAM_MAX</b> (8).</dd> 
<dt><b>SYMLOOP_MAX</b> - <b>_SC_SYMLOOP_MAX</b></dt> 
<dd>The maximum number of symbolic links seen in a pathname before resolution returns <b>ELOOP</b>. Must not be less than <b>_POSIX_SYMLOOP_MAX</b> (8).</dd> 
<dt><b>TTY_NAME_MAX</b> - <b>_SC_TTY_NAME_MAX</b></dt> 
<dd>The maximum length of terminal device name, including the terminating null byte. Must not be less than <b>_POSIX_TTY_NAME_MAX</b> (9).</dd> 
<dt><b>TZNAME_MAX</b> - <b>_SC_TZNAME_MAX</b></dt> 
<dd>The maximum number of bytes in a timezone name. Must not be less than <b>_POSIX_TZNAME_MAX</b> (6).</dd> 
<dt><b>_POSIX_VERSION</b> - <b>_SC_VERSION</b></dt> 
<dd>indicates the year and month the POSIX.1 standard was approved in the format <b>YYYYMML</b>; the value <b>199009L</b> indicates the Sept. 1990 revision.</dd>
</dl> <h3>POSIX.2 variables</h3>
<p>Next, the POSIX.2 values, giving limits for utilities.</p>
<dl> 
<dt><b>BC_BASE_MAX</b> - <b>_SC_BC_BASE_MAX</b></dt> 
<dd>indicates the maximum <i>obase</i> value accepted by the <b><a href="/docs/linux/man/1-bc/">bc</a></b>(1) utility.</dd> 
<dt><b>BC_DIM_MAX</b> - <b>_SC_BC_DIM_MAX</b></dt> 
<dd>indicates the maximum value of elements permitted in an array by <b><a href="/docs/linux/man/1-bc/">bc</a></b>(1).</dd> 
<dt><b>BC_SCALE_MAX</b> - <b>_SC_BC_SCALE_MAX</b></dt> 
<dd>indicates the maximum <i>scale</i> value allowed by <b><a href="/docs/linux/man/1-bc/">bc</a></b>(1).</dd> 
<dt><b>BC_STRING_MAX</b> - <b>_SC_BC_STRING_MAX</b></dt> 
<dd>indicates the maximum length of a string accepted by <b><a href="/docs/linux/man/1-bc/">bc</a></b>(1).</dd> 
<dt><b>COLL_WEIGHTS_MAX</b> - <b>_SC_COLL_WEIGHTS_MAX</b></dt> 
<dd>indicates the maximum numbers of weights that can be assigned to an entry of the <b>LC_COLLATE order</b> keyword in the locale definition file.</dd> 
<dt><b>EXPR_NEST_MAX</b> - <b>_SC_EXPR_NEST_MAX</b></dt> 
<dd>is the maximum number of expressions which can be nested within parentheses by <b><a href="/docs/linux/man/1-expr/">expr</a></b>(1).</dd> 
<dt><b>LINE_MAX</b> - <b>_SC_LINE_MAX</b></dt> 
<dd>The maximum length of a utility's input line, either from standard input or from a file. This includes space for a trailing newline.</dd> 
<dt><b>RE_DUP_MAX</b> - <b>_SC_RE_DUP_MAX</b></dt> 
<dd>The maximum number of repeated occurrences of a regular expression when the interval notation <b>\{m,n\}</b> is used.</dd> 
<dt><b>POSIX2_VERSION</b> - <b>_SC_2_VERSION</b></dt> 
<dd>indicates the version of the POSIX.2 standard in the format of YYYYMML.</dd> 
<dt><b>POSIX2_C_DEV</b> - <b>_SC_2_C_DEV</b></dt> 
<dd>indicates whether the POSIX.2 C language development facilities are supported.</dd> 
<dt><b>POSIX2_FORT_DEV</b> - <b>_SC_2_FORT_DEV</b></dt> 
<dd>indicates whether the POSIX.2 FORTRAN development utilities are supported.</dd> 
<dt><b>POSIX2_FORT_RUN</b> - <b>_SC_2_FORT_RUN</b></dt> 
<dd>indicates whether the POSIX.2 FORTRAN run-time utilities are supported.</dd> 
<dt><b>_POSIX2_LOCALEDEF</b> - <b>_SC_2_LOCALEDEF</b></dt> 
<dd>indicates whether the POSIX.2 creation of locales via <b><a href="/docs/linux/man/1-localedef/">localedef</a></b>(1) is supported.</dd> 
<dt><b>POSIX2_SW_DEV</b> - <b>_SC_2_SW_DEV</b></dt> 
<dd>indicates whether the POSIX.2 software development utilities option is supported.</dd>
</dl>
<p>These values also exist, but may not be standard.</p>
<dl> 
<dt><b></b> - <b>_SC_PHYS_PAGES</b></dt> 
<dd>The number of pages of physical memory. Note that it is possible for the product of this value and the value of <b>_SC_PAGESIZE</b> to overflow.</dd> 
<dt><b></b> - <b>_SC_AVPHYS_PAGES</b></dt> 
<dd>The number of currently available pages of physical memory.</dd> 
<dt><b></b> - <b>_SC_NPROCESSORS_CONF</b></dt> 
<dd>The number of processors configured. See also <b><a href="/docs/linux/man/3-get_nprocs_conf/">get_nprocs_conf</a></b>(3).</dd> 
<dt><b></b> - <b>_SC_NPROCESSORS_ONLN</b></dt> 
<dd>The number of processors currently online (available). See also <b><a href="/docs/linux/man/3-get_nprocs_conf/">get_nprocs_conf</a></b>(3).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The return value of <b>sysconf</b>() is one of the following:</p>
<dl> 
<dt>•</dt> 
<dd>On error, -1 is returned and <i>errno</i> is set to indicate the error (for example, <b>EINVAL</b>, indicating that <i>name</i> is invalid).</dd> 
<dt>•</dt> 
<dd>If <i>name</i> corresponds to a maximum or minimum limit, and that limit is indeterminate, -1 is returned and <i>errno</i> is not changed. (To distinguish an indeterminate limit from an error, set <i>errno</i> to zero before the call, and then check whether <i>errno</i> is nonzero when -1 is returned.)</dd> 
<dt>•</dt> 
<dd>If <i>name</i> corresponds to an option, a positive value is returned if the option is supported, and -1 is returned if the option is not supported.</dd> 
<dt>•</dt> 
<dd>Otherwise, the current value of the option or limit is returned. This value will not be more restrictive than the corresponding value that was described to the application in <i>&lt;unistd.h&gt;</i> or <i>&lt;limits.h&gt;</i> when the application was compiled.</dd>
</dl> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>name</i> is invalid.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>sysconf ()</td> <td>Thread safety</td> <td>MT-Safe env</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>BUGS</h2>
<p>It is difficult to use <b>ARG_MAX</b> because it is not specified how much of the argument space for <b><a href="/docs/linux/man/3-exec/">exec</a></b>(3) is consumed by the user's environment variables.</p>
<p>Some returned values may be huge; they are not suitable for allocating memory.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-bc/">bc</a></b>(1), <b><a href="/docs/linux/man/1-expr/">expr</a></b>(1), <b><a href="/docs/linux/man/1-getconf/">getconf</a></b>(1), <b><a href="/docs/linux/man/1-locale/">locale</a></b>(1), <b>confstr</b>(3), <b><a href="/docs/linux/man/3-fpathconf/">fpathconf</a></b>(3), <b><a href="/docs/linux/man/3-pathconf/">pathconf</a></b>(3), <b><a href="/docs/linux/man/7-posixoptions/">posixoptions</a></b>(7)</p>

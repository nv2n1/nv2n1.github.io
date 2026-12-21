---
title: "environ(7)"
name: "environ"
section: "7"
letter: "e"
url: "/docs/linux/man/7-environ/"
description: "environ – user environment"
---

<p>environ – user environment</p> <h2>SYNOPSIS</h2>
<pre><code>extern char **environ;</code></pre><h2>DESCRIPTION</h2>
<p>The variable <i>environ</i> points to an array of pointers to strings called the &quot;environment&quot;. The last pointer in this array has the value NULL. This array of strings is made available to the process by the <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) call when a new program is started. When a child process is created via <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), it inherits a <i>copy</i> of its parent's environment.</p>
<p>By convention, the strings in <i>environ</i> have the form &quot;<i>name<b>=</b>value</i>&quot;. The name is case-sensitive and may not contain the character &quot;<b>=</b>&quot;. The value can be anything that can be represented as a string. The name and the value may not contain an embedded null byte ('\0'), since this is assumed to terminate the string.</p>
<p>Environment variables may be placed in the shell's environment by the <i>export</i> command in <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1), or by the <i>setenv</i> command if you use <b><a href="/docs/linux/man/1-csh/">csh</a></b>(1).</p>
<p>The initial environment of the shell is populated in various ways, such as definitions from <i>/etc/environment</i> that are processed by <b><a href="/docs/linux/man/8-pam_env/">pam_env</a></b>(8) for all users at login time (on systems that employ <b><a href="/docs/linux/man/8-pam/">pam</a></b>(8)). In addition, various shell initialization scripts, such as the system-wide <i>/etc/profile</i> script and per-user initialization scripts may include commands that add variables to the shell's environment; see the manual page of your preferred shell for details.</p>
<p>Bourne-style shells support the syntax</p>

<pre>NAME=value command
</pre><p>to create an environment variable definition only in the scope of the process that executes <i>command</i>. Multiple variable definitions, separated by white space, may precede <i>command</i>.</p>
<p>Arguments may also be placed in the environment at the point of an <b><a href="/docs/linux/man/3-exec/">exec</a></b>(3). A C program can manipulate its environment using the functions <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), <b><a href="/docs/linux/man/3-putenv/">putenv</a></b>(3), <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3), and <b><a href="/docs/linux/man/3-unsetenv/">unsetenv</a></b>(3).</p>
<p>What follows is a list of environment variables typically seen on a system. This list is incomplete and includes only common variables seen by average users in their day-to-day routine. Environment variables specific to a particular program or library function are documented in the ENVIRONMENT section of the appropriate manual page.</p>
<dl> 
<dt><b>USER</b></dt> 
<dd>The name of the logged-in user (used by some BSD-derived programs). Set at login time; see section NOTES below.</dd> 
<dt><b>LOGNAME</b></dt> 
<dd>The name of the logged-in user (used by some System-V derived programs). Set at login time; see section NOTES below.</dd> 
<dt><b>HOME</b></dt> 
<dd>A user's login directory. Set at login time; see section NOTES below.</dd> 
<dt><b>LANG</b></dt> 
<dd>The name of a locale to use for locale categories when not overridden by <b>LC_ALL</b> or more specific environment variables such as <b>LC_COLLATE</b>, <b>LC_CTYPE</b>, <b>LC_MESSAGES</b>, <b>LC_MONETARY</b>, <b>LC_NUMERIC</b>, and <b>LC_TIME</b> (see <b><a href="/docs/linux/man/7-locale/">locale</a></b>(7) for further details of the <b>LC_*</b> environment variables).</dd> 
<dt><b>PATH</b></dt> 
<dd>The sequence of directory prefixes that <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1) and many other programs employ when searching for an executable file that is specified as a simple filename (i.a., a pathname that contains no slashes). The prefixes are separated by colons (<b>:</b>). The list of prefixes is searched from beginning to end, by checking the pathname formed by catenating a prefix, a slash, and the filename, until a file with execute permission is found.</dd>
<dd>As a legacy feature, a zero-length prefix (specified as two adjacent colons, or an initial or terminating colon) is interpreted to mean the current working directory. However, use of this feature is deprecated, and POSIX notes that a conforming application shall use an explicit pathname (e.g., <i>.</i>) to specify the current working directory.</dd> 
 
<dd>Analogously to <b>PATH</b>, one has <b>CDPATH</b>, used by some shells to find the target of a change directory command, <b>MANPATH</b> used by <b><a href="/docs/linux/man/1-man/">man</a></b>(1) to find manual pages, and so on.</dd></dl>
<dl> 
<dt><b>PWD</b></dt> 
<dd>Absolute path to the current working directory; required to be partially canonical (no <i>.</i> or <i>..</i> components).</dd> 
<dt><b>SHELL</b></dt> 
<dd>The absolute pathname of the user's login shell. Set at login time, see section NOTES below.</dd> 
<dt><b>TERM</b></dt> 
<dd>The terminal type for which output is to be prepared.</dd> 
<dt><b>PAGER</b></dt> 
<dd>The user's preferred utility to display text files. Any string acceptable as a command-string operand to the <i>sh -c</i> command shall be valid. If <b>PAGER</b> is null or is not set, then applications that launch a pager will default to a program such as <b><a href="/docs/linux/man/1-less/">less</a></b>(1) or <b><a href="/docs/linux/man/1-more/">more</a></b>(1).</dd> 
<dt><b>EDITOR</b>/<b>VISUAL</b></dt> 
<dd>The user's preferred utility to edit text files. Any string acceptable as a command_string operand to the <i>sh -c</i> command shall be valid.</dd>
</dl>
<p>Note that the behavior of many programs and library routines is influenced by the presence or value of certain environment variables. Examples include the following:</p>
<dl> 
<dt>•</dt> 
<dd>The variables <b>LANG</b>, <b>LANGUAGE</b>, <b>NLSPATH</b>, <b>LOCPATH</b>, <b>LC_ALL</b>, <b>LC_MESSAGES</b>, and so on influence locale handling; see <b><a href="/docs/linux/man/3-catopen/">catopen</a></b>(3), <b><a href="/docs/linux/man/3-gettext/">gettext</a></b>(3), and <b><a href="/docs/linux/man/7-locale/">locale</a></b>(7).</dd> 
<dt>•</dt> 
<dd><b>TMPDIR</b> influences the path prefix of names created by <b><a href="/docs/linux/man/3-tempnam/">tempnam</a></b>(3) and other routines, and the temporary directory used by <b><a href="/docs/linux/man/1-sort/">sort</a></b>(1) and other programs.</dd> 
<dt>•</dt> 
<dd><b>LD_LIBRARY_PATH</b>, <b>LD_PRELOAD</b>, and other <b>LD_*</b> variables influence the behavior of the dynamic loader/linker. See also <b>ld.so</b>(8).</dd> 
<dt>•</dt> 
<dd><b>POSIXLY_CORRECT</b> makes certain programs and library routines follow the prescriptions of POSIX.</dd> 
<dt>•</dt> 
<dd>The behavior of <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) is influenced by <b>MALLOC_*</b> variables.</dd> 
<dt>•</dt> 
<dd>The variable <b>HOSTALIASES</b> gives the name of a file containing aliases to be used with <b><a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a></b>(3).</dd> 
<dt>•</dt> 
<dd><b>TZ</b> and <b>TZDIR</b> give timezone information used by <b><a href="/docs/linux/man/3-tzset/">tzset</a></b>(3) and through that by functions like <b><a href="/docs/linux/man/3-ctime/">ctime</a></b>(3), <b><a href="/docs/linux/man/3-localtime/">localtime</a></b>(3), <b><a href="/docs/linux/man/3-mktime/">mktime</a></b>(3), <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3). See also <b><a href="/docs/linux/man/8-tzselect/">tzselect</a></b>(8).</dd> 
<dt>•</dt> 
<dd><b>TERMCAP</b> gives information on how to address a given terminal (or gives the name of a file containing such information).</dd> 
<dt>•</dt> 
<dd><b>COLUMNS</b> and <b>LINES</b> tell applications about the window size, possibly overriding the actual size.</dd> 
<dt>•</dt> 
<dd><b>PRINTER</b> or <b>LPDEST</b> may specify the desired printer to use. See <b><a href="/docs/linux/man/1-lpr/">lpr</a></b>(1).</dd>
</dl> <h2>NOTES</h2>
<p>Historically and by standard, <i>environ</i> must be declared in the user program. However, as a (nonstandard) programmer convenience, <i>environ</i> is declared in the header file <i>&lt;unistd.h&gt;</i> if the <b>_GNU_SOURCE</b> feature test macro is defined (see <b><a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a></b>(7)).</p>
<p>The <b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2) <b>PR_SET_MM_ENV_START</b> and <b>PR_SET_MM_ENV_END</b> operations can be used to control the location of the process's environment.</p>
<p>The <b>HOME</b>, <b>LOGNAME</b>, <b>SHELL</b>, and <b>USER</b> variables are set when the user is changed via a session management interface, typically by a program such as <b><a href="/docs/linux/man/1-login/">login</a></b>(1) from a user database (such as <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5)). (Switching to the root user using <b><a href="/docs/linux/man/1-su/">su</a></b>(1) may result in a mixed environment where <b>LOGNAME</b> and <b>USER</b> are retained from old user; see the <b><a href="/docs/linux/man/1-su/">su</a></b>(1) manual page.)</p> <h2>BUGS</h2>
<p>Clearly there is a security risk here. Many a system command has been tricked into mischief by a user who specified unusual values for <b>IFS</b> or <b>LD_LIBRARY_PATH</b>.</p>
<p>There is also the risk of name space pollution. Programs like <i>make</i> and <i>autoconf</i> allow overriding of default utility names from the environment with similarly named variables in all caps. Thus one uses <b>CC</b> to select the desired C compiler (and similarly <b>MAKE</b>, <b>AR</b>, <b>AS</b>, <b>FC</b>, <b>LD</b>, <b>LEX</b>, <b>RM</b>, <b>YACC</b>, etc.). However, in some traditional uses, such an environment variable gives options for the program instead of a pathname. Thus, one has <b>MORE</b> and <b>LESS</b>. Such usage is considered mistaken, and to be avoided in new programs.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-bash/">bash</a></b>(1), <b><a href="/docs/linux/man/1-csh/">csh</a></b>(1), <b><a href="/docs/linux/man/1-env/">env</a></b>(1), <b><a href="/docs/linux/man/1-login/">login</a></b>(1), <b><a href="/docs/linux/man/1-printenv/">printenv</a></b>(1), <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1), <b><a href="/docs/linux/man/1-su/">su</a></b>(1), <b><a href="/docs/linux/man/1-tcsh/">tcsh</a></b>(1), <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), <b><a href="/docs/linux/man/3-clearenv/">clearenv</a></b>(3), <b><a href="/docs/linux/man/3-exec/">exec</a></b>(3), <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), <b><a href="/docs/linux/man/3-putenv/">putenv</a></b>(3), <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3), <b><a href="/docs/linux/man/3-unsetenv/">unsetenv</a></b>(3), <b><a href="/docs/linux/man/7-locale/">locale</a></b>(7), <b>ld.so</b>(8), <b><a href="/docs/linux/man/8-pam_env/">pam_env</a></b>(8)</p>

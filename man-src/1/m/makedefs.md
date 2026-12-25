---

title: "makedefs(1)"
name: "makedefs"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makedefs/"
description: "makedefs – Postfix makefile configuration utility"
---

<p>makedefs – Postfix makefile configuration utility</p> <h2>SYNOPSIS</h2>
<pre><code>make makefiles name=value...</code></pre><h2>DESCRIPTION</h2><p>The <b>makedefs</b> command identifies the compilation environment, and emits macro definitions on the standard output stream that can be prepended to template Makefiles. These macros implement an internal interface and are subject to change without notice.</p> <h2>NAME=VALUE OVERRIDES</h2>
<pre></pre>
<p>Default settings can be overruled by specifying them as environment variables (or as name=value pairs on the &quot;make&quot; command line). Use quotes if variables contain whitespace or shell meta characters.</p>
<p>The command &quot;<b>make makefiles name=value...</b>&quot; will replace the string <b>MAIL_VERSION</b> at the end of a value with the Postfix version (<i>major.minor.patchlevel</i> for a stable release, <i>major.minor-date</i> for a development release). Do not try to specify something like <b>$mail_version</b>: that produces inconsistent results with different implementations of the <a href="/docs/linux/man/1-make/">make</a>(1) command.</p>
<dl> 
<dt><b>AUXLIBS=</b><i>object_library...</i></dt> 
<dd>Specifies one or more non-default object libraries. Postfix 3.0 and later specify some of their database library dependencies with AUXLIBS_CDB, AUXLIBS_LDAP, AUXLIBS_LMDB, AUXLIBS_MONGODB, AUXLIBS_MYSQL, AUXLIBS_PCRE, AUXLIBS_PGSQL, AUXLIBS_SDBM, and AUXLIBS_SQLITE, respectively.</dd> 
<dt><b>CC=</b><i>compiler_command</i></dt> 
<dd>Specifies a non-default compiler. On many systems, the default is <b>gcc</b>.</dd> 
<dt><b>CCARGS=</b><i>compiler_arguments</i></dt> 
<dd>Specifies non-default compiler arguments, for example, a non-default <i>include</i> directory. The following directives are special:</dd>
</dl> <dl> 
<dt><b>-DNO_CLOSEFROM</b></dt> 
<dd>Do not use the system closefom() implementation.</dd> 
<dt><b>-DNO_DB</b></dt> 
<dd>Do not build with Berkeley DB support.</dd> 
<dt><b>-DNO_DEVPOLL</b></dt> 
<dd>Do not build with Solaris /dev/poll support. By default, /dev/poll support is compiled in on platforms that are known to support it.</dd> 
<dt><b>-DNO_DNSSEC</b></dt> 
<dd>Do not build with DNSSEC support, even if the resolver library appears to support it.</dd> 
<dt><b>-DNO_EPOLL</b></dt> 
<dd>Do not build with Linux EPOLL support. By default, EPOLL support is compiled in on platforms that are known to support it.</dd> 
<dt><b>-DNO_EAI</b></dt> 
<dd>Do not build with EAI (SMTPUTF8) support. By default, EAI support is compiled in when the &quot;pkgconf&quot; or &quot;pkg-config&quot; command are found, or the deprecated &quot;icu-config&quot; command.</dd> 
<dt><b>-DNO_INLINE</b></dt> 
<dd>Do not require support for C99 &quot;inline&quot; functions. Instead, implement argument typechecks for non-(printf/scanf)-like functions with ternary operators and unreachable code.</dd> 
<dt><b>-DNO_IPV6</b></dt> 
<dd>Do not build with IPv6 support. By default, IPv6 support is compiled in on platforms that are known to have IPv6 support. <p>Note: this directive is for debugging and testing only. It is not guaranteed to work on all platforms. If you don't want IPv6 support, set &quot;inet_protocols = ipv4&quot; in main.cf.</p> </dd> 
<dt><b>-DNO_IP_CYRUS_SASL_AUTH</b></dt> 
<dd>Don't pass remote SMTP client and Postfix SMTP server IP address and port information to the Cyrus SASL library. This is compatible with Postfix &lt; 3.2.</dd> 
<dt><b>-DNO_KQUEUE</b></dt> 
<dd>Do not build with FreeBSD/NetBSD/OpenBSD/MacOSX KQUEUE support. By default, KQUEUE support is compiled in on platforms that are known to support it.</dd> 
<dt><b>-DNO_NIS</b></dt> 
<dd>Do not build with NIS or NISPLUS support. Support for NIS is unavailable on some recent Linux distributions.</dd> 
<dt><b>-DNO_NISPLUS</b></dt> 
<dd>Do not build with NISPLUS support. Support for NISPLUS is unavailable on some recent Solaris distributions.</dd> 
<dt><b>-DNO_PCRE</b></dt> 
<dd>Do not build with PCRE support. By default, PCRE support is compiled in when the <b>pcre2-config</b> or <b>pcre-config</b> utility are installed.</dd> 
<dt><b>-DNO_POSIX_GETPW_R</b></dt> 
<dd>Disable support for POSIX getpwnam_r/getpwuid_r.</dd> 
<dt><b>-DNO_RES_NCALLS</b></dt> 
<dd>Do not build with the threadsafe <a href="/docs/linux/man/5-resolver/">resolver</a>(5) API (res_ninit() etc.).</dd> 
<dt><b>-DNO_SIGSETJMP</b></dt> 
<dd>Use setjmp()/longjmp() instead of sigsetjmp()/siglongjmp(). By default, Postfix uses sigsetjmp()/siglongjmp() when they appear to work.</dd> 
<dt><b>-DNO_SNPRINTF</b></dt> 
<dd>Use sprintf() instead of snprintf(). By default, Postfix uses snprintf() except on ancient systems.</dd> 
<dt><b>-DNO_STDBOOL</b></dt> 
<dd>Don't use &lt;stdbool.h&gt;. This is usually auto-detected.</dd>
</dl> <dl> 
<dt><b>DEBUG=</b><i>debug_level</i></dt> 
<dd>Specifies a non-default debugging level. The default is <b>-g</b>. Specify <b>DEBUG=</b> to turn off debugging.</dd> 
<dt><b>OPT=</b><i>optimization_level</i></dt> 
<dd>Specifies a non-default optimization level. The default is <b>-O</b>. Specify <b>OPT=</b> to turn off optimization.</dd> 
<dt><b>POSTFIX_INSTALL_OPTS=</b><i>-option...</i></dt> 
<dd>Specifies options for the postfix-install command, separated by whitespace. Currently, the only supported option is <b>-keep-build-mtime</b>.</dd> 
<dt><b>SHLIB_CFLAGS=</b><i>flags</i></dt> 
<dd>Override the compiler flags (typically, &quot;-fPIC&quot;) for Postfix dynamically-linked libraries and database plugins. <p>This feature was introduced with Postfix 3.0.</p> </dd> 
<dt><b>SHLIB_RPATH=</b><i>rpath</i></dt> 
<dd>Override the runpath (typically, &quot;'-Wl,-rpath,${SHLIB_DIR}'&quot;) for Postfix dynamically-linked libraries. <p>This feature was introduced with Postfix 3.0.</p> </dd> 
<dt><b>SHLIB_SUFFIX=</b><i>suffix</i></dt> 
<dd>Override the filename suffix (typically, &quot;.so&quot;) for Postfix dynamically-linked libraries and database plugins. <p>This feature was introduced with Postfix 3.0.</p> </dd> 
<dt><b>shared=yes</b></dt> 
 
<dt><b>shared=no</b></dt> 
<dd>Enable (disable) Postfix builds with dynamically-linked libraries typically named $shlib_directory/libpostfix-*.so.*. <p>This feature was introduced with Postfix 3.0.</p> </dd> 
<dt><b>dynamicmaps=yes</b></dt> 
 
<dt><b>dynamicmaps=no</b></dt> 
<dd>Enable (disable) Postfix builds with the configuration file $meta_directory/dynamicmaps.cf and dynamically-loadable database plugins typically named postfix-*.so.*. The setting &quot;dynamicmaps=yes&quot; implicitly enables Postfix dynamically-linked libraries. <p>This feature was introduced with Postfix 3.0.</p> </dd> 
<dt><b>pie=yes</b></dt> 
 
<dt><b>pie=no</b></dt> 
<dd>Enable (disable) Postfix builds with position-independent executables, on platforms where this is supported. <p>This feature was introduced with Postfix 3.0.</p> </dd> 
<dt><i>installation_parameter</i><b>=</b><i>value</i>...</dt> 
<dd>Override the compiled-in default value of the specified installation parameter(s). The following parameters are supported in this context: <p>command_directory config_directory daemon_directory data_directory default_cache_db_type default_database_type html_directory mail_spool_directory mailq_path manpage_directory meta_directory newaliases_path queue_directory readme_directory sendmail_path shlib_directory openssl_path</p> <p>See the <a href="/docs/linux/man/5-postconf/">postconf</a>(5) manpage for a description of these parameters.</p> <p>This feature was introduced with Postfix 3.0.</p> </dd> 
<dt><b>WARN=</b><i>warning_flags</i></dt> 
<dd>Specifies non-default gcc compiler warning options for use when &quot;make&quot; is invoked in a source subdirectory only.</dd>
</dl> <h2>LICENSE</h2>
<pre></pre>
<p>The Secure Mailer license must be distributed with this software.</p> <h2>AUTHOR(S)</h2>
<pre>Wietse Venema
IBM T.J. Watson Research
P.O. Box 704
Yorktown Heights, NY 10598, USA
Wietse Venema
Google, Inc.
111 8th Avenue
New York, NY 10011, USA</pre>

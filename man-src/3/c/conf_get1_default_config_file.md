---
title: "CONF_get1_default_config_file(3)"
name: "conf_get1_default_config_file"
section: "3"
letter: "c"
url: "/docs/linux/man/3-conf_get1_default_config_file/"
description: "CONF_get1_default_config_file, CONF_modules_load_file_ex, CONF_modules_load_file, CONF_modules_load – OpenSSL configuration functions"
---

<p>CONF_get1_default_config_file, CONF_modules_load_file_ex, CONF_modules_load_file, CONF_modules_load – OpenSSL configuration functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/conf.h&gt;
 char *CONF_get1_default_config_file(void);
 int CONF_modules_load_file_ex(OSSL_LIB_CTX *libctx, const char *filename,
                               const char *appname, unsigned long flags);
 int CONF_modules_load_file(const char *filename, const char *appname,
                            unsigned long flags);
 int CONF_modules_load(const CONF *cnf, const char *appname,
                       unsigned long flags);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>CONF_get1_default_config_file()</b> determines the default configuration file pathname as follows. If the <b>OPENSSL_CONF</b> environment variable is set its value is returned. Else the function returns the path obtained using <b>X509_get_default_cert_area</b>(3) with the filename &quot;openssl.cnf&quot; appended. The caller is responsible for freeing any string returned.</p>
<p>The function <b>CONF_modules_load_file_ex()</b> configures OpenSSL using library context <b>libctx</b> file <b>filename</b> and application name <b>appname</b>. If <b>filename</b> is NULL the standard OpenSSL configuration file is used as determined by calling <b>CONF_get1_default_config_file()</b>. If <b>appname</b> is NULL the standard OpenSSL application name <b>openssl_conf</b> is used. The behaviour can be customized using <b>flags</b>. Note that error handling can be customised via the configuration file's default section <b>config_diagnostics</b> parameter as described in <b>config</b>(5).</p>
<p><b>CONF_modules_load_file()</b> is the same as <b>CONF_modules_load_file_ex()</b> but has a NULL library context. The global (NULL) library context is typically initialised just once at application startup. Library initialisation is typically implicit, but explicit initialisation is also supported by calling <b>OPENSSL_init_crypto</b>(3) or <b>OPENSSL_init_ssl</b>(3), sufficiently early in the main program, before implicit OpenSSL library initialisation has taken place as a side-effect of other OpenSSL function calls.</p>
<p><b>CONF_modules_load()</b> is identical to <b>CONF_modules_load_file()</b> except it reads configuration information from <b>cnf</b>.</p> <h2>NOTES</h2>
<p>The following <b>flags</b> are currently recognized:</p>
<p>If <b>CONF_MFLAGS_IGNORE_ERRORS</b> is set errors returned by individual configuration modules are ignored. If not set the first module error is considered fatal and no further modules are loaded.</p>
<p>Normally any modules errors will add error information to the error queue. If <b>CONF_MFLAGS_SILENT</b> is set no error information is added.</p>
<p>If <b>CONF_MFLAGS_IGNORE_RETURN_CODES</b> is set the function unconditionally returns success. This is used by default in <b>OPENSSL_init_crypto</b>(3) to ignore any errors in the default system-wide configuration file, as having all OpenSSL applications fail to start when there are potentially minor issues in the file is too risky. Applications calling <b>CONF_modules_load_file_ex</b> explicitly should not generally set this flag.</p>
<p>If <b>CONF_MFLAGS_NO_DSO</b> is set configuration module loading from DSOs is disabled.</p>
<p><b>CONF_MFLAGS_IGNORE_MISSING_FILE</b> if set will make <b>CONF_load_modules_file()</b> ignore missing configuration files. Normally a missing configuration file return an error.</p>
<p><b>CONF_MFLAGS_DEFAULT_SECTION</b> if set and <b>appname</b> is not NULL will use the default section pointed to by <b>openssl_conf</b> if <b>appname</b> does not exist.</p>
<p>By using <b>CONF_modules_load_file_ex()</b> with appropriate flags an application can customise application configuration to best suit its needs. In some cases the use of a configuration file is optional and its absence is not an error: in this case <b>CONF_MFLAGS_IGNORE_MISSING_FILE</b> would be set.</p>
<p>Errors during configuration may also be handled differently by different applications. For example in some cases an error may simply print out a warning message and the application continue. In other cases an application might consider a configuration file error as fatal and exit immediately.</p>
<p>Applications can use the <b>CONF_modules_load()</b> function if they wish to load a configuration file themselves and have finer control over how errors are treated.</p> <h2>RETURN VALUES</h2>
<p>These functions return 1 for success and a zero or negative value for failure. If module errors are not ignored the return code will reflect the return value of the failing module (this will always be zero or negative).</p> <h2>EXAMPLES</h2>
<p>Load a configuration file and print out any errors and exit (missing file considered fatal):</p>

<pre> if (CONF_modules_load_file_ex(libctx, NULL, NULL, 0) &lt;= 0) {
     fprintf(stderr, &quot;FATAL: error loading configuration file\n&quot;);
     ERR_print_errors_fp(stderr);
     exit(1);
 }
</pre>
<p>Load default configuration file using the section indicated by &quot;myapp&quot;, tolerate missing files, but exit on other errors:</p>

<pre> if (CONF_modules_load_file_ex(NULL, NULL, &quot;myapp&quot;,
                               CONF_MFLAGS_IGNORE_MISSING_FILE) &lt;= 0) {
     fprintf(stderr, &quot;FATAL: error loading configuration file\n&quot;);
     ERR_print_errors_fp(stderr);
     exit(1);
 }
</pre>
<p>Load custom configuration file and section, only print warnings on error, missing configuration file ignored:</p>

<pre> if (CONF_modules_load_file_ex(NULL, &quot;/something/app.cnf&quot;, &quot;myapp&quot;,
                               CONF_MFLAGS_IGNORE_MISSING_FILE) &lt;= 0) {
     fprintf(stderr, &quot;WARNING: error loading configuration file\n&quot;);
     ERR_print_errors_fp(stderr);
 }
</pre>
<p>Load and parse configuration file manually, custom error handling:</p>

<pre> FILE *fp;
 CONF *cnf = NULL;
 long eline;
 fp = fopen(&quot;/somepath/app.cnf&quot;, &quot;r&quot;);
 if (fp == NULL) {
     fprintf(stderr, &quot;Error opening configuration file\n&quot;);
     /* Other missing configuration file behaviour */
 } else {
     cnf = NCONF_new_ex(libctx, NULL);
     if (NCONF_load_fp(cnf, fp, &amp;eline) == 0) {
         fprintf(stderr, &quot;Error on line %ld of configuration file\n&quot;, eline);
         ERR_print_errors_fp(stderr);
         /* Other malformed configuration file behaviour */
     } else if (CONF_modules_load(cnf, &quot;appname&quot;, 0) &lt;= 0) {
         fprintf(stderr, &quot;Error configuring application\n&quot;);
         ERR_print_errors_fp(stderr);
         /* Other configuration error behaviour */
     }
     fclose(fp);
     NCONF_free(cnf);
 }
</pre> <h2>BUGS</h2>
<p>In OpenSSL 3.x the <b>CONF_modules_load_file_ex()</b> and <b>CONF_modules_load_file()</b> functions affect some shared global state other than the specified library context. Therefore, even if used with a freshly created library context, the function is not thread safe, and should not be used except as part of early application initialisation. The <b>SSL_CTX_config</b>(3) and <b>SSL_config</b>(3) functions can be used to perform late customisation of SSL contexts and connection handles. Here <i>late</i> means that the chosen section's settings are applied in addition to any initial settings from the <b>ssl</b> module's <b>system_default</b> section that are used during initial construction of the SSL context. This sort of fine-tuning does not involve a separate configuration file or library context.</p> <h2>SEE ALSO</h2>
<p><b>config</b>(5), <b>OPENSSL_config</b>(3), <b>NCONF_new_ex</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004-2022 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

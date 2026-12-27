---
title: "OPENSSL_VERSION_BUILD_METADATA(3)"
name: "openssl_version_build_metadata"
section: "3"
letter: "o"
url: "/docs/linux/man/3-openssl_version_build_metadata/"
description: "OPENSSL_VERSION_MAJOR, OPENSSL_VERSION_MINOR, OPENSSL_VERSION_PATCH, OPENSSL_VERSION_PRE_RELEASE, OPENSSL_VERSION_BUILD_METADATA, OPENSSL_VERSION_TEXT, OPENSSL_VERSION_PREREQ, OPENSSL_version_major, OPENSSL_version_minor, OPENSSL_version_patch, OPENSSL_version_pre_release, OPENSSL_version_build_metadata, OpenSSL_version, OPENSSL_VERSION_NUMBER, OpenSSL_version_num, OPENSSL_info – get OpenSSL version number and other information"
---

<p>OPENSSL_VERSION_MAJOR, OPENSSL_VERSION_MINOR, OPENSSL_VERSION_PATCH, OPENSSL_VERSION_PRE_RELEASE, OPENSSL_VERSION_BUILD_METADATA, OPENSSL_VERSION_TEXT, OPENSSL_VERSION_PREREQ, OPENSSL_version_major, OPENSSL_version_minor, OPENSSL_version_patch, OPENSSL_version_pre_release, OPENSSL_version_build_metadata, OpenSSL_version, OPENSSL_VERSION_NUMBER, OpenSSL_version_num, OPENSSL_info - get OpenSSL version number and other information</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/opensslv.h&gt;
 #define OPENSSL_VERSION_MAJOR  x
 #define OPENSSL_VERSION_MINOR  y
 #define OPENSSL_VERSION_PATCH  z
 /* The definitions here are typical release values */
 #define OPENSSL_VERSION_PRE_RELEASE ""
 #define OPENSSL_VERSION_BUILD_METADATA ""
 #define OPENSSL_VERSION_TEXT "OpenSSL x.y.z xx XXX xxxx"
 #define OPENSSL_VERSION_PREREQ(maj,min)
 #include &lt;openssl/crypto.h&gt;
 unsigned int OPENSSL_version_major(void);
 unsigned int OPENSSL_version_minor(void);
 unsigned int OPENSSL_version_patch(void);
 const char *OPENSSL_version_pre_release(void);
 const char *OPENSSL_version_build_metadata(void);
 const char *OpenSSL_version(int t);
 const char *OPENSSL_info(int t);
 /* from openssl/opensslv.h */
 #define OPENSSL_VERSION_NUMBER 0xnnnnnnnnL
 /* from openssl/crypto.h */
 unsigned long OpenSSL_version_num();</code></pre><h2>DESCRIPTION</h2> <h3>Macros</h3>
<p>The three macros <b>OPENSSL_VERSION_MAJOR</b>, <b>OPENSSL_VERSION_MINOR</b> and <b>OPENSSL_VERSION_PATCH</b> represent the three parts of a version identifier, <b><i>MAJOR</i></b><b>.</b><b><i>MINOR</i></b><b>.</b><b><i>PATCH</i></b><b></b>.</p>
<p>The macro <b>OPENSSL_VERSION_PRE_RELEASE</b> is an added bit of text that indicates that this is a pre-release version, such as &quot;-dev&quot; for an ongoing development snapshot or &quot;-alpha3&quot; for an alpha release. The value must be a string.</p>
<p>The macro <b>OPENSSL_VERSION_BUILD_METADATA</b> is extra information, reserved for other parties, such as &quot;+fips&quot;, or &quot;+vendor.1&quot;). The OpenSSL project will not touch this macro (will leave it an empty string). The value must be a string.</p>
<p><b>OPENSSL_VERSION_STR</b> is a convenience macro to get the short version identifier string, &quot;<i>MAJOR</i>.<i>MINOR</i>.<i>PATCH</i>&quot;.</p>
<p><b>OPENSSL_FULL_VERSION_STR</b> is a convenience macro to get the longer version identifier string, which combines <b>OPENSSL_VERSION_STR</b>, <b>OPENSSL_VERSION_PRE_RELEASE</b> and <b>OPENSSL_VERSION_BUILD_METADATA</b>.</p>
<p><b>OPENSSL_VERSION_TEXT</b> is a convenience macro to get a full descriptive version text, which includes <b>OPENSSL_FULL_VERSION_STR</b> and the release date.</p>
<p><b>OPENSSL_VERSION_PREREQ</b> is a useful macro for checking whether the OpenSSL version for the headers in use is at least at the given pre-requisite major (<b>maj</b>) and minor (<b>min</b>) number or not. It will evaluate to true if the header version number (<b>OPENSSL_VERSION_MAJOR</b>.<b>OPENSSL_VERSION_MINOR</b>) is greater than or equal to <b>maj</b>.<b>min</b>.</p>
<p><b>OPENSSL_VERSION_NUMBER</b> is a combination of the major, minor and patch version into a single integer 0xMNN00PP0L, where:</p>
<dl> 
<dt>M</dt> 
<dd>is the number from <b>OPENSSL_VERSION_MAJOR</b>, in hexadecimal notation</dd> 
<dt>NN</dt> 
<dd>is the number from <b>OPENSSL_VERSION_MINOR</b>, in hexadecimal notation</dd> 
<dt>PP</dt> 
<dd>is the number from <b>OPENSSL_VERSION_PATCH</b>, in hexadecimal notation</dd>
</dl> <h3>Functions</h3>
<p><b>OPENSSL_version_major()</b>, <b>OPENSSL_version_minor()</b>, <b>OPENSSL_version_patch()</b>, <b>OPENSSL_version_pre_release()</b>, and <b>OPENSSL_version_build_metadata()</b> return the values of the macros above for the build of the library, respectively.</p>
<p><b>OpenSSL_version()</b> returns different strings depending on <i>t</i>:</p>
<dl> 
<dt>OPENSSL_VERSION</dt> 
<dd>The value of <b>OPENSSL_VERSION_TEXT</b></dd> 
<dt>OPENSSL_VERSION_STRING</dt> 
<dd>The value of <b>OPENSSL_VERSION_STR</b></dd> 
<dt>OPENSSL_FULL_VERSION_STRING</dt> 
<dd>The value of <b>OPENSSL_FULL_VERSION_STR</b></dd> 
<dt>OPENSSL_CFLAGS</dt> 
<dd>The compiler flags set for the compilation process in the form &quot;compiler: ...&quot; if available, or &quot;compiler: information not available&quot; otherwise.</dd> 
<dt>OPENSSL_BUILT_ON</dt> 
<dd>The date of the build process in the form &quot;built on: ...&quot; if available or &quot;built on: date not available&quot; otherwise. The date would not be available in a reproducible build, for example.</dd> 
<dt>OPENSSL_PLATFORM</dt> 
<dd>The &quot;Configure&quot; target of the library build in the form &quot;platform: ...&quot; if available, or &quot;platform: information not available&quot; otherwise.</dd> 
<dt>OPENSSL_DIR</dt> 
<dd>The <b>OPENSSLDIR</b> setting of the library build in the form &quot;OPENSSLDIR: &quot;...&quot;&quot; if available, or &quot;OPENSSLDIR: N/A&quot; otherwise.</dd> 
<dt>OPENSSL_MODULES_DIR</dt> 
<dd>The <b>MODULESDIR</b> setting of the library build in the form &quot;MODULESDIR: &quot;...&quot;&quot; if available, or &quot;MODULESDIR: N/A&quot; otherwise.</dd> 
<dt>OPENSSL_CPU_INFO</dt> 
<dd>The current OpenSSL cpu settings. This is the current setting of the cpu capability flags. It is usually automatically configured but may be set via an environment variable. The value has the same syntax as the environment variable. For x86 the string looks like &quot;CPUINFO: OPENSSL_ia32cap=0x123:0x456&quot; or &quot;CPUINFO: N/A&quot; if not available.</dd> 
<dt>OPENSSL_WINCTX</dt> 
<dd>The Windows install context. The Windows install context is used to compute the OpenSSL registry key name on Windows. The full registry key is &quot;SOFTWARE\WOW6432Node\OpenSSL-{major}.{minor}-{context}&quot;, where &quot;{major}&quot;, &quot;{minor}&quot; and &quot;{context}&quot; are OpenSSL's major version number, minor version number and the Windows install context, respectively.</dd>
</dl>
<p>For an unknown <i>t</i>, the text &quot;not available&quot; is returned.</p>
<p><b>OPENSSL_info()</b> also returns different strings depending on <i>t</i>:</p>
<dl> 
<dt>OPENSSL_INFO_CONFIG_DIR</dt> 
<dd>The configured &quot;OPENSSLDIR&quot;, which is the default location for OpenSSL configuration files.</dd> 
<dt>OPENSSL_INFO_MODULES_DIR</dt> 
<dd>The configured &quot;MODULESDIR&quot;, which is the default location for dynamically loadable OpenSSL modules.</dd> 
<dt>OPENSSL_INFO_DSO_EXTENSION</dt> 
<dd>The configured dynamically loadable module extension.</dd> 
<dt>OPENSSL_INFO_DIR_FILENAME_SEPARATOR</dt> 
<dd>The separator between a directory specification and a filename. Note that on some operating systems, this is not the same as the separator between directory elements.</dd> 
<dt>OPENSSL_INFO_LIST_SEPARATOR</dt> 
<dd>The OpenSSL list separator. This is typically used in strings that are lists of items, such as the value of the environment variable $PATH on Unix (where the separator is &quot;:&quot;) or &quot;%PATH%&quot; on Windows (where the separator is &quot;;&quot;).</dd> 
<dt>OPENSSL_INFO_CPU_SETTINGS</dt> 
<dd>The current OpenSSL cpu settings. This is the current setting of the cpu capability flags. It is usually automatically configured but may be set via an environment variable. The value has the same syntax as the environment variable. For x86 the string looks like &quot;OPENSSL_ia32cap=0x123:0x456&quot;.</dd> 
<dt>OPENSSL_INFO_WINDOWS_CONTEXT</dt> 
<dd>The Windows install context. The Windows install context is used to compute the OpenSSL registry key name on Windows. The full registry key is &quot;SOFTWARE\WOW6432Node\OpenSSL-{major}.{minor}-{context}&quot;, where &quot;{major}&quot;, &quot;{minor}&quot; and &quot;{context}&quot; are OpenSSL's major version number, minor version number and the Windows install context, respectively.</dd>
</dl>
<p>For an unknown <i>t</i>, NULL is returned.</p>
<p><b>OpenSSL_version_num()</b> returns the value of <b>OPENSSL_VERSION_NUMBER</b>.</p> <h2>RETURN VALUES</h2>
<p><b>OPENSSL_version_major()</b>, <b>OPENSSL_version_minor()</b> and <b>OPENSSL_version_patch()</b> return the version number parts as integers.</p>
<p><b>OPENSSL_version_pre_release()</b> and <b>OPENSSL_version_build_metadata()</b> return the values of <b>OPENSSL_VERSION_PRE_RELEASE</b> and <b>OPENSSL_VERSION_BUILD_METADATA</b> respectively as constant strings. For any of them that is undefined, the empty string is returned.</p>
<p><b>OpenSSL_version()</b> returns constant strings.</p> <h2>SEE ALSO</h2>
<p><b>crypto</b>(7)</p> <h2>HISTORY</h2>
<p>The macros and functions described here were added in OpenSSL 3.0, except for OPENSSL_VERSION_NUMBER and <b>OpenSSL_version_num()</b>.</p>
<p>The <b>OPENSSL_ENGINES_DIR</b> and <b>OPENSSL_INFO_ENGINES_DIR</b> strings are no longer supported and, for compatibility reasons, will always return values indicating that engine support was disabled.</p>
<p>The <b>OPENSSL_ENGINES_DIR</b> and <b>OPENSSL_INFO_ENGINES_DIR</b> strings were removed since OpenSSL 4.0.</p>
<p>The <b>ENGINESDIR</b> setting of the library is no longer supported since OpenSSL 4.0.</p> <h2>BUGS</h2>
<p>There was a discrepancy between this manual and commentary + code in <i>&lt;openssl/opensslv.h&gt;</i>, where the latter suggested that the four least significant bits of <b>OPENSSL_VERSION_NUMBER</b> could be 0x0f in released OpenSSL versions.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2018-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>

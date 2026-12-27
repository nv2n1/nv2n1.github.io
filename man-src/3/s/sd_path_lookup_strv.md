---
title: "sd_path_lookup_strv(3)"
name: "sd_path_lookup_strv"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_path_lookup_strv/"
description: "sd_path_lookup, sd_path_lookup_strv – Query well-known file system paths"
---

<p>sd_path_lookup, sd_path_lookup_strv – Query well-known file system paths</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-path.h&gt;
enum {
        SD_PATH_TEMPORARY,
        SD_PATH_TEMPORARY_LARGE,
        SD_PATH_SYSTEM_BINARIES,
        SD_PATH_SYSTEM_INCLUDE,
        SD_PATH_SYSTEM_LIBRARY_PRIVATE,
        SD_PATH_SYSTEM_LIBRARY_ARCH,
        SD_PATH_SYSTEM_SHARED,
        SD_PATH_SYSTEM_CONFIGURATION_FACTORY,
        SD_PATH_SYSTEM_STATE_FACTORY,
        SD_PATH_SYSTEM_CONFIGURATION,
        SD_PATH_SYSTEM_SEARCH_CONFIGURATION,
        SD_PATH_SYSTEM_RUNTIME,
        SD_PATH_SYSTEM_RUNTIME_LOGS,
        SD_PATH_SYSTEM_STATE_PRIVATE,
        SD_PATH_SYSTEM_STATE_LOGS,
        SD_PATH_SYSTEM_STATE_CACHE,
        SD_PATH_SYSTEM_STATE_SPOOL,
        SD_PATH_USER_BINARIES,
        SD_PATH_USER_LIBRARY_PRIVATE,
        SD_PATH_USER_LIBRARY_ARCH,
        SD_PATH_USER_SHARED,
        SD_PATH_USER_CONFIGURATION,
        SD_PATH_USER_RUNTIME,
        SD_PATH_USER_STATE_PRIVATE,
        SD_PATH_USER_STATE_CACHE,
        SD_PATH_USER,
        SD_PATH_USER_DOCUMENTS,
        SD_PATH_USER_MUSIC,
        SD_PATH_USER_PICTURES,
        SD_PATH_USER_VIDEOS,
        SD_PATH_USER_DOWNLOAD,
        SD_PATH_USER_PUBLIC,
        SD_PATH_USER_TEMPLATES,
        SD_PATH_USER_DESKTOP,
        SD_PATH_USER_PROJECTS,
        SD_PATH_SEARCH_BINARIES,
        SD_PATH_SEARCH_BINARIES_DEFAULT,
        SD_PATH_SEARCH_LIBRARY_PRIVATE,
        SD_PATH_SEARCH_LIBRARY_ARCH,
        SD_PATH_SEARCH_SHARED,
        SD_PATH_SEARCH_CONFIGURATION_FACTORY,
        SD_PATH_SEARCH_STATE_FACTORY,
        SD_PATH_SEARCH_CONFIGURATION,
        SD_PATH_SYSTEMD_UTIL,
        SD_PATH_SYSTEMD_SYSTEM_UNIT,
        SD_PATH_SYSTEMD_SYSTEM_PRESET,
        SD_PATH_SYSTEMD_USER_UNIT,
        SD_PATH_SYSTEMD_USER_PRESET,
        SD_PATH_SYSTEMD_SYSTEM_CONF,
        SD_PATH_SYSTEMD_USER_CONF,
        SD_PATH_SYSTEMD_SEARCH_SYSTEM_UNIT,
        SD_PATH_SYSTEMD_SEARCH_USER_UNIT,
        SD_PATH_SYSTEMD_SYSTEM_GENERATOR,
        SD_PATH_SYSTEMD_USER_GENERATOR,
        SD_PATH_SYSTEMD_SEARCH_SYSTEM_GENERATOR,
        SD_PATH_SYSTEMD_SEARCH_USER_GENERATOR,
        SD_PATH_SYSTEMD_SLEEP,
        SD_PATH_SYSTEMD_SHUTDOWN,
        SD_PATH_TMPFILES,
        SD_PATH_SYSUSERS,
        SD_PATH_SYSCTL,
        SD_PATH_BINFMT,
        SD_PATH_MODULES_LOAD,
        SD_PATH_CATALOG,
        SD_PATH_SYSTEMD_SEARCH_NETWORK,
        SD_PATH_SYSTEMD_SYSTEM_ENVIRONMENT_GENERATOR,
        SD_PATH_SYSTEMD_USER_ENVIRONMENT_GENERATOR,
        SD_PATH_SYSTEMD_SEARCH_SYSTEM_ENVIRONMENT_GENERATOR,
        SD_PATH_SYSTEMD_SEARCH_USER_ENVIRONMENT_GENERATOR,
};
int sd_path_lookup(uint64_t type, const char *suffix, char **paths);
int sd_path_lookup_strv(uint64_t type, const char *suffix, char ***paths);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_path_lookup()</b> and <b>sd_bus_path_lookup_strv()</b> return a single path or set of file system paths specified by the argument <i>type</i>. In case of <b>sd_path_lookup()</b> a single <b>NUL</b>-terminated string is returned. When <i>type</i> specifies a set of paths, they are concatenated using &quot;:&quot; as a separator (as is traditionally done for e.g. <i>$PATH</i> or <i>$LD_LIBRARY_PATH</i>). In case of <b>sd_path_lookup_strv()</b> a <b>NULL</b>-terminated array of strings is returned (strv). If suffix <i>suffix</i> is given, it is concatenated to each of the paths after a slash (&quot;/&quot;). All returned paths are absolute.</p>
<p>For paths which refer to user directories, the relevant XDG standard is followed, with support for environment variables like <i>$XDG_DOCUMENTS_DIR</i>, <i>$XDG_DESKTOP_DIR</i>, ..., and explicit configuration in /etc/xdg/user-dirs.conf or ${XDG_CONFIG_HOME}/user-dirs.dirs. See <b>XDG Base Directory Specification</b>[1] for details.</p>
<p><b><a href="/docs/linux/man/1-systemd-path/">systemd-path</a></b>(1) is a wrapper around <b>sd_path_lookup()</b> and allows the same set of paths to be queried.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_path_lookup()</b> and <b>sd_path_lookup_strv()</b> return a non-negative integer. On failure, a negative errno-style error number is returned by either function.</p>
<p>The returned string or string array (strv) must be <b><a href="/docs/linux/man/3-free/">free</a></b>(3)'d by the caller.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EOPNOTSUPP</b></p>
<p>Unknown identifier <i>type</i>.</p><p>Added in version 246.</p> <p><b>-EINVAL</b></p>
<p>Output argument is <b>NULL</b>.</p><p>Added in version 246.</p> <p><b>-ENXIO</b></p>
<p>Query failed because of an undefined environment variable (e.g. for <b>SD_PATH_USER_RUNTIME</b> when <i>$XDG_RUNTIME_DIR</i> is not defined).</p><p>Added in version 246.</p> <p><b>-ENOMEM</b></p>
<p>Memory allocation failed.</p><p>Added in version 246.</p> <h2>EXAMPLES</h2> <h3>Look up the location of ~/Documents</h3> <pre>/* SPDX-License-Identifier: MIT-0 */
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;systemd/sd-path.h&gt;
int main(void) {
  int r;
  char *t;
  r = sd_path_lookup(SD_PATH_USER_DOCUMENTS, NULL, &amp;t);
  if (r &lt; 0)
    return EXIT_FAILURE;
  printf(&quot;~/Documents: %s\n&quot;, t);
  free(t);
  return EXIT_SUCCESS;
}</pre> <p>Note that the default answer of $HOME/Documents may be overridden by user-dirs.conf or <i>$XDG_DOCUMENTS_DIR</i>.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_path_lookup()</b> and <b>sd_path_lookup_strv()</b> were added in version 246.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-path</b>(3), <b><a href="/docs/linux/man/1-systemd-path/">systemd-path</a></b>(1)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>XDG Base Directory Specification</dd>
</dl>
<p>https://specifications.freedesktop.org/basedir-spec/basedir-spec-latest.html</p>

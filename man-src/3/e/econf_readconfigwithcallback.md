---
title: "econf_readConfigWithCallback(3)"
name: "econf_readconfigwithcallback"
section: "3"
letter: "e"
url: "/docs/linux/man/3-econf_readconfigwithcallback/"
description: "econf_readConfigWithCallback – evaluate configuration files for a specific project"
---

<p>econf_readConfigWithCallback – evaluate configuration files for a specific project</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libeconf.h&gt;
econf_err econf_readConfigWithCallback(econf_file **key_file, const char *project, const char *usr_subdir, const char *config_name, const char *config_suffix, const char *delim, const char *comment, bool (*callback)(const char *filename, const void *data), const void *callback_data);</code></pre><h2>DESCRIPTION</h2>
<p><b>econf_readConfigWithCallback</b> evaluats key/values of a given configuration by reading and merging all needed/available files from different directories. Order is:</p>
<p> <br/> /etc/<i>project</i>/<i>config_name</i>.<i>config_suffix</i> does exist:</p>
<p> <br/> * /etc/<i>project</i>/<i>config_name</i>.<i>config_suffix</i> <br/> * <i>usr_subdir</i>/<i>project</i>/<i>config_name</i>.<i>config_suffix</i>.d/*.<i>config_suffix</i> <br/> * /run/<i>project</i>/<i>config_name</i>.<i>config_suffix</i>.d/*.<i>config_suffix</i> <br/> * /etc/<i>project</i>/<i>config_name</i>.<i>config_suffix</i>.d/*.<i>config_suffix</i></p>
<p> <br/> /etc/<i>project</i>/<i>config_name</i>.<i>config_suffix</i> does NOT exist:</p>
<p> <br/> /run/<i>project</i>/<i>config_name</i>.<i>config_suffix</i> does exist:</p>
<p> <br/> * /run/<i>project</i>/<i>config_name</i>.<i>config_suffix</i> <br/> * <i>usr_subdir</i>/<i>project</i>/<i>config_name</i>.<i>config_suffix</i>.d/*.<i>config_suffix</i> <br/> * /run/<i>project</i>/<i>config_name</i>.<i>config_suffix</i>.d/*.<i>config_suffix</i> <br/> * /etc/<i>project</i>/<i>config_name</i>.<i>config_suffix</i>.d/*.<i>config_suffix</i></p>
<p> <br/> /run/<i>project</i>/<i>config_name</i>.<i>config_suffix</i> does NOT exist:</p>
<p> <br/> * <i>usr_subdir</i>/<i>project</i>/<i>config_name</i>.<i>config_suffix</i> <br/> * <i>usr_subdir</i>/<i>project</i>/<i>config_name</i>.<i>config_suffix</i>.d/*.<i>config_suffix</i> <br/> * /run/<i>project</i>/<i>config_name</i>.<i>config_suffix</i>.d/*.<i>config_suffix</i> <br/> * /etc/<i>project</i>/<i>config_name</i>.<i>config_suffix</i>.d/*.<i>config_suffix</i></p>
<p> <br/> No main <i>config_name</i>.<i>config_suffix</i> file is defined or must not be parsed:</p>
<p> <br/> * <i>usr_subdir</i>/<i>project</i>.d/*.<i>config_suffix </i> <br/> * /run/<i>project</i>.d/*.<i>config_suffix</i> <br/> * /etc/<i>project</i>.d/*.<i>config_suffix</i></p>
<p>For each parsed file the user defined function <i>callback</i> will be called in order e.g. to check the correct file permissions. This user defined function has the pathname as parameter and returns true if this file can be parsed. If not, the parsing of all files will be aborted and ECONF_PARSING_CALLBACK_FAILED will be returned.</p>
<p><i>callback_data</i> is a pointer which will be given to the <i>callback</i> function.</p>
<p><i>project</i> name of the project used as subdirectory, can be NULL.</p>
<p>If <i>config_name</i> is NULL, drop-ins without a main configuration file will be parsed only.</p>
<p><i>config_suffix</i> can also be NULL.</p>
<p>The <i>delim</i> parameter specifies the character used to separate keys from values (e.g., &quot;=&quot;). If <i>delim</i> contains space characters AND none space characters, multiline values are not parseable. The <i>comment</i> parameter specifies an array of characters which define the start of a comment (e.g., &quot;#&quot;).</p>
<p>If ey_file is NULL, the parsed and merged configuration is stored in a newly allocated conf_file structure, which is returned through ey_file. Otherwise, the results are directly stored in ey_file without validating its memory allocation.</p>
 <h2>RETURN VALUE</h2>
<p>On success, <b>econf_readConfigWithCallback</b> returns <b>ECONF_SUCCESS</b>.</p>

<p>On failure, a specific error code is returned as defined in <b>econf_err</b>.</p>
 <h2>ERRORS</h2>
<p><b>ECONF_NOFILE</b></p>
<p><br/> The specified <i>file_name</i> does not exist.</p>
<p><b>ECONF_NOMEM</b></p>
<p><br/> Insufficient memory to allocate the <i>result</i> structure.</p>
<p><b>ECONF_MISSING_BRACKET</b> <br/> <b>ECONF_TEXT_AFTER_SECTION</b> <br/> <b>ECONF_EMPTY_SECTION_NAME</b> <br/> <b>ECONF_MISSING_DELIMITER</b></p>
<p><br/> The file contains syntax errors and could not be parsed successfully.</p>

<p><b>ECONF_PARSING_CALLBACK_FAILED</b></p>
<p><br/> The user-provided <i>callback</i> returned false, aborting the operation.</p>

<p><b>ECONF_ARGUMENT_IS_NULL_VALUE</b></p>
<p><br/> One of the required arguments (such as <i>result</i> or <i>file_name</i>) is NULL.</p>
 <h2>EXAMPLE</h2>
<p>Reading content in different cases in following order:</p>
<p> <br/> /etc/foo/example.conf does exist:</p>
<p> <br/> * /etc/foo/example.conf <br/> * /usr/lib/foo/example.conf.d/ *.conf <br/> * /run/foo/example.conf.d/ *.conf <br/> * /etc/foo/example.conf.d/ *.conf</p>
<p> <br/> /etc/foo/example.conf does NOT exist:</p>
<p> <br/> /run/foo/example.conf does exist:</p>
<p> <br/> */run/foo/example.conf <br/> * /usr/lib/foo/example.conf.d/ *.conf <br/> * /run/foo/example.conf.d/ *.conf <br/> * /etc/foo/example.conf.d/ *.conf</p>
<p> <br/> /run/foo/example.conf does NOT exist:</p>
<p> <br/> * /usr/lib/foo/example.conf <br/> * /usr/lib/foo/example.conf.d/ *.conf <br/> * /run/foo/example.conf.d/ *.conf <br/> * /etc/foo/example.conf.d/ *.conf</p>

 <pre>#include &lt;libeconf.h&gt;
#include &lt;stdio.h&gt;
bool checkFile(const char *filename, const void *data) {
  /* checking code which returns true or false */
  return true;
}
int main(void) {
     econf_file *conf = NULL;
     econf_err err;
     /*
      * Reading
      */
     err = econf_readConfigWithCallback(&amp;conf,
                            &quot;foo&quot;,                 /* project name */
                            &quot;/usr/lib&quot;,            /* vendor directory */
                            &quot;example&quot;,             /* config name */
                            &quot;conf&quot;,                /* suffix */
                            &quot;=&quot;,                   /* delimiter */
                            &quot;#&quot;,                   /* comment */
                            checkFile,             /* callback */
                            NULL);                 /* no data for callback */
     if (err != ECONF_SUCCESS) {
         fprintf(stderr, &quot;Failed to read config: %d\n&quot;, err);
         return 1;
     }
     /* Use econf_get... functions here to access values */
     econf_free(conf);
     return 0;
}
</pre> 
 <h2>SEE ALSO</h2>
<p><b>libeconf</b>(3), <b>econf_readConfig</b>(3), <b>econf_free</b>(3), <b>econf_errString</b>(3).</p>

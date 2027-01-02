---
title: "econf_readFileWithCallback(3)"
name: "econf_readfilewithcallback"
section: "3"
letter: "e"
url: "/docs/linux/man/3-econf_readfilewithcallback/"
description: "econf_readFileWithCallback – parse a configuration file with a user-defined callback"
---

<p>econf_readFileWithCallback – parse a configuration file with a user-defined callback</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libeconf.h&gt;
econf_err econf_readFileWithCallback(econf_file **result, const char *file_name, const char *delim, const char *comment, bool (*callback)(const char *filename, const void *data), const void *callback_data);</code></pre><h2>DESCRIPTION</h2>
<p><b>econf_readFileWithCallback</b> reads and parses the configuration file specified by <i>file_name</i>. It functions similarly to <b>econf_readFile</b>, but allows the user to define a <i>callback</i> function. This callback is executed before the file is parsed, allowing the application to perform checks on the file (e.g., verifying file permissions or ownership).</p>

<p>The <i>result</i> argument points to a pointer that will hold the parsed configuration data upon success. The <i>delim</i> argument specifies the delimiter used for key/value pairs (typically &quot;=&quot;). The <i>comment</i> argument specifies the string that marks the beginning of a comment (typically &quot;#&quot;).</p>

<p>The <i>callback</i> function is called with the <i>file_name</i> and the provided <i>callback_data</i>. If the callback returns false, the parsing process is aborted, and the function returns <b>ECONF_PARSING_CALLBACK_FAILED</b>.</p>
 <h2>RETURN VALUE</h2>
<p>On success, <b>econf_readFileWithCallback</b> returns <b>ECONF_SUCCESS</b>.</p>

<p>On failure, a non-zero error code of type <b>econf_err</b> is returned.</p>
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
 <h2>EXAMPLE</h2> <pre>#include &lt;libeconf.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;stdio.h&gt;
/* Callback to check if file is not empty or other checks */
bool check_file(const char *filename, const void *data) {
    if (filename == NULL) return false;
    /* Perform custom checks here */
    return true;
}
int main(void) {
    econf_file *key_file = NULL;
    econf_err err;
    err = econf_readFileWithCallback(&amp;key_file, &quot;/etc/test.conf&quot;, &quot;=&quot;, &quot;#&quot;, check_file, NULL);
    if (err == ECONF_SUCCESS) {
        printf(&quot;File parsed successfully.\n&quot;);
        econf_free(key_file);
    } else {
        printf(&quot;Error parsing file: %s\n&quot;, econf_errString(err));
    }
    return 0;
}
    </pre> 
 <h2>APPLICATION USAGE</h2>
<p>Default behaviour if entries have the same name in one file: The first hit will be returned. Further entries will be ignored. This can be changed by setting the environment variable JOIN_SAME_ENTRIES (see econf_set_opt). In that case entries with the same name will be joined to one single entry. Keys have to be unique per section. Otherwise the behavior is undefined.</p>
 <h2>SEE ALSO</h2>
<p><b>libeconf</b>(3), <b>econf_readFile</b>(3), <b>econf_free</b>(3), <b>econf_errString</b>(3) <b>econf_set_opt</b>(3).</p>

---
title: "econf_readFile(3)"
name: "econf_readfile"
section: "3"
letter: "e"
url: "/docs/linux/man/3-econf_readfile/"
description: "econf_readFile – parse a configuration file"
---

<p>econf_readFile – parse a configuration file</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libeconf.h&gt;
econf_err econf_readFile(econf_file **result, const char *file_name, const char *delim, const char *comment);</code></pre><h2>DESCRIPTION</h2>
<p><b>econf_readFile</b> reads and parses the configuration file specified by <i>file_name</i>. The function allocates a new <b>econf_file</b> object, populates it with the parsed data, and stores a pointer to it in <i>result</i>.</p>

<p>The <i>delim</i> argument specifies the character (or characters) used to separate keys from values (e.g., &quot;=&quot; or &quot;:&quot;). The <i>comment</i> argument specifies the character that introduces a comment (e.g., &quot;#&quot; or &quot;;&quot;). Lines starting with this character are ignored during parsing.</p>

<p>The caller is responsible for freeing the allocated memory by calling <b>econf_free</b> on <i>result</i> when it is no longer needed.</p>
 <h2>RETURN VALUE</h2>
<p>On success, <b>econf_readFile</b> returns <b>ECONF_SUCCESS</b>.</p>

<p>On failure, a non-zero error code of type <b>econf_err</b> is returned.</p>
 <h2>ERRORS</h2>
<p><b>ECONF_NOFILE</b></p>
<p><br/> The specified <i>file_name</i> does not exist.</p>

<p><b>ECONF_NOMEM</b></p>
<p><br/> Insufficient memory to allocate the <i>result</i> structure.</p>

<p><b>ECONF_MISSING_BRACKET</b> <br/> <b>ECONF_TEXT_AFTER_SECTION</b> <br/> <b>ECONF_EMPTY_SECTION_NAME</b> <br/> <b>ECONF_MISSING_DELIMITER</b></p>
<p><br/> The file contains syntax errors and could not be parsed successfully.</p>

<p><b>ECONF_ARGUMENT_IS_NULL_VALUE</b></p>
<p><br/> One of the required arguments (such as <i>result</i> or <i>file_name</i>) is NULL.</p>
 <h2>EXAMPLE</h2>
<p>The following example demonstrates how to read a simple configuration file:</p>

 <pre>      #include &lt;libeconf.h&gt;
      #include &lt;stdio.h&gt;
      int main(void) {
          econf_file *conf = NULL;
          econf_err err;
          /* Read file with &quot;=&quot; as delimiter and &quot;#&quot; as comment */
          err = econf_readFile(&amp;conf, &quot;/etc/example.conf&quot;, &quot;=&quot;, &quot;#&quot;);
          if (err != ECONF_SUCCESS) {
              fprintf(stderr, &quot;Failed to read file: %s\n&quot;, econf_errString(err));
              return 1;
          }
          /* ... Process configuration ... */
          econf_free(conf);
          return 0;
      }
    </pre> 
 <h2>APPLICATION USAGE</h2>
<p>Default behaviour if entries have the same name in one file: The first hit will be returned. Further entries will be ignored. This can be changed by setting the environment variable JOIN_SAME_ENTRIES (see econf_set_opt). In that case entries with the same name will be joined to one single entry. Keys have to be unique per section. Otherwise the behaviour is undefined.</p>
 <h2>SEE ALSO</h2>
<p><b>libeconf</b>(3), <b>econf_free</b>(3), <b>econf_writeFile</b>(3), <b>econf_errString</b>(3) <b>econf_set_opt</b>(3).</p>

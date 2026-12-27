---

title: "globus_tilde_expand(3)"
name: "globus_tilde_expand"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_tilde_expand/"
description: "globus_common – Globus Common API"
---

<p>globus_common – Globus Common API</p>
<p> <br/> - Common Data Structures and Functions.</p>
 <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>Globus Callback Globus Callback Function Interface. Globus Error API Globus Error API. FIFO Queue FIFO Queue Implementation. Handle Table for Reference Counting Data Handle Table for Reference Counting Data. Hash Table Hash Table. Linked List Linked List. Memory Pool Memory Pool. Module Activation Management Module Activation Management. Priority Queue Priority Queue. Threading Portable Thread Abstraction. Thread Pooling Thread Pooling. URL String Parser URL String Parser. Globus UUID Generator UUID Generator.</p><h3>Macros</h3><pre><code>#define GLOBUS_COMMON_MODULE (&amp;globus_i_common_module)
Globus Common Module Descriptor. #define GLOBUS_TILDE_EXPAND
Expand ~. #define GLOBUS_TILDE_USER_EXPAND
Expand ~user. #define GLOBUS_TRUE 1
True value for globus_bool_t. #define GLOBUS_FALSE 0
False value for globus_bool_t. #define GLOBUS_SUCCESS 0
Generic success result
Most Globus API functions return this value to indicate success, or some error constant or globus_result_t to indicate an error. " #define GLOBUS_FAILURE -1
Generic failure result</code></pre><p>Some Globus API functions without good error handling return this value to indicate some undetermined error occurred. "</p><h3>Typedefs</h3><pre><code>typedef size_t globus_size_t
Standard size of memory object
The globus_size_t is the size of a memory object. It is identical to size_t in all cases and doesn't need to be used ever. " typedef socklen_t globus_socklen_t
Size of a socket length parameter. typedef unsigned char globus_byte_t
Unsigned byte datatype
This is used for byte-addressable arrays of arbitrary data which is not subject to sign extension. " typedef int globus_bool_t
Boolean type. typedef uint32_t globus_result_t</code></pre><h3>Functions</h3><p>globus_result_t globus_eval_path (const char *pathstring, char **bufp) int globus_tilde_expand (unsigned long options, globus_bool_t url_form, char *inpath, char **outpath) Expand ~ and/or ~user in path strings.</p><h2>Detailed Description</h2>
<p>Common Data Structures and Functions.</p>

 <h2>Container Data Types</h2>
<ul> <li><b>Linked List</b></li> <li><b>FIFO Queue</b></li> <li><b>Handle Table for Reference Counting Data</b></li> <li><b>Hash Table</b></li> <li><b>Priority Queue</b></li>
</ul> <h2>Common Runtime Components</h2>
<ul> <li><b>Threading</b></li> <li><b>Globus Callback</b></li> <li><b>Memory Pool</b></li> <li><b>Module Activation Management</b></li>
</ul> <h2>Error Handling</h2>
<dl> 
<dt>•</dt> 
<dd><b>Globus Error API</b></dd>
</dl> <h2>Miscellaneous Utilities</h2>
<ul> <li><b>Globus UUID Generator</b></li> <li><b>URL String Parser</b></li>
</ul> <h2>Typedef Documentation</h2> <h3>typedef int <b>globus_bool_t</b></h3>
<p>Boolean type. Set values to either the constant GLOBUS_TRUE and GLOBUS_FALSE</p> <h3>typedef uint32_t <b>globus_result_t</b></h3>
<p>Weak pointer to a Globus Error object, or the special value GLOBUS_SUCCESS</p> <h3>typedef socklen_t <b>globus_socklen_t</b></h3>
<p>Size of a socket length parameter. The <b>globus_socklen_t</b> type is part of the POSIX socket interface and is also available in winsock2.h. In older UNIX implementations, this was variously a size_t or an int.</p> <h2>Function Documentation</h2> <h3><b>globus_result_t</b> globus_eval_path (const char * pathstring, char ** bufp)</h3>
<p><b>Parameters</b></p>
<p><i>pathstring</i> A string containing any number of variable path references using the syntax ${PATH-NAME} Supported path elements are</p><ul> <li>prefix</li> <li>exec_prefix</li> <li>sbindir</li> <li>bindir</li> <li>libdir</li> <li>libexecdir</li> <li>includedir</li> <li>datarootdir</li> <li>datadir</li> <li>mandir</li> <li>sysconfdir</li> <li>sharedstatedir</li> <li>localstatedir</li> <li>perlmoduledir These strings are based on the parameters passed to this package configure script, but modified so that if GLOBUS_LOCATION is set in the environment, it is used instead of the configured path.</li>
</ul>
<p><i>bufp</i> Pointer to be set to a newly allocated string that has recursively resolved all substitution paths.</p> <h3>int globus_tilde_expand (unsigned long options, <b>globus_bool_t</b> url_form, char * inpath, char ** outpath)</h3>
<p>Expand ~ and/or ~user in path strings. Expand the leading ~ (or ~user) characters from inpath to the home directory path of the current user (or user specified in ~user); the result is stored in a newly allocated buffer *outpath (which will need to be freed by a call to globus_free.) The string following the ~/or ~user/ is copied verbatim to the output string.</p>

<p><b>Parameters</b></p>
<p><i>options</i> The expansion is conditioned by the options as defined in <b>globus_tilde_expand.h</b>:</p><ul> <li>GLOBUS_TILDE_EXPAND: expand ~</li> <li>GLOBUS_TILDE_USER_EXPAND: expand ~user Otherwise, the corresponding form is not expanded (just copied int the output path)</li>
</ul>
<p><i>url_form</i> True if the inpath follows an URL format (/~) Used when expanding an url (for : &lt;scheme&gt;://host[:port][/path] were /path can be of the form /~[user][/...]. Otherwise, the form ~[user][/...] is expected. <br/> <i>inpath</i> Input string to expand. <br/> <i>outpath</i> Output string; Need to be freed when not used anymore.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>

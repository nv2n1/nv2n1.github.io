---
title: "uil(3)"
name: "uil"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uil/"
description: "Uil – Invokes the UIL compiler from within an application \"Uil\" \"uil functions\" \"Uil\" \"uil compiler\""
---

<p><b>Uil</b> – Invokes the UIL compiler from within an application &quot;Uil&quot; &quot;uil functions&quot; &quot;Uil&quot; &quot;uil compiler&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;uil/UilDef.h&gt;
Uil_status_type Uil(
Uil_command_type *command_desc,
Uil_compile_desc_type **compile_desc,
Uil_continue_type (*message_cb) (),
char *message_data,
Uil_continue_type (*status_cb) (),
char *status_data);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>Uil</b> function provides a callable entry point for the UIL compiler. The <b>Uil</b> callable interface can be used to process a UIL source file and to generate UID files, as well as return a detailed description of the UIL source module in the form of a symbol table (parse tree).</p>
<dl> 
<dt><i>command_desc</i></dt> 
<dd>Specifies the <b>uil</b> command line.</dd> 
<dt><i>compile_desc</i></dt> 
<dd>Returns the results of the compilation.</dd> 
<dt><i>message_cb</i></dt> 
<dd>Specifies a callback function that is called when the compiler encounters errors in the UIL source.</dd> 
<dt><i>message_data</i></dt> 
<dd>Specifies user data that is passed to the message callback function (<i>message_cb)</i>. Note that this argument is not interpreted by UIL, and is used exclusively by the calling application.</dd> 
<dt><i>status_cb</i></dt> 
<dd>Specifies a callback function that is called to allow X applications to service X events such as updating the screen. This function is called at various check points, which have been hard coded into the UIL compiler. The <i>status_update_delay</i> argument in <i>command_desc</i> specifies the number of check points to be passed before the <i>status_cb</i> function is invoked.</dd> 
<dt><i>status_data</i></dt> 
<dd>Specifies user data that is passed to the status callback function (<i>status_cb).</i> Note that this argument is not interpreted by the UIL compiler and is used exclusively by the calling application.</dd>
</dl>
<p>Following are the data structures <b>Uil_command_type</b> and <b>Uil_compile_desc_type</b>:</p>

<pre>typedef struct Uil_command_type {
char *source_file;
    /* single source to compile */
char *resource_file; /* name of output file */
char *listing_file; /* name of listing file */
unsigned int *include_dir_count;
    /* number of dirs. in include_dir */
char *((*include_dir) []);
    /* dir. to search for include files */
unsigned listing_file_flag: 1;
    /* produce a listing */
unsigned resource_file_flag: 1;
    /* generate UID output */
unsigned machine_code_flag: 1;
    /* generate machine code */
unsigned report_info_msg_flag: 1;
    /* report info messages */
unsigned report_warn_msg_flag: 1;
    /* report warnings */
unsigned parse_tree_flag: 1;
    /* generate parse tree */
unsigned int status_update_delay;
    /* number of times a status point is */
    /* passed before calling status_cb */
    /* function 0 means called every time */
char *database;
    /* name of database file */
unsigned database_flag: 1;
    /* read a new database file */
unsigned use_setlocale_flag: 1;
    /* enable calls to setlocale */
};
typedef struct Uil_compile_desc_type {
unsigned int compiler_version;
    /* version number of compiler */
unsigned int data_version;
    /* version number of structures */
char *parse_tree_root; /* parse tree output */
unsigned int message_count [Uil_k_max_status+1];
/* array of severity counts */
};</pre>
<p>Following is a description of the message callback function specified by <i>message_cb</i>:</p>

<pre>Uil_continue_type (<i>*message_cb</i>) (<i>message_data, message_number, severity, msg_buffer,</i>
<i>src_buffer, ptr_buffer, loc_buffer, message_count</i>)
        char <i>*message_data</i>;
        int <i>message_number</i>;
        int <i>severity</i>;
        char <i>*msg_buffer</i>, <i>*src_buffer</i>;
        char <i>*ptr_buffer</i>, <i>*loc_buffer</i>;
        int <i>message_count</i>[];</pre>
<p>This function specifies a callback function that UIL invokes instead of printing an error message when the compiler encounters an error in the UIL source. The callback should return one of the following values:</p>
<dl> 
<dt><b>Uil_k_terminate</b></dt> 
<dd>Terminate processing of the source file</dd> 
<dt><b>Uil_k_continue</b></dt> 
<dd>Continue processing the source file</dd>
</dl>
<p>The arguments are</p>
<dl> 
<dt><i>message_data</i></dt> 
<dd>Data supplied by the application as the <i>message_data</i> argument to the <b>Uil</b> function. UIL does not interpret this data in any way; it just passes it to the callback.</dd> 
<dt><i>message_number</i></dt> 
<dd>An index into a table of error messages and severities for internal use by UIL.</dd> 
<dt><i>severity</i></dt> 
<dd>An integer that indicates the severity of the error. The possible values are the status constants returned by the <b>Uil</b> function. See <b>Return Value</b> for more information.</dd> 
<dt><i>msg_buffer</i></dt> 
<dd>A string that describes the error.</dd> 
<dt><i>src_buffer</i></dt> 
<dd>A string consisting of the source line where the error occurred. This string is not always available. In this case, the argument is NULL.</dd> 
<dt><i>ptr_buffer</i></dt> 
<dd>A string consisting of whitespace and a printing character in the character position corresponding to the column of the source line where the error occurred. This string may be printed beneath the source line to provide a visual indication of the column where the error occurred. This string is not always available. In this case, the argument is NULL.</dd> 
<dt><i>loc_buffer</i></dt> 
<dd>A string identifying the line number and file of the source line where the error occurred. This is not always available; the argument is then NULL.</dd> 
<dt><i>message_count</i></dt> 
<dd>An array of integers containing the number of diagnostic messages issued thus far for each severity level. To find the number of messages issued for the current severity level, use the <i>severity</i> argument as the index into this array.</dd>
</dl>
<p>Following is a description of the status callback function specified by <i>status_cb</i>:</p>

<pre>Uil_continue_type (<i>*status_cb</i>) (<i>status_data, percent_complete,</i>
<i>        lines_processed, current_file, message_count</i>)
        char <i>*status_data</i>;
        int <i>percent_complete</i>;
        int <i>lines_processed</i>;
        char <i>*current_file</i>;
        int <i>message_count</i>[];</pre>
<p>This function specifies a callback function that is invoked to allow X applications to service X events such as updating the screen. The callback should return one of the following values:</p>
<dl> 
<dt><b>Uil_k_terminate</b></dt> 
<dd>Terminate processing of the source file</dd> 
<dt><b>Uil_k_continue</b></dt> 
<dd>Continue processing the source file</dd>
</dl>
<p>The arguments are</p>
<dl> 
<dt><i>status_data</i></dt> 
<dd>Data supplied by the application as the <i>status_data</i> argument to the <b>Uil</b> function. UIL does not interpret this data in any way; it just passes it to the callback.</dd> 
<dt><i>percent_complete</i></dt> 
<dd>An integer indicating what percentage of the current source file has been processed so far.</dd> 
<dt><i>lines_processed</i></dt> 
<dd>An integer indicating how many lines of the current source file have been read so far.</dd> 
<dt><i>current_file</i></dt> 
<dd>A string containing the pathname of the current source file.</dd> 
<dt><i>message_count</i></dt> 
<dd>An array of integers containing the number of diagnostic messages issued thus far for each severity level. To find the number of messages issued for a given severity level, use the severity level as the index into this array. The possible severity levels are the status constants returned by the <b>Uil</b> function. See <b>Return Value</b> for more information.</dd>
</dl> <h2>RETURN</h2>
<p>This function returns one of the following status return constants:</p>
<dl> 
<dt><b>Uil_k_success_status</b></dt> 
<dd>The operation succeeded.</dd> 
<dt><b>Uil_k_info_status</b></dt> 
<dd>The operation succeeded. An informational message is returned.</dd> 
<dt><b>Uil_k_warning_status</b></dt> 
<dd>The operation succeeded. A warning message is returned.</dd> 
<dt><b>Uil_k_error_status</b></dt> 
<dd>The operation failed due to an error.</dd> 
<dt><b>Uil_k_severe_status</b></dt> 
<dd>The operation failed due to an error.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-uildumpsymboltable/">UilDumpSymbolTable</a></b>(3) and <b><a href="/docs/linux/man/1-uil/">uil</a></b>(1).</p>

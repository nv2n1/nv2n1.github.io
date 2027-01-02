---
title: "libeconf(3)"
name: "libeconf"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libeconf/"
description: "include/libeconf.h – Public API for the econf library. include/libeconf_ext.h – Public extended API for the econf library."
---

<p>include/libeconf.h – Public API for the econf library. <br/> include/libeconf_ext.h - Public extended API for the econf library.</p>
 <h2>DESCRIPTION</h2>
<p><b>libeconf</b> is a highly flexible and configurable library to parse and manage key=value configuration files. <br/> It reads configuration file snippets from different directories and builds the final configuration file for the application from it.</p>
<p>The first file is the vendor provided configuration file places in /usr/&lt;vendordir&gt;/&lt;project&gt;. Optionally, /run/&lt;project&gt; is also supported for ephemeral overrides.</p>
<p>Defining &lt;project&gt; sub directory is optional.</p>
<p>There are two methods of overriding this vendor settings: Copy the file from /usr/&lt;vendordir&gt;/&lt;project&gt; to /etc/&lt;project&gt; and modify the settings (see <b>Example 1</b>).</p>
<p>Alternatively, a directory named &lt;file&gt;.&lt;suffix&gt;.d/ within /etc/&lt;project&gt; can be created, with drop-in files in the form &lt;name&gt;.&lt;suffix&gt; (see <b>Example 2</b>).</p>
<p>These files contain only the changes of the specific settings the user is interested in. <br/> There can be several such drop-in files, they are processed in lexicographic order of their filename.</p>
<p>The first method is useful to override the complete configuration file with an own one, the vendor supplied configuration is ignored.</p>
<p>So, if /etc/&lt;project&gt;/&lt;example&gt;.&lt;suffix&gt; exists, /usr/&lt;vendor&gt;/&lt;project&gt;/&lt;example&gt;.&lt;suffix&gt; and /run/&lt;project&gt;/&lt;example&gt;.&lt;suffix&gt; will not be read. <br/> The disadvantage is, that changes of the vendor configuration file, due e.g. an package update, are ignored and the user has to manually merge them.</p>
<p>The other method will continue to use /usr/&lt;vendor&gt;/&lt;project&gt;/&lt;example&gt;.&lt;suffix&gt; as base configuration file and merge all changes from /etc/&lt;project&gt;/&lt;example&gt;.&lt;suffix&gt;.d/*.&lt;suffix&gt;. <br/> So the user will automatically get improvements of the vendor, with the drawback, that they could be incompatible with the user made changes. <br/> If there is a file with the same name in /usr/&lt;vendor&gt;/&lt;project&gt;/&lt;example&gt;.&lt;suffix&gt;.d/ and in /etc/&lt;project&gt;/&lt;example&gt;.&lt;suffix&gt;.d/*.&lt;suffix&gt;., the file in /usr/&lt;project&gt;/&lt;vendor&gt;/&lt;example&gt;.&lt;suffix&gt;.d/ will completely ignored. <br/> To disable a configuration file supplied by the vendor, the recommended way is to place a symlink to /dev/null in the configuration directory in /etc/&lt;project&gt;/, with the same filename as the vendor configuration file.</p>
<p>Optionally, schemes with only drop-ins and without a ‘main’ configuration file will be supported too. In such schemes many drop-ins are loaded from a common directory in each hierarchy. For example, /usr/lib/&lt;project&gt;.d/*, /run/&lt;project&gt;.d/* and /etc/&lt;project&gt;.d/c.conf are all loaded and parsed in this scheme.</p>
 <h3>Example 1</h3>
<p>If a /etc/&lt;example&gt;.&lt;suffix&gt; file exists:</p>
<p>* /etc/&lt;example&gt;.&lt;suffix&gt;</p>
<p>* /usr/&lt;vendor&gt;/&lt;project&gt;/&lt;example&gt;.&lt;suffix&gt;.d/*.&lt;suffix&gt;</p>
<p>* /run/&lt;project&gt;/&lt;example&gt;.&lt;suffix&gt;.d/*.&lt;suffix&gt;</p>
<p>* /etc/&lt;project&gt;/&lt;example&gt;.&lt;suffix&gt;.d/*.&lt;suffix&gt;</p>
 <h3>Example 2</h3>
<p>The list of files and directories read if **no** /etc/&lt;example&gt;.&lt;suffix&gt; file exists:</p>
<p>* /usr/&lt;vendor&gt;/&lt;project&gt;/&lt;example&gt;.&lt;suffix&gt; if no /run/&lt;project&gt;/&lt;example&gt;.&lt;suffix&gt; exist</p>
<p>* /usr/&lt;vendor&gt;/&lt;project&gt;/&lt;example&gt;.&lt;suffix&gt;.d/*.&lt;suffix&gt;</p>
<p>* /run/&lt;project&gt;/&lt;example&gt;.&lt;suffix&gt;.d/*.&lt;suffix&gt;</p>
<p>* /etc/&lt;project&gt;/&lt;example&gt;.&lt;suffix&gt;.d/*.&lt;suffix&gt;</p>
 <h3>UAPI Configuration Files Specification</h3>
<p>The libeconf library fulfills all requirements defined by the Linux Userspace API (UAPI) Group chapter &quot;Configuration Files Specification&quot;. <br/> See: https://uapi-group.org/specifications/specs/configuration_files_specification/</p>
 <h3>Bindings</h3>
<p><b>Python</b> Documentation: <i>https://github.com/openSUSE/libeconf/blob/master/bindings/python3/docs/python-libeconf.3</i></p>
<p><b>C#</b> Documentation: <i>https://github.com/openSUSE/libeconf/blob/master/bindings/csharp/docs/README.md</i></p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdbool.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdlib.h&gt;
#include 'libeconf.h'
#include 'libeconf_ext.h'</code></pre><h3>Typedefs</h3><pre><code>typedef enum econf_err econf_err
typedef struct econf_file econf_file
typedef struct econf_ext_value econf_ext_value</code></pre><h3>Enumerations</h3><p>enum econf_err { ECONF_SUCCESS = 0, ECONF_ERROR = 1, ECONF_NOMEM = 2, ECONF_NOFILE = 3, ECONF_NOGROUP = 4, ECONF_NOKEY = 5, ECONF_EMPTYKEY = 6, ECONF_WRITEERROR = 7, ECONF_PARSE_ERROR = 8, ECONF_MISSING_BRACKET = 9, ECONF_MISSING_DELIMITER = 10, ECONF_EMPTY_SECTION_NAME = 11, ECONF_TEXT_AFTER_SECTION = 12, ECONF_FILE_LIST_IS_NULL = 13, ECONF_WRONG_BOOLEAN_VALUE = 14, ECONF_KEY_HAS_NULL_VALUE = 15, ECONF_WRONG_OWNER = 16, ECONF_WRONG_GROUP = 17, ECONF_WRONG_FILE_PERMISSION = 18, ECONF_WRONG_DIR_PERMISSION = 19, ECONF_ERROR_FILE_IS_SYM_LINK = 20, ECONF_PARSING_CALLBACK_FAILED = 21, ECONF_ARGUMENT_IS_NULL_VALUE = 22, ECONF_OPTION_NOT_FOUND = 23, ECONF_VALUE_CONVERSION_ERROR = 24 } libeconf error codes</p><h3>Functions</h3><p>econf_err econf_readConfig (econf_file **key_file, const char *project, const char *usr_subdir, const char *config_name, const char *config_suffix, const char *delim, const char *comment) Evaluating key/values of a given configuration by reading and merging all needed/available files in three different directories (normally in /usr/share, /run and /etc). econf_err econf_readConfigWithCallback (econf_file **key_file, const char *project, const char *usr_subdir, const char *config_name, const char *config_suffix, const char *delim, const char *comment, bool (*callback)(const char *filename, const void *data), const void *callback_data) Has the same functionality like econf_readConfig. The user can additionally define a callback in order e.g. to check all parsed file. econf_err econf_readFile (econf_file **result, const char *file_name, const char *delim, const char *comment) Process the file of the given file_name and save its contents into key_file object. econf_err econf_readFileWithCallback (econf_file **result, const char *file_name, const char *delim, const char *comment, bool (*callback)(const char *filename, const void *data), const void *callback_data) Has the same functionality like econf_readFile. The user can additionally define a callback in order to check the parsed file. econf_err econf_mergeFiles (econf_file **merged_file, econf_file *usr_file, econf_file *etc_file) Merge the contents of two key_files objects. econf_err econf_newKeyFile (econf_file **result, char delimiter, char comment) Create a new econf_file object. econf_err econf_newIniFile (econf_file **result) Create a new econf_file object in IniFile format. econf_err econf_writeFile (econf_file *key_file, const char *save_to_dir, const char *file_name) Write content of an econf_file struct to specified location. char * econf_getPath (econf_file *kf) Evaluating path name of the regarding configuration file. econf_err econf_getGroups (econf_file *kf, size_t *length, char ***groups) Evaluating all group entries. econf_err econf_getKeys (econf_file *kf, const char *group, size_t *length, char ***keys) Evaluating all keys. econf_err econf_getIntValue (econf_file *kf, const char *group, const char *key, int32_t *result) Evaluating int32 value for given group/key. econf_err econf_getInt64Value (econf_file *kf, const char *group, const char *key, int64_t *result) Evaluating int64 value for given group/key. econf_err econf_getUIntValue (econf_file *kf, const char *group, const char *key, uint32_t *result) Evaluating uint32 value for given group/key. econf_err econf_getUInt64Value (econf_file *kf, const char *group, const char *key, uint64_t *result) Evaluating uint64 value for given group/key. econf_err econf_getFloatValue (econf_file *kf, const char *group, const char *key, float *result) Evaluating float value for given group/key. econf_err econf_getDoubleValue (econf_file *kf, const char *group, const char *key, double *result) Evaluating double value for given group/key. econf_err econf_getStringValue (econf_file *kf, const char *group, const char *key, char **result) Evaluating string value for given group/key. econf_err econf_getBoolValue (econf_file *kf, const char *group, const char *key, bool *result) Evaluating bool value for given group/key. econf_err econf_getIntValueDef (econf_file *kf, const char *group, const char *key, int32_t *result, const int32_t def) Evaluating int32 value for given group/key. econf_err econf_getInt64ValueDef (econf_file *kf, const char *group, const char *key, int64_t *result, const int64_t def) Evaluating int64 value for given group/key. econf_err econf_getUIntValueDef (econf_file *kf, const char *group, const char *key, uint32_t *result, const uint32_t def) Evaluating uint32 value for given group/key. econf_err econf_getUInt64ValueDef (econf_file *kf, const char *group, const char *key, uint64_t *result, const uint64_t def) Evaluating uint64 value for given group/key. econf_err econf_getFloatValueDef (econf_file *kf, const char *group, const char *key, float *result, const float def) Evaluating float value for given group/key. econf_err econf_getDoubleValueDef (econf_file *kf, const char *group, const char *key, double *result, const double def) Evaluating double value for given group/key. econf_err econf_getStringValueDef (econf_file *kf, const char *group, const char *key, char **result, const char *def) Evaluating string value for given group/key. econf_err econf_getBoolValueDef (econf_file *kf, const char *group, const char *key, bool *result, const bool def) Evaluating bool value for given group/key. econf_err econf_setIntValue (econf_file *kf, const char *group, const char *key, int32_t value) Set int32 value for given group/key. econf_err econf_setInt64Value (econf_file *kf, const char *group, const char *key, int64_t value) Set int64 value for given group/key. econf_err econf_setUIntValue (econf_file *kf, const char *group, const char *key, uint32_t value) Set uint32 value for given group/key. econf_err econf_setUInt64Value (econf_file *kf, const char *group, const char *key, uint64_t value) Set uint64 value for given group/key. econf_err econf_setFloatValue (econf_file *kf, const char *group, const char *key, float value) Set float value for given group/key. econf_err econf_setDoubleValue (econf_file *kf, const char *group, const char *key, double value) Set double value for given group/key. econf_err econf_setStringValue (econf_file *kf, const char *group, const char *key, const char *value) Set string value for given group/key. econf_err econf_setBoolValue (econf_file *kf, const char *group, const char *key, const char *value) Set bool value for given group/key. const char * econf_errString (const econf_err error) Convert an econf_err type to a string. void econf_errLocation (char **filename, uint64_t *line_nr) Info about where the error has happened. void econf_freeArray (char **array) Free an array of type char** created by econf_getGroups() or econf_getKeys(). void econf_freeArrayp (char ***array) Free an array of type char*** by using e.g. __attribute__ in the declaration. void econf_freeFile (econf_file **key_file) Free memory allocated by e.g. econf_readConfig. RI "void econf_freeFilep (econf_file *key_file)" Free memory allocated by e.g. econf_readConfig by using __attribute__ in the declaration. char econf_comment_tag (econf_file *key_file) Returns the comment character tag of the given econf_file object. char econf_delimiter_tag (econf_file *key_file) Returns the delimiter character of the given econf_file object. void econf_set_comment_tag (econf_file *key_file, const char comment) Set the comment character tag of the given econf_file object. void econf_set_delimiter_tag (econf_file *key_file, const char delimiter) Set the delimiter character of the given econf_file object. econf_err econf_getExtValue (econf_file *kf, const char *group, const char *key, econf_ext_value **result) Evaluating more information for given group/key. econf_err econf_setExtValue (econf_file *kf, const char *group, const char *key, econf_ext_value *value) Setting more information (e.g. comments) for given group/key. void econf_freeExtValue (econf_ext_value *to_free) Free an complete econf_ext_value struct. econf_err econf_set_conf_dirs (const char **dir_postfix_list) Set a list of directory structures (with order) which describes the directories in which the files have to be parsed.</p><h2>Detailed Description</h2>
<p>Public API for the econf library.</p>

<p>Definition in file <b>libeconf.h</b> and <b>libeconf_ext.h</b>.</p>
 <h2>Typedef Documentation</h2> <h3>typedef struct <b>econf_file</b> <b>econf_file</b></h3>
<p>Container which includes all information about the configuration file(s).</p> <h3>typedef struct <b>econf_ext_value</b> <b>econf_ext_value</b></h3><p>char ** <b>values</b> <br/> Values of a given key in form of an string array. char * <b>file</b> <br/> Path of the configuration file where this value has been read. uint64_t <b>line_number</b> <br/> Line number of the configuration key/value. char * <b>comment_before_key</b> <br/> Comment before the key/value entry. char * <b>comment_after_value</b> <br/> Comment after the value entry. <br/>
</p>

 <h2>Enumeration Type Documentation</h2> <h3>enum <b>econf_err</b></h3>
<p>libeconf error codes</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b></b><i>ECONF_SUCCESS </i><b></b><i></i></dt> 
<dd>General purpose success code.</dd> 
<dt><b></b><i>ECONF_ERROR </i><b></b><i></i></dt> 
<dd>Generic Error.</dd> 
<dt><b></b><i>ECONF_NOMEM </i><b></b><i></i></dt> 
<dd>Out of memory.</dd> 
<dt><b></b><i>ECONF_NOFILE </i><b></b><i></i></dt> 
<dd>Config file not found.</dd> 
<dt><b></b><i>ECONF_NOGROUP </i><b></b><i></i></dt> 
<dd>Group not found.</dd> 
<dt><b></b><i>ECONF_NOKEY </i><b></b><i></i></dt> 
<dd>Key not found.</dd> 
<dt><b></b><i>ECONF_EMPTYKEY </i><b></b><i></i></dt> 
<dd>Key has empty value.</dd> 
<dt><b></b><i>ECONF_WRITEERROR </i><b></b><i></i></dt> 
<dd>Error creating or writing to a file.</dd> 
<dt><b></b><i>ECONF_PARSE_ERROR </i><b></b><i></i></dt> 
<dd>General syntax error in input file.</dd> 
<dt><b></b><i>ECONF_MISSING_BRACKET </i><b></b><i></i></dt> 
<dd>Missing closing section bracket.</dd> 
<dt><b></b><i>ECONF_MISSING_DELIMITER </i><b></b><i></i></dt> 
<dd>Missing delimiter.</dd> 
<dt><b></b><i>ECONF_EMPTY_SECTION_NAME </i><b></b><i></i></dt> 
<dd>Empty section name.</dd> 
<dt><b></b><i>ECONF_TEXT_AFTER_SECTION </i><b></b><i></i></dt> 
<dd>Text after section.</dd> 
<dt><b></b><i>ECONF_FILE_LIST_IS_NULL </i><b></b><i></i></dt> 
<dd>Parsed file list is NULL.</dd> 
<dt><b></b><i>ECONF_WRONG_BOOLEAN_VALUE </i><b></b><i></i></dt> 
<dd>Wrong boolean value (1/0 true/false yes/no)</dd> 
<dt><b></b><i>ECONF_KEY_HAS_NULL_VALUE </i><b></b><i></i></dt> 
<dd>Given key has NULL value.</dd> 
<dt><b></b><i>ECONF_WRONG_OWNER </i><b></b><i></i></dt> 
<dd>File has wrong owner.</dd> 
<dt><b></b><i>ECONF_WRONG_GROUP </i><b></b><i></i></dt> 
<dd>File has wrong group.</dd> 
<dt><b></b><i>ECONF_WRONG_FILE_PERMISSION </i><b></b><i></i></dt> 
<dd>File has wrong file permissions.</dd> 
<dt><b></b><i>ECONF_WRONG_DIR_PERMISSION </i><b></b><i></i></dt> 
<dd>File has wrong dir permissions.</dd> 
<dt><b></b><i>ECONF_ERROR_FILE_IS_SYM_LINK </i><b></b><i></i></dt> 
<dd>File is a sym link which is not permitted.</dd> 
<dt><b></b><i>ECONF_PARSING_CALLBACK_FAILED </i><b></b><i></i></dt> 
<dd>User defined parsing callback has failed.</dd> 
<dt><b></b><i>ECONF_ARGUMENT_IS_NULL_VALUE </i><b></b><i></i></dt> 
<dd>Given argument is NULL.</dd> 
<dt><b></b><i>ECONF_OPTION_NOT_FOUND </i><b></b><i></i></dt> 
<dd>Given option not found.</dd> 
<dt><b></b><i>ECONF_VALUE_CONVERSION_ERROR </i><b></b><i></i></dt> 
<dd>Value cannot be converted.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>Read/Write configuration files:</b></p>
<p>econf_readConfig(3), econf_readConfigWithCallback(3), econf_readFile(3), econf_readFileWithCallback(3), econf_mergeFiles(3), econf_writeFile(3)</p>

<p><b>get/set key/value:</b></p>
<p>econf_getKeys(3), econf_getGroups(3)</p>
<p>econf_getBoolValue(3), econf_getBoolValueDef(3), econf_getDoubleValue(3), econf_getDoubleValueDef(3), econf_getExtValue(3), econf_getFloatValue(3), econf_getFloatValueDef(3), econf_getInt64Value(3), econf_getInt64ValueDef(3), econf_getIntValue(3), econf_getIntValueDef(3), econf_getPath(3), econf_getStringValue(3), econf_getStringValueDef(3), econf_getUInt64Value(3), econf_getUInt64ValueDef(3), econf_getUIntValue(3), econf_getUIntValueDef(3)</p>
<p>econf_setBoolValue(3) econf_setDoubleValue(3), econf_setExtValue(3), econf_setFloatValue(3), econf_setInt64Value(3), econf_setIntValue(3), econf_setStringValue(3), econf_setUInt64Value(3)</p>

<p><b>Initialization:</b></p>
<p>econf_newIniFile(3), econf_newKeyFile(3)</p>

<p><b>Freeing:</b></p>
<p>econf_freeArray(3), econf_freeExtValue(3), econf_freeFile(3)</p>

<p><b>General setup:</b></p>
<p>econf_comment_tag(3), econf_set_comment_tag(3), econf_delimiter_tag(3), econf_set_delimiter_tag(3), econf_set_conf_dirs(3)</p>

<p><b>Error handling:</b></p>
<p>econf_errLocation(3), econf_errString(3)</p>

<p><b>Tools</b>:</p>
<p>econftool(3)</p>

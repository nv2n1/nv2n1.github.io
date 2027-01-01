---
title: "confuse.h(3)"
name: "confuse-h"
section: "3"
letter: "c"
url: "/docs/linux/man/3-confuse-h/"
description: "confuse.h – A configuration file parser library."
---

<p>confuse.h – A configuration file parser library.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
#include &lt;stdarg.h&gt;
#include &lt;stdint.h&gt;</code></pre><h3>Data Structures</h3><p>struct cfg_t Data structure holding information about a section". union cfg_value_t Data structure holding the value of a fundamental option value. union cfg_simple_t Data structure holding the pointer to a user provided variable defined with CFG_SIMPLE_*. struct cfg_defvalue_t Data structure holding the default value given by the initialization macros. struct cfg_opt_t Data structure holding information about an option.</p><h3>Macros</h3><pre><code>#define CFGF_NONE (0)
Flags. #define CFGF_MULTI (1 &lt;&lt; 0)
option may be specified multiple times (only applies to sections) #define CFGF_LIST (1 &lt;&lt; 1)
option is a list #define CFGF_NOCASE (1 &lt;&lt; 2)
configuration file is case insensitive #define CFGF_TITLE (1 &lt;&lt; 3)
option has a title (only applies to sections) #define CFGF_NODEFAULT (1 &lt;&lt; 4)
option has no default value #define CFGF_NO_TITLE_DUPES (1 &lt;&lt; 5)
multiple section titles must be unique (duplicates raises an error, only applies to sections) #define CFGF_RESET (1 &lt;&lt; 6)
used internally to clear an option's values before (re)setting #define CFGF_DEFINIT (1 &lt;&lt; 7)
used internally, the option's default value has been initialized #define CFGF_IGNORE_UNKNOWN (1 &lt;&lt; 8)
ignore unknown options in configuration files #define CFGF_DEPRECATED (1 &lt;&lt; 9)
option is deprecated and should be ignored. #define CFGF_DROP (1 &lt;&lt; 10)
option should be dropped after parsing #define CFGF_COMMENTS (1 &lt;&lt; 11)
Enable option annotation/comments support. #define CFGF_MODIFIED (1 &lt;&lt; 12)
option has been changed from its default value #define CFGF_KEYSTRVAL (1 &lt;&lt; 13)
section has free-form key=value string options created when parsing file #define CFGF_USE_INCLUDE_FUNCTION (1 &lt;&lt; 14)
add an include() function to the section's options #define CFGF_JSON_LISTS (1 &lt;&lt; 15)
accept and print JSON-style [ ] as an alternative to { } for lists #define CFG_SUCCESS 0
Success, all OK (POSIX '0'). #define CFG_FAIL -1
Generic failure. #define CFG_FILE_ERROR -1
Error opening the configuration file. #define CFG_PARSE_ERROR 1
Error parsing the configuration. #define CFG_STR(name, def, flags)
Initialize a string option. #define CFG_RAWSEC(_name, _flags)
Initialize a raw section option. #define CFG_STR_LIST(name, def, flags)
Initialize a string list option. #define CFG_STR_CB(name, def, flags, cb)
Initialize a string option with a value parsing callback. #define CFG_STR_LIST_CB(name, def, flags, cb)
Initialize a string list option with a value parsing callback. #define CFG_SIMPLE_STR(name, svalue)
Initialize a simple"stringoption. #define CFG_INT(name, def, flags)
Initialize an integer option. #define CFG_INT_LIST(name, def, flags)
Initialize an integer list option. #define CFG_INT_CB(name, def, flags, cb)
Initialize an integer option with a value parsing callback. #define CFG_INT_LIST_CB(name, def, flags, cb)
Initialize an integer list option with a value parsing callback. #define CFG_SIMPLE_INT(name, svalue)
Initialize a simple"integeroption(seedocumentationforCFG_SIMPLE_STRformoreinformation). #define CFG_INT64(name, def, flags)
Initialize a 64-bit signed integer option. #define CFG_INT64_LIST(name, def, flags)
Initialize a 64-bit signed integer list option. #define CFG_INT64_CB(name, def, flags, cb)
Initialize a 64-bit signed integer option with a parsing callback. #define CFG_INT64_LIST_CB(name, def, flags, cb)
Initialize a 64-bit signed integer list option with a parsing callback. #define CFG_SIMPLE_INT64(name, svalue)
Initialize a simple"64-bitsignedintegeroption,svalueisanint64_t*. #define CFG_UINT32(name, def, flags)
Initialize a 32-bit unsigned integer option. #define CFG_UINT32_LIST(name, def, flags)
Initialize a 32-bit unsigned integer list option. #define CFG_UINT32_CB(name, def, flags, cb)
Initialize a 32-bit unsigned integer option with a parsing callback. #define CFG_UINT32_LIST_CB(name, def, flags, cb)
Initialize a 32-bit unsigned integer list option with a parsing callback. #define CFG_SIMPLE_UINT32(name, svalue)
Initialize a simple"32-bitunsignedintegeroption,svalueisauint32_t*. #define CFG_UINT64(name, def, flags)
Initialize a 64-bit unsigned integer option. #define CFG_UINT64_LIST(name, def, flags)
Initialize a 64-bit unsigned integer list option. #define CFG_UINT64_CB(name, def, flags, cb)
Initialize a 64-bit unsigned integer option with a parsing callback. #define CFG_UINT64_LIST_CB(name, def, flags, cb)
Initialize a 64-bit unsigned integer list option with a parsing callback. #define CFG_SIMPLE_UINT64(name, svalue)
Initialize a simple"64-bitunsignedintegeroption,svalueisauint64_t*. #define CFG_INT8(name, def, flags)
Initialize an 8-bit signed integer option. #define CFG_INT8_LIST(name, def, flags)
Initialize an 8-bit signed integer list option. #define CFG_INT8_CB(name, def, flags, cb)
Initialize an 8-bit signed integer option with a parsing callback. #define CFG_INT8_LIST_CB(name, def, flags, cb)
Initialize an 8-bit signed integer list option with a parsing callback. #define CFG_SIMPLE_INT8(name, svalue)
Initialize a simple"8-bitsignedintegeroption,svalueisanint8_t*. #define CFG_INT16(name, def, flags)
Initialize a 16-bit signed integer option. #define CFG_INT16_LIST(name, def, flags)
Initialize a 16-bit signed integer list option. #define CFG_INT16_CB(name, def, flags, cb)
Initialize a 16-bit signed integer option with a parsing callback. #define CFG_INT16_LIST_CB(name, def, flags, cb)
Initialize a 16-bit signed integer list option with a parsing callback. #define CFG_SIMPLE_INT16(name, svalue)
Initialize a simple"16-bitsignedintegeroption,svalueisanint16_t*. #define CFG_INT32(name, def, flags)
Initialize a 32-bit signed integer option. #define CFG_INT32_LIST(name, def, flags)
Initialize a 32-bit signed integer list option. #define CFG_INT32_CB(name, def, flags, cb)
Initialize a 32-bit signed integer option with a parsing callback. #define CFG_INT32_LIST_CB(name, def, flags, cb)
Initialize a 32-bit signed integer list option with a parsing callback. #define CFG_SIMPLE_INT32(name, svalue)
Initialize a simple"32-bitsignedintegeroption,svalueisanint32_t*. #define CFG_UINT8(name, def, flags)
Initialize an 8-bit unsigned integer option. #define CFG_UINT8_LIST(name, def, flags)
Initialize an 8-bit unsigned integer list option. #define CFG_UINT8_CB(name, def, flags, cb)
Initialize an 8-bit unsigned integer option with a parsing callback. #define CFG_UINT8_LIST_CB(name, def, flags, cb)
Initialize an 8-bit unsigned integer list option with a parsing callback. #define CFG_SIMPLE_UINT8(name, svalue)
Initialize a simple"8-bitunsignedintegeroption,svalueisauint8_t*. #define CFG_UINT16(name, def, flags)
Initialize a 16-bit unsigned integer option. #define CFG_UINT16_LIST(name, def, flags)
Initialize a 16-bit unsigned integer list option. #define CFG_UINT16_CB(name, def, flags, cb)
Initialize a 16-bit unsigned integer option with a parsing callback. #define CFG_UINT16_LIST_CB(name, def, flags, cb)
Initialize a 16-bit unsigned integer list option with a parsing callback. #define CFG_SIMPLE_UINT16(name, svalue)
Initialize a simple"16-bitunsignedintegeroption,svalueisauint16_t*. #define CFG_FLOAT(name, def, flags)
Initialize a floating point option. #define CFG_FLOAT_LIST(name, def, flags)
Initialize a floating point list option. #define CFG_FLOAT_CB(name, def, flags, cb)
Initialize a floating point option with a value parsing callback. #define CFG_FLOAT_LIST_CB(name, def, flags, cb)
Initialize a floating point list option with a value parsing callback. #define CFG_SIMPLE_FLOAT(name, svalue)
Initialize a simple"floatingpointoption(seedocumentationforCFG_SIMPLE_STRformoreinformation). #define CFG_BOOL(name, def, flags)
Initialize a boolean option. #define CFG_BOOL_LIST(name, def, flags)
Initialize a boolean list option. #define CFG_BOOL_CB(name, def, flags, cb)
Initialize a boolean option with a value parsing callback. #define CFG_BOOL_LIST_CB(name, def, flags, cb)
Initialize a boolean list option with a value parsing callback. #define CFG_SIMPLE_BOOL(name, svalue)
Initialize a simple"booleanoption(seedocumentationforCFG_SIMPLE_STRformoreinformation). #define CFG_SEC(_name, _opts, _flags)
Initialize a section. #define CFG_FUNC(_name, _func)
Initialize a function. #define CFG_PTR_CB(name, def, flags, parsecb, freecb)
Initialize a user-defined option. #define CFG_PTR_LIST_CB(name, def, flags, parsecb, freecb)
Initialize a list of user-defined options. #define CFG_END()
Terminate list of options.</code></pre><h3>Typedefs</h3><pre><code>typedef enum cfg_type_t cfg_type_t
A fundamental option type, one of the CFGT_* values. typedef union cfg_value_t cfg_value_t
A fundamental option value. typedef union cfg_simple_t cfg_simple_t
Pointer to a user variable, for CFG_SIMPLE_* options. typedef struct cfg_opt_t cfg_opt_t
Describes a single configuration option. typedef struct cfg_t cfg_t
A configuration context (the file or a section). typedef struct cfg_defvalue_t cfg_defvalue_t
Holds an option's default value. typedef int cfg_flag_t
Option flags, a bitwise OR of CFGF_* values. typedef struct cfg_searchpath_t cfg_searchpath_t
An entry in the include search path. typedef int(* cfg_func_t) (cfg_t *cfg, cfg_opt_t *opt, int argc, const char **argv)
Function prototype used by CFGT_FUNC options. typedef void(* cfg_print_func_t) (cfg_opt_t *opt, unsigned int index, FILE *fp)
Function prototype used by the cfg_print_ functions. typedef int(* cfg_callback_t) (cfg_t *cfg, cfg_opt_t *opt, const char *value, void *result)
Value parsing callback prototype. typedef int(* cfg_validate_callback_t) (cfg_t *cfg, cfg_opt_t *opt)
Validating callback prototype. typedef int(* cfg_validate_callback2_t) (cfg_t *cfg, cfg_opt_t *opt, void *value)
Validating callback2 prototype. typedef void(* cfg_free_func_t) (void *value)
User-defined memory release function for CFG_PTR values. typedef void(* cfg_errfunc_t) (cfg_t *cfg, const char *fmt, va_list ap)
Error reporting function. typedef int(* cfg_print_filter_func_t) (cfg_t *cfg, cfg_opt_t *opt)
Print filter function.</code></pre><h3>Enumerations</h3><p>enum cfg_type_t { } Fundamental option types. enum cfg_bool_t Boolean values.</p><h3>Functions</h3><p>DLLIMPORT cfg_t *__export cfg_init (cfg_opt_t *opts, cfg_flag_t flags) Create and initialize a cfg_t structure. DLLIMPORT int __export cfg_add_searchpath (cfg_t *cfg, const char *dir) Add a searchpath directory to the configuration context, the const char* argument will be duplicated and then freed as part of the usual context takedown. DLLIMPORT char *__export cfg_searchpath (cfg_searchpath_t *path, const char *file) Search the linked-list of cfg_searchpath_t for the specified file. DLLIMPORT int __export cfg_parse (cfg_t *cfg, const char *filename) Parse a configuration file. DLLIMPORT int __export cfg_parse_fp (cfg_t *cfg, FILE *fp) Same as cfg_parse() above, but takes an already opened file as argument. DLLIMPORT int __export cfg_parse_buf (cfg_t *cfg, const char *buf) Same as cfg_parse() above, but takes a character buffer as argument. DLLIMPORT int __export cfg_free_value (cfg_opt_t *opt) Free the memory allocated for the values of a given option. DLLIMPORT int __export cfg_free (cfg_t *cfg) Free a cfg_t context. DLLIMPORT cfg_errfunc_t __export cfg_set_error_function (cfg_t *cfg, cfg_errfunc_t errfunc) Install a user-defined error reporting function. DLLIMPORT void __export cfg_error (cfg_t *cfg, const char *fmt,...) Show a parser error. DLLIMPORT char *__export cfg_opt_getcomment (cfg_opt_t *opt) Returns the option comment. DLLIMPORT char *__export cfg_getcomment (cfg_t *cfg, const char *name) Returns the option comment. DLLIMPORT signed long __export cfg_opt_getnint (cfg_opt_t *opt, unsigned int index) Returns the value of an integer option, given a cfg_opt_t pointer. DLLIMPORT long int __export cfg_getnint (cfg_t *cfg, const char *name, unsigned int index) Indexed version of cfg_getint(), used for lists. DLLIMPORT long int __export cfg_getint (cfg_t *cfg, const char *name) Returns the value of an integer option. DLLIMPORT int64_t __export cfg_opt_getnint64 (cfg_opt_t *opt, unsigned int index) Returns the value of a CFGT_INT64 (64-bit signed) option, given a cfg_opt_t pointer. DLLIMPORT int64_t __export cfg_getnint64 (cfg_t *cfg, const char *name, unsigned int index) Indexed version of cfg_getint64(), used for lists. DLLIMPORT int64_t __export cfg_getint64 (cfg_t *cfg, const char *name) Returns the value of a CFGT_INT64 (64-bit signed) option, same as cfg_getnint64() with index 0. DLLIMPORT uint32_t __export cfg_opt_getnuint32 (cfg_opt_t *opt, unsigned int index) Returns the value of a CFGT_UINT32 (32-bit unsigned) option, given a cfg_opt_t pointer. DLLIMPORT uint32_t __export cfg_getnuint32 (cfg_t *cfg, const char *name, unsigned int index) Indexed version of cfg_getuint32(), used for lists. DLLIMPORT uint32_t __export cfg_getuint32 (cfg_t *cfg, const char *name) Returns the value of a CFGT_UINT32 (32-bit unsigned) option, same as cfg_getnuint32() with index 0. DLLIMPORT uint64_t __export cfg_opt_getnuint64 (cfg_opt_t *opt, unsigned int index) Returns the value of a CFGT_UINT64 (64-bit unsigned) option, given a cfg_opt_t pointer. DLLIMPORT uint64_t __export cfg_getnuint64 (cfg_t *cfg, const char *name, unsigned int index) Indexed version of cfg_getuint64(), used for lists. DLLIMPORT uint64_t __export cfg_getuint64 (cfg_t *cfg, const char *name) Returns the value of a CFGT_UINT64 (64-bit unsigned) option, same as cfg_getnuint64() with index 0. DLLIMPORT int8_t __export cfg_opt_getnint8 (cfg_opt_t *opt, unsigned int index) Returns the value of a CFGT_INT8 (8-bit signed) option, given a cfg_opt_t pointer. DLLIMPORT int8_t __export cfg_getnint8 (cfg_t *cfg, const char *name, unsigned int index) Indexed version of cfg_getint8(), used for lists. DLLIMPORT int8_t __export cfg_getint8 (cfg_t *cfg, const char *name) Returns the value of a CFGT_INT8 (8-bit signed) option, same as cfg_getnint8() with index 0. DLLIMPORT int16_t __export cfg_opt_getnint16 (cfg_opt_t *opt, unsigned int index) Returns the value of a CFGT_INT16 (16-bit signed) option, given a cfg_opt_t pointer. DLLIMPORT int16_t __export cfg_getnint16 (cfg_t *cfg, const char *name, unsigned int index) Indexed version of cfg_getint16(), used for lists. DLLIMPORT int16_t __export cfg_getint16 (cfg_t *cfg, const char *name) Returns the value of a CFGT_INT16 (16-bit signed) option, same as cfg_getnint16() with index 0. DLLIMPORT int32_t __export cfg_opt_getnint32 (cfg_opt_t *opt, unsigned int index) Returns the value of a CFGT_INT32 (32-bit signed) option, given a cfg_opt_t pointer. DLLIMPORT int32_t __export cfg_getnint32 (cfg_t *cfg, const char *name, unsigned int index) Indexed version of cfg_getint32(), used for lists. DLLIMPORT int32_t __export cfg_getint32 (cfg_t *cfg, const char *name) Returns the value of a CFGT_INT32 (32-bit signed) option, same as cfg_getnint32() with index 0. DLLIMPORT uint8_t __export cfg_opt_getnuint8 (cfg_opt_t *opt, unsigned int index) Returns the value of a CFGT_UINT8 (8-bit unsigned) option, given a cfg_opt_t pointer. DLLIMPORT uint8_t __export cfg_getnuint8 (cfg_t *cfg, const char *name, unsigned int index) Indexed version of cfg_getuint8(), used for lists. DLLIMPORT uint8_t __export cfg_getuint8 (cfg_t *cfg, const char *name) Returns the value of a CFGT_UINT8 (8-bit unsigned) option, same as cfg_getnuint8() with index 0. DLLIMPORT uint16_t __export cfg_opt_getnuint16 (cfg_opt_t *opt, unsigned int index) Returns the value of a CFGT_UINT16 (16-bit unsigned) option, given a cfg_opt_t pointer. DLLIMPORT uint16_t __export cfg_getnuint16 (cfg_t *cfg, const char *name, unsigned int index) Indexed version of cfg_getuint16(), used for lists. DLLIMPORT uint16_t __export cfg_getuint16 (cfg_t *cfg, const char *name) Returns the value of a CFGT_UINT16 (16-bit unsigned) option, same as cfg_getnuint16() with index 0. DLLIMPORT double __export cfg_opt_getnfloat (cfg_opt_t *opt, unsigned int index) Returns the value of a floating point option, given a cfg_opt_t pointer. DLLIMPORT double __export cfg_getnfloat (cfg_t *cfg, const char *name, unsigned int index) Indexed version of cfg_getfloat(), used for lists. DLLIMPORT double __export cfg_getfloat (cfg_t *cfg, const char *name) Returns the value of a floating point option. DLLIMPORT char *__export cfg_opt_getnstr (cfg_opt_t *opt, unsigned int index) Returns the value of a string option, given a cfg_opt_t pointer. DLLIMPORT char *__export cfg_getnstr (cfg_t *cfg, const char *name, unsigned int index) Indexed version of cfg_getstr(), used for lists. DLLIMPORT char *__export cfg_getstr (cfg_t *cfg, const char *name) Returns the value of a string option. DLLIMPORT cfg_bool_t __export cfg_opt_getnbool (cfg_opt_t *opt, unsigned int index) Returns the value of a boolean option, given a cfg_opt_t pointer. DLLIMPORT cfg_bool_t __export cfg_getnbool (cfg_t *cfg, const char *name, unsigned int index) Indexed version of cfg_getbool(), used for lists. DLLIMPORT cfg_bool_t __export cfg_getbool (cfg_t *cfg, const char *name) Returns the value of a boolean option. DLLIMPORT void *__export cfg_opt_getnptr (cfg_opt_t *opt, unsigned int index) Returns the value of a user-defined (CFGT_PTR) option, given a cfg_opt_t pointer. DLLIMPORT void *__export cfg_getnptr (cfg_t *cfg, const char *name, unsigned int index) Indexed version of cfg_getptr(), used for lists of user-defined values. DLLIMPORT void *__export cfg_getptr (cfg_t *cfg, const char *name) Returns the value of a user-defined option (void pointer). DLLIMPORT cfg_t *__export cfg_opt_getnsec (cfg_opt_t *opt, unsigned int index) Returns the value of a section option, given a cfg_opt_t pointer. DLLIMPORT cfg_t *__export cfg_getnsec (cfg_t *cfg, const char *name, unsigned int index) Indexed version of cfg_getsec(), used for sections with the CFGF_MULTI flag set. DLLIMPORT cfg_t *__export cfg_opt_gettsec (cfg_opt_t *opt, const char *title) Returns the value of a section option, given a cfg_opt_t pointer and the title. DLLIMPORT cfg_t *__export cfg_gettsec (cfg_t *cfg, const char *name, const char *title) Return a section given the title, used for section with the CFGF_TITLE flag set. DLLIMPORT cfg_t *__export cfg_getsec (cfg_t *cfg, const char *name) Returns the value of a section option. DLLIMPORT unsigned int __export cfg_opt_size (cfg_opt_t *opt) Return the number of values this option has. DLLIMPORT unsigned int __export cfg_size (cfg_t *cfg, const char *name) Return the number of values this option has. DLLIMPORT const char *__export cfg_title (cfg_t *cfg) Return the title of a section. DLLIMPORT const char *__export cfg_getraw (cfg_t *cfg) Return the verbatim body of a raw section (CFGT_RAWSEC). DLLIMPORT const char *__export cfg_name (cfg_t *cfg) Return the name of a section. DLLIMPORT const char *__export cfg_opt_name (cfg_opt_t *opt) Return the name of an option. DLLIMPORT const char * cfg_opt_getstr (cfg_opt_t *opt) Return the string value of a key=value pair. DLLIMPORT int __export cfg_include (cfg_t *cfg, cfg_opt_t *opt, int argc, const char **argv) Predefined include-function. DLLIMPORT char *__export cfg_tilde_expand (const char *filename) Does tilde expansion (~ -&gt; $HOME) on the filename. DLLIMPORT int __export cfg_parse_boolean (const char *s) Parse a boolean option string. DLLIMPORT cfg_opt_t * cfg_getnopt (cfg_t *cfg, unsigned int index) Return the nth option in a file or section. DLLIMPORT cfg_opt_t *__export cfg_getopt (cfg_t *cfg, const char *name) Return an option given it's name. DLLIMPORT cfg_value_t * cfg_setopt (cfg_t *cfg, cfg_opt_t *opt, const char *value) Set an option (create an instance of an option). DLLIMPORT int __export cfg_opt_setcomment (cfg_opt_t *opt, char *comment) Annotate an option. DLLIMPORT int __export cfg_setcomment (cfg_t *cfg, const char *name, char *comment) Annotate an option given its name. DLLIMPORT int __export cfg_opt_setnint (cfg_opt_t *opt, long int value, unsigned int index) Set a value of an integer option. DLLIMPORT int __export cfg_setint (cfg_t *cfg, const char *name, long int value) Set the value of an integer option given its name. DLLIMPORT int __export cfg_setnint (cfg_t *cfg, const char *name, long int value, unsigned int index) Set a value of an integer option given its name and index. DLLIMPORT int __export cfg_opt_setnint64 (cfg_opt_t *opt, int64_t value, unsigned int index) Set the value of a CFGT_INT64 (64-bit signed) option, given a cfg_opt_t pointer. DLLIMPORT int __export cfg_setint64 (cfg_t *cfg, const char *name, int64_t value) Set the value of a CFGT_INT64 (64-bit signed) option. DLLIMPORT int __export cfg_setnint64 (cfg_t *cfg, const char *name, int64_t value, unsigned int index) Set a value of a CFGT_INT64 (64-bit signed) option at a given list index. DLLIMPORT int __export cfg_opt_setnuint32 (cfg_opt_t *opt, uint32_t value, unsigned int index) Set the value of a CFGT_UINT32 (32-bit unsigned) option, given a cfg_opt_t pointer. DLLIMPORT int __export cfg_setuint32 (cfg_t *cfg, const char *name, uint32_t value) Set the value of a CFGT_UINT32 (32-bit unsigned) option. DLLIMPORT int __export cfg_setnuint32 (cfg_t *cfg, const char *name, uint32_t value, unsigned int index) Set a value of a CFGT_UINT32 (32-bit unsigned) option at a given list index. DLLIMPORT int __export cfg_opt_setnuint64 (cfg_opt_t *opt, uint64_t value, unsigned int index) Set the value of a CFGT_UINT64 (64-bit unsigned) option, given a cfg_opt_t pointer. DLLIMPORT int __export cfg_setuint64 (cfg_t *cfg, const char *name, uint64_t value) Set the value of a CFGT_UINT64 (64-bit unsigned) option. DLLIMPORT int __export cfg_setnuint64 (cfg_t *cfg, const char *name, uint64_t value, unsigned int index) Set a value of a CFGT_UINT64 (64-bit unsigned) option at a given list index. DLLIMPORT int __export cfg_opt_setnint8 (cfg_opt_t *opt, int8_t value, unsigned int index) Set the value of a CFGT_INT8 (8-bit signed) option, given a cfg_opt_t pointer. DLLIMPORT int __export cfg_setint8 (cfg_t *cfg, const char *name, int8_t value) Set the value of a CFGT_INT8 (8-bit signed) option. DLLIMPORT int __export cfg_setnint8 (cfg_t *cfg, const char *name, int8_t value, unsigned int index) Set a value of a CFGT_INT8 (8-bit signed) option at a given list index. DLLIMPORT int __export cfg_opt_setnint16 (cfg_opt_t *opt, int16_t value, unsigned int index) Set the value of a CFGT_INT16 (16-bit signed) option, given a cfg_opt_t pointer. DLLIMPORT int __export cfg_setint16 (cfg_t *cfg, const char *name, int16_t value) Set the value of a CFGT_INT16 (16-bit signed) option. DLLIMPORT int __export cfg_setnint16 (cfg_t *cfg, const char *name, int16_t value, unsigned int index) Set a value of a CFGT_INT16 (16-bit signed) option at a given list index. DLLIMPORT int __export cfg_opt_setnint32 (cfg_opt_t *opt, int32_t value, unsigned int index) Set the value of a CFGT_INT32 (32-bit signed) option, given a cfg_opt_t pointer. DLLIMPORT int __export cfg_setint32 (cfg_t *cfg, const char *name, int32_t value) Set the value of a CFGT_INT32 (32-bit signed) option. DLLIMPORT int __export cfg_setnint32 (cfg_t *cfg, const char *name, int32_t value, unsigned int index) Set a value of a CFGT_INT32 (32-bit signed) option at a given list index. DLLIMPORT int __export cfg_opt_setnuint8 (cfg_opt_t *opt, uint8_t value, unsigned int index) Set the value of a CFGT_UINT8 (8-bit unsigned) option, given a cfg_opt_t pointer. DLLIMPORT int __export cfg_setuint8 (cfg_t *cfg, const char *name, uint8_t value) Set the value of a CFGT_UINT8 (8-bit unsigned) option. DLLIMPORT int __export cfg_setnuint8 (cfg_t *cfg, const char *name, uint8_t value, unsigned int index) Set a value of a CFGT_UINT8 (8-bit unsigned) option at a given list index. DLLIMPORT int __export cfg_opt_setnuint16 (cfg_opt_t *opt, uint16_t value, unsigned int index) Set the value of a CFGT_UINT16 (16-bit unsigned) option, given a cfg_opt_t pointer. DLLIMPORT int __export cfg_setuint16 (cfg_t *cfg, const char *name, uint16_t value) Set the value of a CFGT_UINT16 (16-bit unsigned) option. DLLIMPORT int __export cfg_setnuint16 (cfg_t *cfg, const char *name, uint16_t value, unsigned int index) Set a value of a CFGT_UINT16 (16-bit unsigned) option at a given list index. DLLIMPORT int __export cfg_opt_setnfloat (cfg_opt_t *opt, double value, unsigned int index) Set a value of a floating point option. DLLIMPORT int __export cfg_setfloat (cfg_t *cfg, const char *name, double value) Set the value of a floating point option given its name. DLLIMPORT int __export cfg_setnfloat (cfg_t *cfg, const char *name, double value, unsigned int index) Set a value of a floating point option given its name and index. DLLIMPORT int __export cfg_opt_setnbool (cfg_opt_t *opt, cfg_bool_t value, unsigned int index) Set a value of a boolean option. DLLIMPORT int __export cfg_setbool (cfg_t *cfg, const char *name, cfg_bool_t value) Set the value of a boolean option given its name. DLLIMPORT int __export cfg_setnbool (cfg_t *cfg, const char *name, cfg_bool_t value, unsigned int index) Set a value of a boolean option given its name and index. DLLIMPORT int __export cfg_opt_setnstr (cfg_opt_t *opt, const char *value, unsigned int index) Set a value of a string option. DLLIMPORT int __export cfg_setstr (cfg_t *cfg, const char *name, const char *value) Set the value of a string option given its name. DLLIMPORT int __export cfg_setnstr (cfg_t *cfg, const char *name, const char *value, unsigned int index) Set a value of a boolean option given its name and index. DLLIMPORT int __export cfg_setlist (cfg_t *cfg, const char *name, unsigned int nvalues,...) Set values for a list option. DLLIMPORT int __export cfg_numopts (cfg_opt_t *opts) Count the number of options in a cfg_opt_t array. DLLIMPORT unsigned int __export cfg_num (cfg_t *cfg) Return number of options in a file or section. DLLIMPORT int __export cfg_addlist (cfg_t *cfg, const char *name, unsigned int nvalues,...) Add values for a list option. DLLIMPORT int cfg_opt_setmulti (cfg_t *cfg, cfg_opt_t *opt, unsigned int nvalues, char **values) Set an option (create an instance of an option). DLLIMPORT int cfg_setmulti (cfg_t *cfg, const char *name, unsigned int nvalues, char **values) Set an option (create an instance of an option). DLLIMPORT cfg_t * cfg_addtsec (cfg_t *cfg, const char *name, const char *title) Create a new titled config section. DLLIMPORT int __export cfg_opt_rmnsec (cfg_opt_t *opt, unsigned int index) Removes and frees a config section, given a cfg_opt_t pointer. DLLIMPORT int __export cfg_rmnsec (cfg_t *cfg, const char *name, unsigned int index) Indexed version of cfg_rmsec(), used for CFGF_MULTI sections. DLLIMPORT int __export cfg_rmsec (cfg_t *cfg, const char *name) Removes and frees a config section. DLLIMPORT int __export cfg_opt_rmtsec (cfg_opt_t *opt, const char *title) Removes and frees a config section, given a cfg_opt_t pointer and the title. DLLIMPORT int __export cfg_rmtsec (cfg_t *cfg, const char *name, const char *title) Removes and frees a section given the title, used for section with the CFGF_TITLE flag set. DLLIMPORT int __export cfg_opt_nprint_var (cfg_opt_t *opt, unsigned int index, FILE *fp) Default value print function. DLLIMPORT int __export cfg_opt_print_indent (cfg_opt_t *opt, FILE *fp, int indent) Print an option and its value to a file. DLLIMPORT int __export cfg_opt_print (cfg_opt_t *opt, FILE *fp) Print an option and its value to a file. DLLIMPORT int __export cfg_print_indent (cfg_t *cfg, FILE *fp, int indent) Print the options and values to a file. DLLIMPORT int __export cfg_print (cfg_t *cfg, FILE *fp) Print the options and values to a file. DLLIMPORT cfg_print_func_t __export cfg_opt_set_print_func (cfg_opt_t *opt, cfg_print_func_t pf) Set a print callback function for an option. DLLIMPORT cfg_print_func_t __export cfg_set_print_func (cfg_t *cfg, const char *name, cfg_print_func_t pf) Set a print callback function for an option given its name. DLLIMPORT cfg_print_filter_func_t __export cfg_set_print_filter_func (cfg_t *cfg, cfg_print_filter_func_t pff) Install a user-defined print filter function. DLLIMPORT cfg_validate_callback_t __export cfg_set_validate_func (cfg_t *cfg, const char *name, cfg_validate_callback_t vf) Register a validating callback function for an option. DLLIMPORT cfg_validate_callback2_t __export cfg_set_validate_func2 (cfg_t *cfg, const char *name, cfg_validate_callback2_t vf) Register a validating callback function for an option.</p><h3>Variables</h3><p>const char __export confuse_copyright [] libConfuse copyright string const char __export confuse_version [] libConfuse version string const char __export confuse_author [] libConfuse author string</p><h2>Detailed Description</h2>
<p>A configuration file parser library.</p>

 <h2>Macro Definition Documentation</h2> <h3>#define CFG_END()</h3>
<p><b>Value:</b></p>
<pre>  { .type = CFGT_NONE, }</pre>

<p>Terminate list of options. This must be the last initializer in the option list.</p>
<p><b>Examples</b> <br/> <b>addsec.c</b>, <b>cli.c</b>, <b>deprecated.c</b>, <b>env.c</b>, <b>ftpconf.c</b>, <b>nested.c</b>, <b>parsebuf.c</b>, <b>reread.c</b>, and <b>simple.c</b>.</p> <h3>#define CFG_FUNC( _name, _func)</h3>
<p><b>Value:</b></p>
<pre>    { \
    .name = _name, \
    .type = CFGT_FUNC, \
    .func = _func, \
}</pre>

<p>Initialize a function.</p>
<p><b>Parameters</b></p>
<p><i>_name</i> The name of the option
<br/>
<i>_func</i> The callback function.</p>
<p><b>See also</b></p>
<p><b>cfg_func_t</b></p>
<p><b>Examples</b> <br/> <b>ftpconf.c</b>.</p> <h3>#define CFG_INT( name, def, flags)</h3>
<p><b>Value:</b></p>
<pre>  __CFG_INT(name, def, flags, NULL, NULL)</pre>

<p>Initialize an integer option. The value is a C `long int`, so it is platform width -- 32-bit on ILP32 platforms -- and always signed. For a defined width or an unsigned value use <b>CFG_INT8()</b> ... <b>CFG_INT64()</b> or <b>CFG_UINT8()</b> ... <b>CFG_UINT64()</b></p>
<p><b>Examples</b> <br/> <b>addsec.c</b>, <b>cli.c</b>, <b>deprecated.c</b>, <b>ftpconf.c</b>, <b>nested.c</b>, <b>parsebuf.c</b>, and <b>reread.c</b>.</p> <h3>#define CFG_PTR_CB( name, def, flags, parsecb, freecb)</h3>
<p><b>Value:</b></p>
<pre>  __CFG_PTR(name, def, flags, NULL, parsecb, freecb)</pre>

<p>Initialize a user-defined option. CFG_PTR options can only be used together with a value parsing callback.</p>

<p><b>Parameters</b></p>
<p><i>name</i> The name of the option
<br/>
<i>def</i> Default value
<br/>
<i>flags</i> Flags
<br/>
<i>parsecb</i> Value parsing callback
<br/>
<i>freecb</i> Memory release function</p>
<p><b>See also</b></p>
<p><b>cfg_callback_t</b>, <b>cfg_free_func_t</b></p> <h3>#define CFG_SEC( _name, _opts, _flags)</h3>
<p><b>Value:</b></p>
<pre>    { \
    .name = _name, \
    .type = CFGT_SEC, \
    .flags = _flags, \
    .subopts = _opts, \
}</pre>

<p>Initialize a section.</p>
<p><b>Parameters</b></p>
<p><i>_name</i> The name of the option
<br/>
<i>_opts</i> Array of options that are valid within this section
<br/>
<i>_flags</i> Flags, specify CFGF_MULTI if it should be possible to have multiples of the same section, and CFGF_TITLE if the section(s) must have a title (which can be used in the <b>cfg_gettsec()</b> function)</p>
<p><b>Examples</b> <br/> <b>addsec.c</b>, <b>cli.c</b>, <b>env.c</b>, <b>ftpconf.c</b>, <b>nested.c</b>, <b>parsebuf.c</b>, and <b>reread.c</b>.</p> <h3>#define CFG_SIMPLE_INT( name, svalue)</h3>
<p><b>Value:</b></p>
<pre>  __CFG_INT(name, 0, CFGF_NONE, svalue, NULL)</pre>

<p>Initialize a &quot;simple&quot; integer option (see documentation for CFG_SIMPLE_STR for more information). Note that confuse uses long integers, so make sure that any pointer you provide for svalue points to a long int rather than a normal int. Otherwise, you will have strange problems on 64-bit architectures.</p>
<p><b>Examples</b> <br/> <b>simple.c</b>.</p> <h3>#define CFG_SIMPLE_STR( name, svalue)</h3>
<p><b>Value:</b></p>
<pre>  __CFG_STR(name, NULL, CFGF_NONE, svalue, NULL)</pre>

<p>Initialize a &quot;simple&quot; string option. &quot;Simple&quot; options (in lack of a better expression) does not support lists of values or multiple sections. LibConfuse will store the value of a simple option in the user-defined location specified by the value parameter in the initializer. Simple options are not stored in the <b>cfg_t</b> context, only a pointer. Sections can not be initialized as a &quot;simple&quot; option.</p>

<p>As of version 2.2, libConfuse can now return the values of simple options with the cfg_get functions. This allows using the new cfg_print function with simple options.</p>

<p>libConfuse doesn't support handling default values for &quot;simple&quot; options. They are assumed to be set by the calling application before cfg_parse is called.</p>

<p><b>Parameters</b></p>
<p><i>name</i> name of the option
<br/>
<i>svalue</i> pointer to a character pointer (a char **). This value must be initialized either to NULL or to a malloc()'ed string. You can't use</p>
<pre>char *user = &quot;joe&quot;;
...
<b>cfg_opt_t</b> opts[] = {
    CFG_SIMPLE_STR(&quot;user&quot;, &amp;user),
...</pre>
<p> <br/> since libConfuse will try to free the static string &quot;joe&quot; (which is an error) when a &quot;user&quot; option is found. Rather, use the following code snippet:</p>

<pre>char *user = strdup(&quot;joe&quot;);
...
<b>cfg_opt_t</b> opts[] = {
     CFG_SIMPLE_STR(&quot;user&quot;, &amp;user),
...</pre>
<p> <br/> Alternatively, the default value can be set after the opts struct is defined, as in:</p>

<pre>char *user = NULL;
...
<b>cfg_opt_t</b> opts[] = {
     CFG_SIMPLE_STR(&quot;user&quot;, &amp;user),
...
user = strdup(&quot;joe&quot;);
cfg = cfg_init(opts, 0);
cfg_parse(cfg, filename);</pre> <p><b>Examples</b> <br/> <b>simple.c</b>.</p> <h3>#define CFGF_DEPRECATED (1 &lt;&lt; 9)</h3>
<p>option is deprecated and should be ignored.</p>
<p><b>Examples</b> <br/> <b>deprecated.c</b>.</p> <h3>#define CFGF_NONE (0)</h3>
<p>Flags. no flags</p>
<p><b>Examples</b> <br/> <b>addsec.c</b>, <b>cli.c</b>, <b>deprecated.c</b>, <b>ftpconf.c</b>, <b>nested.c</b>, <b>parsebuf.c</b>, and <b>reread.c</b>.</p> <h2>Typedef Documentation</h2> <h3>typedef int(* cfg_callback_t) (<b>cfg_t</b> *cfg, <b>cfg_opt_t</b> *opt, const char *value, void *result)</h3>
<p>Value parsing callback prototype. This is a callback function (different from the one registered with the CFG_FUNC initializer) used to parse a value. This can be used to override the internal parsing of a value.</p>

<p>Suppose you want an integer option that only can have certain values, for example 1, 2 and 3, and these should be written in the configuration file as &quot;yes&quot;, &quot;no&quot; and &quot;maybe&quot;. The callback function would be called with the found value (&quot;yes&quot;, &quot;no&quot; or &quot;maybe&quot;) as a string, and the result should be stored in the result parameter.</p>

<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>opt</i> The option.
<br/>
<i>value</i> The value found in the configuration file.
<br/>
<i>result</i> Pointer to storage for the result, cast to a void pointer.</p>
<p><b>Returns</b></p>
<p>On success, 0 should be returned. All other values indicates an error, and the parsing is aborted. The callback function should notify the error itself, for example by calling <b>cfg_error()</b>.</p> <h3>typedef void(* cfg_errfunc_t) (<b>cfg_t</b> *cfg, const char *fmt, va_list ap)</h3>
<p>Error reporting function.</p> <h3>typedef void(* cfg_free_func_t) (void *value)</h3>
<p>User-defined memory release function for CFG_PTR values. This callback is used to free memory allocated in a value parsing callback function. Especially useful for CFG_PTR options, since libConfuse will not itself release such values. If the values are simply allocated with a <a href="/docs/linux/man/3-malloc/">malloc</a>(3), one can use the standard <a href="/docs/linux/man/3-free/">free</a>(3) function here.</p> <h3>typedef int(* cfg_func_t) (<b>cfg_t</b> *cfg, <b>cfg_opt_t</b> *opt, int argc, const char **argv)</h3>
<p>Function prototype used by CFGT_FUNC options. This is a callback function, registered with the CFG_FUNC initializer. Each time libConfuse finds a function, the registered callback function is called (parameters are passed as strings, any conversion to other types should be made in the callback function). libConfuse does not support any storage of the data found; these are passed as parameters to the callback, and it's the responsibility of the callback function to do whatever it should do with the data.</p>

<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>opt</i> The option.
<br/>
<i>argc</i> Number of arguments passed. The callback function is responsible for checking that the correct number of arguments are passed.
<br/>
<i>argv</i> Arguments as an array of character strings.</p>
<p><b>Returns</b></p>
<p>On success, 0 should be returned. All other values indicates an error, and the parsing is aborted. The callback function should notify the error itself, for example by calling <b>cfg_error()</b>.</p>
<p><b>See also</b></p>
<p><b>CFG_FUNC</b></p> <h3>typedef int(* cfg_print_filter_func_t) (<b>cfg_t</b> *cfg, <b>cfg_opt_t</b> *opt)</h3>
<p>Print filter function.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context that opt belongs to.
<br/>
<i>opt</i> The configuration option that is about to be printed, or not.</p>
<p><b>Returns</b></p>
<p>Zero if opt should be printed, non-zero if it should be filtered out.</p>
<p><b>See also</b></p>
<p><b>cfg_set_print_filter_func()</b></p> <h3>typedef void(* cfg_print_func_t) (<b>cfg_opt_t</b> *opt, unsigned int index, FILE *fp)</h3>
<p>Function prototype used by the cfg_print_ functions. This callback function is used to print option values. For options with a value parsing callback, this is often required, especially if a string is mapped to an integer by the callback. This print callback must then map the integer back to the appropriate string.</p>

<p>Except for functions, the print callback function should only print the value of the option, not the name and the equal sign (that is handled by the cfg_opt_print function). For function options however, the name and the parenthesis must be printed by this function. The value to print can be accessed with the cfg_opt_get functions.</p>

<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)
<br/>
<i>index</i> Index of the value to get. Zero based.
<br/>
<i>fp</i> File stream to print to, use stdout to print to the screen.</p>
<p><b>See also</b></p>
<p><b>cfg_print</b>, <b>cfg_set_print_func</b></p> <h3>typedef int(* cfg_validate_callback2_t) (<b>cfg_t</b> *cfg, <b>cfg_opt_t</b> *opt, void *value)</h3>
<p>Validating callback2 prototype. This callback function is called before an option is set using the cfg_set*() APIs. The function is called only for strings, integers, and floats. Compared to the regular callback function this takes a value pointer argument which must be cast before use, but can also be used to correct a value before it is set, e.g. when a too large value is set this can be used to set the MAX.</p>

<p><b>Returns</b></p>
<p>On success, 0 should be returned. All other values indicates an error, and the cfg_set*() function will return without setting the value.</p>
<p><b>See also</b></p>
<p><b>cfg_set_validate_func2()</b></p> <h3>typedef int(* cfg_validate_callback_t) (<b>cfg_t</b> *cfg, <b>cfg_opt_t</b> *opt)</h3>
<p>Validating callback prototype. This callback function is called after an option has been parsed and set. The function is called for both fundamental values (strings, integers etc) as well as lists and sections. This can for example be used to validate that all required options in a section has been set to sane values.</p>

<p><b>Returns</b></p>
<p>On success, 0 should be returned. All other values indicates an error, and the parsing is aborted. The callback function should notify the error itself, for example by calling <b>cfg_error()</b>.</p>
<p><b>See also</b></p>
<p><b>cfg_set_validate_func</b></p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>cfg_bool_t</b></h3>
<p>Boolean values.</p>
<p><b>Examples</b> <br/> <b>simple.c</b>.</p> <h3>enum <b>cfg_type_t</b></h3>
<p>Fundamental option types.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>CFGT_INT </i></b></dt> 
<dd>integer</dd> 
<dt><b><i>CFGT_FLOAT </i></b></dt> 
<dd>floating point number</dd> 
<dt><b><i>CFGT_STR </i></b></dt> 
<dd>string</dd> 
<dt><b><i>CFGT_BOOL </i></b></dt> 
<dd>boolean value</dd> 
<dt><b><i>CFGT_SEC </i></b></dt> 
<dd>section</dd> 
<dt><b><i>CFGT_FUNC </i></b></dt> 
<dd>function</dd> 
<dt><b><i>CFGT_PTR </i></b></dt> 
<dd>pointer to user-defined value</dd> 
<dt><b><i>CFGT_COMMENT </i></b></dt> 
<dd>comment/annotation</dd> 
<dt><b><i>CFGT_RAWSEC </i></b></dt> 
<dd>section whose body is captured verbatim as a string</dd> 
<dt><b><i>CFGT_INT64 </i></b></dt> 
<dd>64-bit signed integer</dd> 
<dt><b><i>CFGT_UINT32 </i></b></dt> 
<dd>32-bit unsigned integer</dd> 
<dt><b><i>CFGT_UINT64 </i></b></dt> 
<dd>64-bit unsigned integer</dd> 
<dt><b><i>CFGT_INT8 </i></b></dt> 
<dd>8-bit signed integer</dd> 
<dt><b><i>CFGT_INT16 </i></b></dt> 
<dd>16-bit signed integer</dd> 
<dt><b><i>CFGT_INT32 </i></b></dt> 
<dd>32-bit signed integer</dd> 
<dt><b><i>CFGT_UINT8 </i></b></dt> 
<dd>8-bit unsigned integer</dd> 
<dt><b><i>CFGT_UINT16 </i></b></dt> 
<dd>16-bit unsigned integer</dd>
</dl> <h2>Function Documentation</h2> <h3>DLLIMPORT int __export cfg_add_searchpath (<b>cfg_t</b> * cfg, const char * dir)</h3>
<p>Add a searchpath directory to the configuration context, the const char* argument will be duplicated and then freed as part of the usual context takedown. All directories added to the context in this manner will be searched for the file specified in <b>cfg_parse()</b>, and for those included. All directories added with this function will be &quot;tilde expanded&quot;. Note that the current directory is not added to the searchpath by default.</p>

<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context as returned from <b>cfg_init()</b>.
<br/>
<i>dir</i> Directory to be added to the search path.</p>
<p><b>Returns</b></p>
<p>On success, CFG_SUCCESS, on failure (which can only be caused by a failed malloc()), CFG_PARSE_ERROR.</p>
<p>References <b>CFG_FAIL</b>, <b>CFG_SUCCESS</b>, and <b>cfg_t::path</b>.</p> <h3>DLLIMPORT int __export cfg_addlist (<b>cfg_t</b> * cfg, const char * name, unsigned int nvalues, ...)</h3>
<p>Add values for a list option. The new values are appended to any current values in the list.</p>

<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>nvalues</i> Number of values to add.
<br/>
<i>...</i> The values to add, the type must match the type of the option and the number of values must be equal to the nvalues parameter.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>CFG_FAIL</b>, <b>CFG_SUCCESS</b>, <b>CFGF_LIST</b>, <b>CFGF_RESET</b>, and <b>cfg_opt_t::flags</b>.</p> <h3>DLLIMPORT <b>cfg_t</b> * cfg_addtsec (<b>cfg_t</b> * cfg, const char * name, const char * title)</h3>
<p>Create a new titled config section.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>title</i> The title of this section.</p>
<p><b>Returns</b></p>
<p>A pointer to the created section or if the section already exists a pointer to that section is returned. If the section could not be created or found, 0 is returned.</p>
<p>References <b>cfg_t::errfunc</b>, <b>cfg_t::line</b>, <b>cfg_t::path</b>, and <b>cfg_value_t::section</b>.</p> <h3>DLLIMPORT void __export cfg_error (<b>cfg_t</b> * cfg, const char * fmt, ...)</h3>
<p>Show a parser error. Any user-defined error reporting function is called.</p>
<p><b>See also</b></p>
<p><b>cfg_set_error_function</b></p>
<p>References <b>cfg_t::errfunc</b>, <b>cfg_t::filename</b>, and <b>cfg_t::line</b>.</p> <h3>DLLIMPORT int __export cfg_free (<b>cfg_t</b> * cfg)</h3>
<p>Free a <b>cfg_t</b> context. All memory allocated by the <b>cfg_t</b> context structure are freed, and can't be used in any further cfg_* calls.</p>

<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>CFG_FAIL</b>, <b>CFG_SUCCESS</b>, <b>cfg_t::comment</b>, <b>cfg_t::filename</b>, <b>cfg_opt_t::name</b>, <b>cfg_t::name</b>, <b>cfg_t::opts</b>, <b>cfg_t::path</b>, <b>cfg_t::raw</b>, and <b>cfg_t::title</b>.</p> <h3>DLLIMPORT int __export cfg_free_value (<b>cfg_opt_t</b> * opt)</h3>
<p>Free the memory allocated for the values of a given option. Only the values are freed, not the option itself (it is freed by <b>cfg_free()</b>).</p>

<p><b>See also</b></p>
<p><b>cfg_free()</b></p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>CFG_FAIL</b>, <b>CFG_SUCCESS</b>, <b>CFGF_RESET</b>, <b>CFGT_PTR</b>, <b>CFGT_RAWSEC</b>, <b>CFGT_SEC</b>, <b>CFGT_STR</b>, <b>cfg_opt_t::comment</b>, <b>cfg_opt_t::flags</b>, <b>cfg_opt_t::freecb</b>, <b>cfg_opt_t::nvalues</b>, <b>cfg_t::path</b>, <b>cfg_value_t::ptr</b>, <b>cfg_value_t::section</b>, <b>cfg_value_t::string</b>, <b>cfg_opt_t::type</b>, and <b>cfg_opt_t::values</b>.</p> <h3>DLLIMPORT <b>cfg_bool_t</b> __export cfg_getbool (<b>cfg_t</b> * cfg, const char * name)</h3>
<p>Returns the value of a boolean option.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.</p>
<p><b>Returns</b></p>
<p>The requested value is returned. If the option was not set in the configuration file, the default value given in the corresponding <b>cfg_opt_t</b> structure is returned. It is an error to try to get an option that isn't declared.</p> <h3>DLLIMPORT char *__export cfg_getcomment (<b>cfg_t</b> * cfg, const char * name)</h3>
<p>Returns the option comment. This function can be used to extract option annotations from a config file. Only comments preceding the option are read by <b>cfg_parse()</b>.</p>

<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.</p>
<p><b>See also</b></p>
<p><b>cfg_setcomment</b></p>
<p><b>Returns</b></p>
<p>The comment for this option, or NULL if unset</p> <h3>DLLIMPORT double __export cfg_getfloat (<b>cfg_t</b> * cfg, const char * name)</h3>
<p>Returns the value of a floating point option.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.</p>
<p><b>Returns</b></p>
<p>The requested value is returned. If the option was not set in the configuration file, the default value given in the corresponding <b>cfg_opt_t</b> structure is returned. It is an error to try to get an option that isn't declared.</p> <h3>DLLIMPORT long int __export cfg_getint (<b>cfg_t</b> * cfg, const char * name)</h3>
<p>Returns the value of an integer option. This is the same as calling cfg_getnint with index 0.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.</p>
<p><b>Returns</b></p>
<p>The requested value is returned. If the option was not set in the configuration file, the default value given in the corresponding <b>cfg_opt_t</b> structure is returned. It is an error to try to get an option that isn't declared.</p> <h3>DLLIMPORT int16_t __export cfg_getint16 (<b>cfg_t</b> * cfg, const char * name)</h3>
<p>Returns the value of a CFGT_INT16 (16-bit signed) option, same as <b>cfg_getnint16()</b> with index 0.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.</p>
<p><b>Returns</b></p>
<p>The value, or the default from the <b>cfg_opt_t</b> if the option was not set.</p> <h3>DLLIMPORT int32_t __export cfg_getint32 (<b>cfg_t</b> * cfg, const char * name)</h3>
<p>Returns the value of a CFGT_INT32 (32-bit signed) option, same as <b>cfg_getnint32()</b> with index 0.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.</p>
<p><b>Returns</b></p>
<p>The value, or the default from the <b>cfg_opt_t</b> if the option was not set.</p> <h3>DLLIMPORT int64_t __export cfg_getint64 (<b>cfg_t</b> * cfg, const char * name)</h3>
<p>Returns the value of a CFGT_INT64 (64-bit signed) option, same as <b>cfg_getnint64()</b> with index 0.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.</p>
<p><b>Returns</b></p>
<p>The value, or the default from the <b>cfg_opt_t</b> if the option was not set.</p> <h3>DLLIMPORT int8_t __export cfg_getint8 (<b>cfg_t</b> * cfg, const char * name)</h3>
<p>Returns the value of a CFGT_INT8 (8-bit signed) option, same as <b>cfg_getnint8()</b> with index 0.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.</p>
<p><b>Returns</b></p>
<p>The value, or the default from the <b>cfg_opt_t</b> if the option was not set.</p> <h3>DLLIMPORT <b>cfg_bool_t</b> __export cfg_getnbool (<b>cfg_t</b> * cfg, const char * name, unsigned int index)</h3>
<p>Indexed version of <b>cfg_getbool()</b>, used for lists.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>index</i> Index of the value to get. Zero based.</p>
<p><b>See also</b></p>
<p><b>cfg_getbool</b></p> <h3>DLLIMPORT double __export cfg_getnfloat (<b>cfg_t</b> * cfg, const char * name, unsigned int index)</h3>
<p>Indexed version of <b>cfg_getfloat()</b>, used for lists.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>index</i> Index of the value to get. Zero based.</p>
<p><b>See also</b></p>
<p><b>cfg_getfloat</b></p> <h3>DLLIMPORT long int __export cfg_getnint (<b>cfg_t</b> * cfg, const char * name, unsigned int index)</h3>
<p>Indexed version of <b>cfg_getint()</b>, used for lists.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>index</i> Index of the value to get. Zero based.</p>
<p><b>See also</b></p>
<p><b>cfg_getint</b></p> <h3>DLLIMPORT int16_t __export cfg_getnint16 (<b>cfg_t</b> * cfg, const char * name, unsigned int index)</h3>
<p>Indexed version of <b>cfg_getint16()</b>, used for lists.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>index</i> Index of the value to get, zero based.</p>
<p><b>See also</b></p>
<p><b>cfg_getint16</b></p> <h3>DLLIMPORT int32_t __export cfg_getnint32 (<b>cfg_t</b> * cfg, const char * name, unsigned int index)</h3>
<p>Indexed version of <b>cfg_getint32()</b>, used for lists.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>index</i> Index of the value to get, zero based.</p>
<p><b>See also</b></p>
<p><b>cfg_getint32</b></p> <h3>DLLIMPORT int64_t __export cfg_getnint64 (<b>cfg_t</b> * cfg, const char * name, unsigned int index)</h3>
<p>Indexed version of <b>cfg_getint64()</b>, used for lists.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>index</i> Index of the value to get, zero based.</p>
<p><b>See also</b></p>
<p><b>cfg_getint64</b></p> <h3>DLLIMPORT int8_t __export cfg_getnint8 (<b>cfg_t</b> * cfg, const char * name, unsigned int index)</h3>
<p>Indexed version of <b>cfg_getint8()</b>, used for lists.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>index</i> Index of the value to get, zero based.</p>
<p><b>See also</b></p>
<p><b>cfg_getint8</b></p> <h3>DLLIMPORT <b>cfg_opt_t</b> * cfg_getnopt (<b>cfg_t</b> * cfg, unsigned int index)</h3>
<p>Return the nth option in a file or section.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file or section context
<br/>
<i>index</i> Option index</p>
<p><b>See also</b></p>
<p><b>cfg_num</b></p>
<p>References <b>cfg_opt_t::name</b>, and <b>cfg_t::opts</b>.</p> <h3>DLLIMPORT void *__export cfg_getnptr (<b>cfg_t</b> * cfg, const char * name, unsigned int index)</h3>
<p>Indexed version of <b>cfg_getptr()</b>, used for lists of user-defined values.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>index</i> Index of the value to get, zero based.</p>
<p><b>See also</b></p>
<p><b>cfg_getptr</b></p> <h3>DLLIMPORT <b>cfg_t</b> *__export cfg_getnsec (<b>cfg_t</b> * cfg, const char * name, unsigned int index)</h3>
<p>Indexed version of <b>cfg_getsec()</b>, used for sections with the CFGF_MULTI flag set.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>index</i> Index of the section to get. Zero based.</p>
<p><b>See also</b></p>
<p><b>cfg_getsec</b></p> <h3>DLLIMPORT char *__export cfg_getnstr (<b>cfg_t</b> * cfg, const char * name, unsigned int index)</h3>
<p>Indexed version of <b>cfg_getstr()</b>, used for lists.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>index</i> Index of the value to get. Zero based.</p>
<p><b>See also</b></p>
<p><b>cfg_getstr</b></p> <h3>DLLIMPORT uint16_t __export cfg_getnuint16 (<b>cfg_t</b> * cfg, const char * name, unsigned int index)</h3>
<p>Indexed version of <b>cfg_getuint16()</b>, used for lists.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>index</i> Index of the value to get, zero based.</p>
<p><b>See also</b></p>
<p><b>cfg_getuint16</b></p> <h3>DLLIMPORT uint32_t __export cfg_getnuint32 (<b>cfg_t</b> * cfg, const char * name, unsigned int index)</h3>
<p>Indexed version of <b>cfg_getuint32()</b>, used for lists.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>index</i> Index of the value to get, zero based.</p>
<p><b>See also</b></p>
<p><b>cfg_getuint32</b></p> <h3>DLLIMPORT uint64_t __export cfg_getnuint64 (<b>cfg_t</b> * cfg, const char * name, unsigned int index)</h3>
<p>Indexed version of <b>cfg_getuint64()</b>, used for lists.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>index</i> Index of the value to get, zero based.</p>
<p><b>See also</b></p>
<p><b>cfg_getuint64</b></p> <h3>DLLIMPORT uint8_t __export cfg_getnuint8 (<b>cfg_t</b> * cfg, const char * name, unsigned int index)</h3>
<p>Indexed version of <b>cfg_getuint8()</b>, used for lists.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>index</i> Index of the value to get, zero based.</p>
<p><b>See also</b></p>
<p><b>cfg_getuint8</b></p> <h3>DLLIMPORT <b>cfg_opt_t</b> *__export cfg_getopt (<b>cfg_t</b> * cfg, const char * name)</h3>
<p>Return an option given it's name.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.</p>
<p><b>Returns</b></p>
<p>Returns a pointer to the option. If the option isn't declared, libConfuse will print an error message and return 0.</p> <h3>DLLIMPORT void *__export cfg_getptr (<b>cfg_t</b> * cfg, const char * name)</h3>
<p>Returns the value of a user-defined option (void pointer).</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.</p>
<p><b>Returns</b></p>
<p>The requested value is returned. If the option was not set in the configuration file, the default value given in the corresponding <b>cfg_opt_t</b> structure is returned. It is an error to try to get an option that isn't declared.</p> <h3>DLLIMPORT const char *__export cfg_getraw (<b>cfg_t</b> * cfg)</h3>
<p>Return the verbatim body of a raw section (CFGT_RAWSEC).</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The raw section context.</p>
<p><b>Returns</b></p>
<p>Returns the captured body, or 0 if none. Do not modify.</p>
<p>References <b>cfg_t::raw</b>.</p> <h3>DLLIMPORT <b>cfg_t</b> *__export cfg_getsec (<b>cfg_t</b> * cfg, const char * name)</h3>
<p>Returns the value of a section option. The returned value is another <b>cfg_t</b> structure that can be used in following calls to cfg_getint, cfg_getstr or other get-functions.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.</p>
<p><b>Returns</b></p>
<p>The requested section is returned. If no section is found with that name, 0 is returned. There can only be default values for section without the CFGF_MULTI flag set. It is an error to try to get a section that isn't declared.</p> <h3>DLLIMPORT char *__export cfg_getstr (<b>cfg_t</b> * cfg, const char * name)</h3>
<p>Returns the value of a string option.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.</p>
<p><b>Returns</b></p>
<p>The requested value is returned. If the option was not set in the configuration file, the default value given in the corresponding <b>cfg_opt_t</b> structure is returned. It is an error to try to get an option that isn't declared.</p> <h3>DLLIMPORT <b>cfg_t</b> *__export cfg_gettsec (<b>cfg_t</b> * cfg, const char * name, const char * title)</h3>
<p>Return a section given the title, used for section with the CFGF_TITLE flag set.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>title</i> The title of this section. The CFGF_TITLE flag must have been set for this option.</p>
<p><b>See also</b></p>
<p><b>cfg_getsec</b></p> <h3>DLLIMPORT uint16_t __export cfg_getuint16 (<b>cfg_t</b> * cfg, const char * name)</h3>
<p>Returns the value of a CFGT_UINT16 (16-bit unsigned) option, same as <b>cfg_getnuint16()</b> with index 0.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.</p>
<p><b>Returns</b></p>
<p>The value, or the default from the <b>cfg_opt_t</b> if the option was not set.</p> <h3>DLLIMPORT uint32_t __export cfg_getuint32 (<b>cfg_t</b> * cfg, const char * name)</h3>
<p>Returns the value of a CFGT_UINT32 (32-bit unsigned) option, same as <b>cfg_getnuint32()</b> with index 0.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.</p>
<p><b>Returns</b></p>
<p>The value, or the default from the <b>cfg_opt_t</b> if the option was not set.</p> <h3>DLLIMPORT uint64_t __export cfg_getuint64 (<b>cfg_t</b> * cfg, const char * name)</h3>
<p>Returns the value of a CFGT_UINT64 (64-bit unsigned) option, same as <b>cfg_getnuint64()</b> with index 0.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.</p>
<p><b>Returns</b></p>
<p>The value, or the default from the <b>cfg_opt_t</b> if the option was not set.</p> <h3>DLLIMPORT uint8_t __export cfg_getuint8 (<b>cfg_t</b> * cfg, const char * name)</h3>
<p>Returns the value of a CFGT_UINT8 (8-bit unsigned) option, same as <b>cfg_getnuint8()</b> with index 0.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.</p>
<p><b>Returns</b></p>
<p>The value, or the default from the <b>cfg_opt_t</b> if the option was not set.</p> <h3>DLLIMPORT int __export cfg_include (<b>cfg_t</b> * cfg, <b>cfg_opt_t</b> * opt, int argc, const char ** argv)</h3>
<p>Predefined include-function. This function can be used in the options passed to <b>cfg_init()</b> to specify a function for including other configuration files in the parsing. For example: CFG_FUNC(&quot;include&quot;, &amp;cfg_include)</p>
<p>References <b>CFG_FAIL</b>.</p> <h3>DLLIMPORT <b>cfg_t</b> *__export cfg_init (<b>cfg_opt_t</b> * opts, <b>cfg_flag_t</b> flags)</h3>
<p>Create and initialize a <b>cfg_t</b> structure. This should be the first function called when setting up the parsing of a configuration file. The options passed in the first parameter is initialized using the CFG_* initializers. The last option in the option array must be <b>CFG_END()</b>, unless you like segmentation faults.</p>

<p>The options must no longer be defined in the same scope as where the cfg_xxx functions are used (since version 2.3).</p>

<p>CFGF_IGNORE_UNKNOWN can be specified to use the &quot;__unknown&quot; option whenever an unknown option is parsed. Be sure to define an &quot;__unknown&quot; option in each scope that unknown parameters are allowed.</p>

<p>Call setlocale() before calling this function to localize handling of types, LC_CTYPE, and messages, LC_MESSAGES, since version 2.9:</p>

<pre>    setlocale(LC_MESSAGES, &quot;&quot;);
    setlocale(LC_CTYPE, &quot;&quot;);</pre>
<p><b>Parameters</b></p>
<p><i>opts</i> An array of options
<br/>
<i>flags</i> One or more flags (bitwise or'ed together). Currently only CFGF_NOCASE and CFGF_IGNORE_UNKNOWN are available. Use 0 if no flags are needed.</p>
<p><b>Returns</b></p>
<p>A configuration context structure. This pointer is passed to almost all other functions as the first parameter.</p>
<p>References <b>cfg_t::errfunc</b>, <b>cfg_t::filename</b>, <b>cfg_t::flags</b>, <b>cfg_t::line</b>, <b>cfg_t::name</b>, and <b>cfg_t::opts</b>.</p> <h3>DLLIMPORT const char *__export cfg_name (<b>cfg_t</b> * cfg)</h3>
<p>Return the name of a section.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.</p>
<p><b>Returns</b></p>
<p>Returns the title, or 0 if there is no title. This string should not be modified.</p>
<p>References <b>cfg_t::name</b>.</p> <h3>DLLIMPORT unsigned int __export cfg_num (<b>cfg_t</b> * cfg)</h3>
<p>Return number of options in a file or section.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file or section context</p>
<p>When a file has been parsed this function returns the number of options/settings the file, or a sub-section, has.</p>

<p><b>Returns</b></p>
<p>Number of options in a config file or section.</p>
<p>References <b>cfg_t::opts</b>.</p> <h3>DLLIMPORT int __export cfg_numopts (<b>cfg_opt_t</b> * opts)</h3>
<p>Count the number of options in a <b>cfg_opt_t</b> array.</p>
<p><b>Parameters</b></p>
<p><i>opts</i> A <b>cfg_opt_t</b> array, terminated by <b>CFG_END()</b>.</p>
<p><b>Returns</b></p>
<p>The number of options in opts, excluding the terminating <b>CFG_END()</b>.</p>
<p>References <b>cfg_opt_t::name</b>.</p> <h3>DLLIMPORT char *__export cfg_opt_getcomment (<b>cfg_opt_t</b> * opt)</h3>
<p>Returns the option comment.</p>
<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)</p>
<p><b>See also</b></p>
<p><b>cfg_getcomment</b></p>
<p>References <b>cfg_opt_t::comment</b>.</p> <h3>DLLIMPORT <b>cfg_bool_t</b> __export cfg_opt_getnbool (<b>cfg_opt_t</b> * opt, unsigned int index)</h3>
<p>Returns the value of a boolean option, given a <b>cfg_opt_t</b> pointer.</p>
<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)
<br/>
<i>index</i> Index of the value to get. Zero based.</p>
<p><b>See also</b></p>
<p><b>cfg_getnbool</b></p>
<p>References <b>cfg_simple_t::boolean</b>, <b>cfg_value_t::boolean</b>, <b>CFGT_BOOL</b>, <b>cfg_opt_t::simple_value</b>, <b>cfg_opt_t::type</b>, and <b>cfg_opt_t::values</b>.</p> <h3>DLLIMPORT double __export cfg_opt_getnfloat (<b>cfg_opt_t</b> * opt, unsigned int index)</h3>
<p>Returns the value of a floating point option, given a <b>cfg_opt_t</b> pointer.</p>
<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)
<br/>
<i>index</i> Index of the value to get. Zero based.</p>
<p><b>See also</b></p>
<p><b>cfg_getnfloat</b></p>
<p>References <b>CFGT_FLOAT</b>, <b>cfg_simple_t::fpnumber</b>, <b>cfg_value_t::fpnumber</b>, <b>cfg_opt_t::simple_value</b>, <b>cfg_opt_t::type</b>, and <b>cfg_opt_t::values</b>.</p> <h3>DLLIMPORT signed long __export cfg_opt_getnint (<b>cfg_opt_t</b> * opt, unsigned int index)</h3>
<p>Returns the value of an integer option, given a <b>cfg_opt_t</b> pointer.</p>
<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)
<br/>
<i>index</i> Index of the value to get. Zero based.</p>
<p><b>See also</b></p>
<p><b>cfg_getnint</b></p>
<p>References <b>CFGT_INT</b>, <b>cfg_simple_t::number</b>, <b>cfg_value_t::number</b>, <b>cfg_opt_t::simple_value</b>, <b>cfg_opt_t::type</b>, and <b>cfg_opt_t::values</b>.</p> <h3>DLLIMPORT int16_t __export cfg_opt_getnint16 (<b>cfg_opt_t</b> * opt, unsigned int index)</h3>
<p>Returns the value of a CFGT_INT16 (16-bit signed) option, given a <b>cfg_opt_t</b> pointer.</p>
<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)
<br/>
<i>index</i> Index of the value to get, zero based.</p>
<p><b>Returns</b></p>
<p>The value at index, or 0 if unset or on error.</p>
<p><b>See also</b></p>
<p><b>cfg_getnint16</b></p>
<p>References <b>CFGT_INT16</b>, <b>cfg_simple_t::i16</b>, <b>cfg_value_t::i16</b>, <b>cfg_opt_t::simple_value</b>, <b>cfg_opt_t::type</b>, and <b>cfg_opt_t::values</b>.</p> <h3>DLLIMPORT int32_t __export cfg_opt_getnint32 (<b>cfg_opt_t</b> * opt, unsigned int index)</h3>
<p>Returns the value of a CFGT_INT32 (32-bit signed) option, given a <b>cfg_opt_t</b> pointer.</p>
<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)
<br/>
<i>index</i> Index of the value to get, zero based.</p>
<p><b>Returns</b></p>
<p>The value at index, or 0 if unset or on error.</p>
<p><b>See also</b></p>
<p><b>cfg_getnint32</b></p>
<p>References <b>CFGT_INT32</b>, <b>cfg_simple_t::i32</b>, <b>cfg_value_t::i32</b>, <b>cfg_opt_t::simple_value</b>, <b>cfg_opt_t::type</b>, and <b>cfg_opt_t::values</b>.</p> <h3>DLLIMPORT int64_t __export cfg_opt_getnint64 (<b>cfg_opt_t</b> * opt, unsigned int index)</h3>
<p>Returns the value of a CFGT_INT64 (64-bit signed) option, given a <b>cfg_opt_t</b> pointer.</p>
<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)
<br/>
<i>index</i> Index of the value to get, zero based.</p>
<p><b>Returns</b></p>
<p>The value at index, or 0 if unset or on error.</p>
<p><b>See also</b></p>
<p><b>cfg_getnint64</b></p>
<p>References <b>CFGT_INT64</b>, <b>cfg_simple_t::i64</b>, <b>cfg_value_t::i64</b>, <b>cfg_opt_t::simple_value</b>, <b>cfg_opt_t::type</b>, and <b>cfg_opt_t::values</b>.</p> <h3>DLLIMPORT int8_t __export cfg_opt_getnint8 (<b>cfg_opt_t</b> * opt, unsigned int index)</h3>
<p>Returns the value of a CFGT_INT8 (8-bit signed) option, given a <b>cfg_opt_t</b> pointer.</p>
<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)
<br/>
<i>index</i> Index of the value to get, zero based.</p>
<p><b>Returns</b></p>
<p>The value at index, or 0 if unset or on error.</p>
<p><b>See also</b></p>
<p><b>cfg_getnint8</b></p>
<p>References <b>CFGT_INT8</b>, <b>cfg_simple_t::i8</b>, <b>cfg_value_t::i8</b>, <b>cfg_opt_t::simple_value</b>, <b>cfg_opt_t::type</b>, and <b>cfg_opt_t::values</b>.</p> <h3>DLLIMPORT void *__export cfg_opt_getnptr (<b>cfg_opt_t</b> * opt, unsigned int index)</h3>
<p>Returns the value of a user-defined (CFGT_PTR) option, given a <b>cfg_opt_t</b> pointer.</p>
<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)
<br/>
<i>index</i> Index of the value to get, zero based.</p>
<p><b>Returns</b></p>
<p>The stored pointer at index, or NULL if unset or on error.</p>
<p><b>See also</b></p>
<p><b>cfg_getnptr</b></p>
<p>References <b>CFGT_PTR</b>, <b>cfg_simple_t::ptr</b>, <b>cfg_value_t::ptr</b>, <b>cfg_opt_t::simple_value</b>, <b>cfg_opt_t::type</b>, and <b>cfg_opt_t::values</b>.</p> <h3>DLLIMPORT <b>cfg_t</b> *__export cfg_opt_getnsec (<b>cfg_opt_t</b> * opt, unsigned int index)</h3>
<p>Returns the value of a section option, given a <b>cfg_opt_t</b> pointer.</p>
<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)
<br/>
<i>index</i> Index of the value to get. Zero based.</p>
<p><b>See also</b></p>
<p><b>cfg_getnsec</b></p>
<p>References <b>CFGT_RAWSEC</b>, <b>CFGT_SEC</b>, <b>cfg_value_t::section</b>, <b>cfg_opt_t::type</b>, and <b>cfg_opt_t::values</b>.</p> <h3>DLLIMPORT char *__export cfg_opt_getnstr (<b>cfg_opt_t</b> * opt, unsigned int index)</h3>
<p>Returns the value of a string option, given a <b>cfg_opt_t</b> pointer.</p>
<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)
<br/>
<i>index</i> Index of the value to get. Zero based.</p>
<p><b>See also</b></p>
<p><b>cfg_getnstr</b></p>
<p>References <b>CFGT_STR</b>, <b>cfg_opt_t::simple_value</b>, <b>cfg_simple_t::string</b>, <b>cfg_value_t::string</b>, <b>cfg_opt_t::type</b>, and <b>cfg_opt_t::values</b>.</p> <h3>DLLIMPORT uint16_t __export cfg_opt_getnuint16 (<b>cfg_opt_t</b> * opt, unsigned int index)</h3>
<p>Returns the value of a CFGT_UINT16 (16-bit unsigned) option, given a <b>cfg_opt_t</b> pointer.</p>
<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)
<br/>
<i>index</i> Index of the value to get, zero based.</p>
<p><b>Returns</b></p>
<p>The value at index, or 0 if unset or on error.</p>
<p><b>See also</b></p>
<p><b>cfg_getnuint16</b></p>
<p>References <b>CFGT_UINT16</b>, <b>cfg_opt_t::simple_value</b>, <b>cfg_opt_t::type</b>, <b>cfg_simple_t::u16</b>, <b>cfg_value_t::u16</b>, and <b>cfg_opt_t::values</b>.</p> <h3>DLLIMPORT uint32_t __export cfg_opt_getnuint32 (<b>cfg_opt_t</b> * opt, unsigned int index)</h3>
<p>Returns the value of a CFGT_UINT32 (32-bit unsigned) option, given a <b>cfg_opt_t</b> pointer.</p>
<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)
<br/>
<i>index</i> Index of the value to get, zero based.</p>
<p><b>Returns</b></p>
<p>The value at index, or 0 if unset or on error.</p>
<p><b>See also</b></p>
<p><b>cfg_getnuint32</b></p>
<p>References <b>CFGT_UINT32</b>, <b>cfg_opt_t::simple_value</b>, <b>cfg_opt_t::type</b>, <b>cfg_simple_t::u32</b>, <b>cfg_value_t::u32</b>, and <b>cfg_opt_t::values</b>.</p> <h3>DLLIMPORT uint64_t __export cfg_opt_getnuint64 (<b>cfg_opt_t</b> * opt, unsigned int index)</h3>
<p>Returns the value of a CFGT_UINT64 (64-bit unsigned) option, given a <b>cfg_opt_t</b> pointer.</p>
<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)
<br/>
<i>index</i> Index of the value to get, zero based.</p>
<p><b>Returns</b></p>
<p>The value at index, or 0 if unset or on error.</p>
<p><b>See also</b></p>
<p><b>cfg_getnuint64</b></p>
<p>References <b>CFGT_UINT64</b>, <b>cfg_opt_t::simple_value</b>, <b>cfg_opt_t::type</b>, <b>cfg_simple_t::u64</b>, <b>cfg_value_t::u64</b>, and <b>cfg_opt_t::values</b>.</p> <h3>DLLIMPORT uint8_t __export cfg_opt_getnuint8 (<b>cfg_opt_t</b> * opt, unsigned int index)</h3>
<p>Returns the value of a CFGT_UINT8 (8-bit unsigned) option, given a <b>cfg_opt_t</b> pointer.</p>
<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)
<br/>
<i>index</i> Index of the value to get, zero based.</p>
<p><b>Returns</b></p>
<p>The value at index, or 0 if unset or on error.</p>
<p><b>See also</b></p>
<p><b>cfg_getnuint8</b></p>
<p>References <b>CFGT_UINT8</b>, <b>cfg_opt_t::simple_value</b>, <b>cfg_opt_t::type</b>, <b>cfg_simple_t::u8</b>, <b>cfg_value_t::u8</b>, and <b>cfg_opt_t::values</b>.</p> <h3>DLLIMPORT const char * cfg_opt_getstr (<b>cfg_opt_t</b> * opt)</h3>
<p>Return the string value of a key=value pair.</p>
<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getnopt()</b>)</p>
<p><b>See also</b></p>
<p><b>cfg_opt_name</b></p>
<p><b>Returns</b></p>
<p>The string value for the option, or NULL if it's not a string. This string must not be modified!</p> <h3>DLLIMPORT <b>cfg_t</b> *__export cfg_opt_gettsec (<b>cfg_opt_t</b> * opt, const char * title)</h3>
<p>Returns the value of a section option, given a <b>cfg_opt_t</b> pointer and the title.</p>
<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)
<br/>
<i>title</i> The title of this section. The CFGF_TITLE flag must have been set for this option.</p>
<p><b>See also</b></p>
<p><b>cfg_gettsec</b></p>
<p>References <b>CFGF_TITLE</b>, and <b>cfg_opt_t::flags</b>.</p> <h3>DLLIMPORT const char *__export cfg_opt_name (<b>cfg_opt_t</b> * opt)</h3>
<p>Return the name of an option.</p>
<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)</p>
<p><b>Returns</b></p>
<p>Returns the title, or 0 if there is no title. This string should not be modified.</p>
<p>References <b>cfg_opt_t::name</b>.</p> <h3>DLLIMPORT int __export cfg_opt_nprint_var (<b>cfg_opt_t</b> * opt, unsigned int index, FILE * fp)</h3>
<p>Default value print function. Print only the value of a given option. Does not handle sections or functions. Use cfg_opt_print to print the whole assignment (&quot;option= value&quot;), or cfg_print to print the whole config file.</p>

<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)
<br/>
<i>index</i> The index in the option value array that should be printed
<br/>
<i>fp</i> File stream to print to.</p>
<p><b>See also</b></p>
<p><b>cfg_print</b>, <b>cfg_opt_print</b></p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>CFG_FAIL</b>, <b>CFG_SUCCESS</b>, <b>CFGT_BOOL</b>, <b>CFGT_COMMENT</b>, <b>CFGT_FLOAT</b>, <b>CFGT_FUNC</b>, <b>CFGT_INT</b>, <b>CFGT_INT16</b>, <b>CFGT_INT32</b>, <b>CFGT_INT64</b>, <b>CFGT_INT8</b>, <b>CFGT_PTR</b>, <b>CFGT_RAWSEC</b>, <b>CFGT_SEC</b>, <b>CFGT_STR</b>, <b>CFGT_UINT16</b>, <b>CFGT_UINT32</b>, <b>CFGT_UINT64</b>, <b>CFGT_UINT8</b>, and <b>cfg_opt_t::type</b>.</p> <h3>DLLIMPORT int __export cfg_opt_print (<b>cfg_opt_t</b> * opt, FILE * fp)</h3>
<p>Print an option and its value to a file. If a print callback function is specified for the option, it is used instead of cfg_opt_nprint_var.</p>

<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)
<br/>
<i>fp</i> File stream to print to.</p>
<p><b>See also</b></p>
<p><b>cfg_print_func_t</b></p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p> <h3>DLLIMPORT int __export cfg_opt_print_indent (<b>cfg_opt_t</b> * opt, FILE * fp, int indent)</h3>
<p>Print an option and its value to a file. Same as cfg_opt_print, but with the indentation level specified.</p>
<p><b>See also</b></p>
<p><b>cfg_opt_print</b></p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p> <h3>DLLIMPORT int __export cfg_opt_rmnsec (<b>cfg_opt_t</b> * opt, unsigned int index)</h3>
<p>Removes and frees a config section, given a <b>cfg_opt_t</b> pointer.</p>
<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)
<br/>
<i>index</i> Index of the section to remove. Zero based.</p>
<p><b>See also</b></p>
<p><b>cfg_rmnsec</b></p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>CFG_FAIL</b>, <b>CFG_SUCCESS</b>, <b>CFGT_SEC</b>, <b>cfg_opt_t::nvalues</b>, <b>cfg_value_t::section</b>, <b>cfg_opt_t::type</b>, and <b>cfg_opt_t::values</b>.</p> <h3>DLLIMPORT int __export cfg_opt_rmtsec (<b>cfg_opt_t</b> * opt, const char * title)</h3>
<p>Removes and frees a config section, given a <b>cfg_opt_t</b> pointer and the title.</p>
<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)
<br/>
<i>title</i> The title of this section. The CFGF_TITLE flag must have been set for this option.</p>
<p><b>See also</b></p>
<p><b>cfg_rmtsec</b></p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>CFG_FAIL</b>, <b>CFGF_NOCASE</b>, <b>CFGF_TITLE</b>, <b>cfg_opt_t::flags</b>, and <b>cfg_t::title</b>.</p> <h3>DLLIMPORT <b>cfg_print_func_t</b> __export cfg_opt_set_print_func (<b>cfg_opt_t</b> * opt, <b>cfg_print_func_t</b> pf)</h3>
<p>Set a print callback function for an option.</p>
<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)
<br/>
<i>pf</i> The print function callback.</p>
<p><b>See also</b></p>
<p><b>cfg_print_func_t</b></p>
<p>References <b>cfg_opt_t::pf</b>.</p> <h3>DLLIMPORT int __export cfg_opt_setcomment (<b>cfg_opt_t</b> * opt, char * comment)</h3>
<p>Annotate an option.</p>
<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)
<br/>
<i>comment</i> The annotation</p>
<p><b>See also</b></p>
<p><b>cfg_setcomment</b></p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>CFG_FAIL</b>, <b>CFG_SUCCESS</b>, <b>CFGF_COMMENTS</b>, <b>CFGF_MODIFIED</b>, <b>cfg_opt_t::comment</b>, and <b>cfg_opt_t::flags</b>.</p> <h3>DLLIMPORT int cfg_opt_setmulti (<b>cfg_t</b> * cfg, <b>cfg_opt_t</b> * opt, unsigned int nvalues, char ** values)</h3>
<p>Set an option (create an instance of an option).</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>opt</i> The option definition.
<br/>
<i>nvalues</i> The number of values to set for the option.
<br/>
<i>values</i> The value(s) for the option.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>CFG_FAIL</b>, <b>CFG_SUCCESS</b>, <b>CFGF_MODIFIED</b>, <b>CFGF_RESET</b>, <b>cfg_opt_t::flags</b>, <b>cfg_opt_t::nvalues</b>, and <b>cfg_opt_t::values</b>.</p> <h3>DLLIMPORT int __export cfg_opt_setnbool (<b>cfg_opt_t</b> * opt, <b>cfg_bool_t</b> value, unsigned int index)</h3>
<p>Set a value of a boolean option.</p>
<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)
<br/>
<i>value</i> The value to set.
<br/>
<i>index</i> The index in the option value array that should be modified. It is an error to set values with indices larger than 0 for options without the CFGF_LIST flag set.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>cfg_value_t::boolean</b>, <b>CFG_FAIL</b>, <b>CFG_SUCCESS</b>, <b>CFGF_MODIFIED</b>, <b>CFGT_BOOL</b>, <b>cfg_opt_t::flags</b>, and <b>cfg_opt_t::type</b>.</p> <h3>DLLIMPORT int __export cfg_opt_setnfloat (<b>cfg_opt_t</b> * opt, double value, unsigned int index)</h3>
<p>Set a value of a floating point option.</p>
<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)
<br/>
<i>value</i> The value to set.
<br/>
<i>index</i> The index in the option value array that should be modified. It is an error to set values with indices larger than 0 for options without the CFGF_LIST flag set.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>CFG_FAIL</b>, <b>CFG_SUCCESS</b>, <b>CFGF_MODIFIED</b>, <b>CFGT_FLOAT</b>, <b>cfg_opt_t::flags</b>, <b>cfg_value_t::fpnumber</b>, and <b>cfg_opt_t::type</b>.</p> <h3>DLLIMPORT int __export cfg_opt_setnint (<b>cfg_opt_t</b> * opt, long int value, unsigned int index)</h3>
<p>Set a value of an integer option.</p>
<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)
<br/>
<i>value</i> The value to set.
<br/>
<i>index</i> The index in the option value array that should be modified. It is an error to set values with indices larger than 0 for options without the CFGF_LIST flag set.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>CFG_FAIL</b>, <b>CFG_SUCCESS</b>, <b>CFGF_MODIFIED</b>, <b>CFGT_INT</b>, <b>cfg_opt_t::flags</b>, <b>cfg_value_t::number</b>, and <b>cfg_opt_t::type</b>.</p> <h3>DLLIMPORT int __export cfg_opt_setnint16 (<b>cfg_opt_t</b> * opt, int16_t value, unsigned int index)</h3>
<p>Set the value of a CFGT_INT16 (16-bit signed) option, given a <b>cfg_opt_t</b> pointer.</p>
<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)
<br/>
<i>value</i> The value to set.
<br/>
<i>index</i> Index in the value array to modify; must be 0 unless CFGF_LIST is set.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>CFG_FAIL</b>, <b>CFG_SUCCESS</b>, <b>CFGF_MODIFIED</b>, <b>CFGT_INT16</b>, <b>cfg_opt_t::flags</b>, <b>cfg_value_t::i16</b>, and <b>cfg_opt_t::type</b>.</p> <h3>DLLIMPORT int __export cfg_opt_setnint32 (<b>cfg_opt_t</b> * opt, int32_t value, unsigned int index)</h3>
<p>Set the value of a CFGT_INT32 (32-bit signed) option, given a <b>cfg_opt_t</b> pointer.</p>
<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)
<br/>
<i>value</i> The value to set.
<br/>
<i>index</i> Index in the value array to modify; must be 0 unless CFGF_LIST is set.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>CFG_FAIL</b>, <b>CFG_SUCCESS</b>, <b>CFGF_MODIFIED</b>, <b>CFGT_INT32</b>, <b>cfg_opt_t::flags</b>, <b>cfg_value_t::i32</b>, and <b>cfg_opt_t::type</b>.</p> <h3>DLLIMPORT int __export cfg_opt_setnint64 (<b>cfg_opt_t</b> * opt, int64_t value, unsigned int index)</h3>
<p>Set the value of a CFGT_INT64 (64-bit signed) option, given a <b>cfg_opt_t</b> pointer.</p>
<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)
<br/>
<i>value</i> The value to set.
<br/>
<i>index</i> Index in the value array to modify; must be 0 unless CFGF_LIST is set.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>CFG_FAIL</b>, <b>CFG_SUCCESS</b>, <b>CFGF_MODIFIED</b>, <b>CFGT_INT64</b>, <b>cfg_opt_t::flags</b>, <b>cfg_value_t::i64</b>, and <b>cfg_opt_t::type</b>.</p> <h3>DLLIMPORT int __export cfg_opt_setnint8 (<b>cfg_opt_t</b> * opt, int8_t value, unsigned int index)</h3>
<p>Set the value of a CFGT_INT8 (8-bit signed) option, given a <b>cfg_opt_t</b> pointer.</p>
<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)
<br/>
<i>value</i> The value to set.
<br/>
<i>index</i> Index in the value array to modify; must be 0 unless CFGF_LIST is set.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>CFG_FAIL</b>, <b>CFG_SUCCESS</b>, <b>CFGF_MODIFIED</b>, <b>CFGT_INT8</b>, <b>cfg_opt_t::flags</b>, <b>cfg_value_t::i8</b>, and <b>cfg_opt_t::type</b>.</p> <h3>DLLIMPORT int __export cfg_opt_setnstr (<b>cfg_opt_t</b> * opt, const char * value, unsigned int index)</h3>
<p>Set a value of a string option.</p>
<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)
<br/>
<i>value</i> The value to set. Memory for the string is allocated and the value is copied. Any previous string value is freed.
<br/>
<i>index</i> The index in the option value array that should be modified. It is an error to set values with indices larger than 0 for options without the CFGF_LIST flag set.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>CFG_FAIL</b>, <b>CFG_SUCCESS</b>, <b>CFGF_MODIFIED</b>, <b>CFGT_STR</b>, <b>cfg_opt_t::flags</b>, <b>cfg_value_t::string</b>, and <b>cfg_opt_t::type</b>.</p> <h3>DLLIMPORT int __export cfg_opt_setnuint16 (<b>cfg_opt_t</b> * opt, uint16_t value, unsigned int index)</h3>
<p>Set the value of a CFGT_UINT16 (16-bit unsigned) option, given a <b>cfg_opt_t</b> pointer.</p>
<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)
<br/>
<i>value</i> The value to set.
<br/>
<i>index</i> Index in the value array to modify; must be 0 unless CFGF_LIST is set.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>CFG_FAIL</b>, <b>CFG_SUCCESS</b>, <b>CFGF_MODIFIED</b>, <b>CFGT_UINT16</b>, <b>cfg_opt_t::flags</b>, <b>cfg_opt_t::type</b>, and <b>cfg_value_t::u16</b>.</p> <h3>DLLIMPORT int __export cfg_opt_setnuint32 (<b>cfg_opt_t</b> * opt, uint32_t value, unsigned int index)</h3>
<p>Set the value of a CFGT_UINT32 (32-bit unsigned) option, given a <b>cfg_opt_t</b> pointer.</p>
<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)
<br/>
<i>value</i> The value to set.
<br/>
<i>index</i> Index in the value array to modify; must be 0 unless CFGF_LIST is set.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>CFG_FAIL</b>, <b>CFG_SUCCESS</b>, <b>CFGF_MODIFIED</b>, <b>CFGT_UINT32</b>, <b>cfg_opt_t::flags</b>, <b>cfg_opt_t::type</b>, and <b>cfg_value_t::u32</b>.</p> <h3>DLLIMPORT int __export cfg_opt_setnuint64 (<b>cfg_opt_t</b> * opt, uint64_t value, unsigned int index)</h3>
<p>Set the value of a CFGT_UINT64 (64-bit unsigned) option, given a <b>cfg_opt_t</b> pointer.</p>
<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)
<br/>
<i>value</i> The value to set.
<br/>
<i>index</i> Index in the value array to modify; must be 0 unless CFGF_LIST is set.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>CFG_FAIL</b>, <b>CFG_SUCCESS</b>, <b>CFGF_MODIFIED</b>, <b>CFGT_UINT64</b>, <b>cfg_opt_t::flags</b>, <b>cfg_opt_t::type</b>, and <b>cfg_value_t::u64</b>.</p> <h3>DLLIMPORT int __export cfg_opt_setnuint8 (<b>cfg_opt_t</b> * opt, uint8_t value, unsigned int index)</h3>
<p>Set the value of a CFGT_UINT8 (8-bit unsigned) option, given a <b>cfg_opt_t</b> pointer.</p>
<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)
<br/>
<i>value</i> The value to set.
<br/>
<i>index</i> Index in the value array to modify; must be 0 unless CFGF_LIST is set.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>CFG_FAIL</b>, <b>CFG_SUCCESS</b>, <b>CFGF_MODIFIED</b>, <b>CFGT_UINT8</b>, <b>cfg_opt_t::flags</b>, <b>cfg_opt_t::type</b>, and <b>cfg_value_t::u8</b>.</p> <h3>DLLIMPORT unsigned int __export cfg_opt_size (<b>cfg_opt_t</b> * opt)</h3>
<p>Return the number of values this option has. If no default value is given for the option and no value was found in the config file, 0 will be returned (ie, the option value is not set at all).</p>
<p><b>Parameters</b></p>
<p><i>opt</i> The option structure (eg, as returned from <b>cfg_getopt()</b>)</p>
<p>References <b>cfg_opt_t::nvalues</b>.</p> <h3>DLLIMPORT int __export cfg_parse (<b>cfg_t</b> * cfg, const char * filename)</h3>
<p>Parse a configuration file. Tilde expansion is performed on the filename before it is opened. After a configuration file has been initialized (with <b>cfg_init()</b>) and parsed (with <b>cfg_parse()</b>), the values can be read with the cfg_getXXX functions.</p>

<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context as returned from <b>cfg_init()</b>.
<br/>
<i>filename</i> The name of the file to parse.</p>
<p><b>Returns</b></p>
<p>On success, CFG_SUCCESS is returned. If the file couldn't be opened for reading, CFG_FILE_ERROR is returned. On all other errors, CFG_PARSE_ERROR is returned and <b>cfg_error()</b> was called with a descriptive error message.</p>
<p>References <b>CFG_FILE_ERROR</b>, <b>cfg_t::filename</b>, and <b>cfg_t::path</b>.</p> <h3>DLLIMPORT int __export cfg_parse_boolean (const char * s)</h3>
<p>Parse a boolean option string. Accepted &quot;true&quot; values are &quot;true&quot;, &quot;on&quot; and &quot;yes&quot;, and accepted &quot;false&quot; values are &quot;false&quot;, &quot;off&quot; and &quot;no&quot;.</p>

<p><b>Returns</b></p>
<p>Returns 1 or 0 (true/false) if the string was parsed correctly, or -1 if an error occurred.</p>
<p>References <b>CFG_FAIL</b>.</p> <h3>DLLIMPORT int __export cfg_parse_buf (<b>cfg_t</b> * cfg, const char * buf)</h3>
<p>Same as <b>cfg_parse()</b> above, but takes a character buffer as argument. Diagnostics use cfg-&gt;filename for their `file:line` prefix. Set it, to a heap-allocated string, before calling to make errors from an in-memory buffer point at the real source file; ownership transfers to the library, which frees it. When left unset it defaults to &quot;[buf]&quot;. This mirrors <b>cfg_parse_fp()</b>.</p>

<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context as returned from <b>cfg_init()</b>.
<br/>
<i>buf</i> A zero-terminated string with configuration directives.</p>
<p><b>See also</b></p>
<p><b>cfg_parse()</b></p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>CFG_FILE_ERROR</b>, <b>CFG_PARSE_ERROR</b>, <b>CFG_SUCCESS</b>, and <b>cfg_t::filename</b>.</p> <h3>DLLIMPORT int __export cfg_parse_fp (<b>cfg_t</b> * cfg, FILE * fp)</h3>
<p>Same as <b>cfg_parse()</b> above, but takes an already opened file as argument. Reading begins at the current position. After parsing, the position is not reset. The caller is responsible for closing the file.</p>

<p>Diagnostics use cfg-&gt;filename for their `file:line` prefix. Set it, to a heap-allocated string, before calling to name the source; ownership transfers to the library, which frees it. When left unset it defaults to &quot;FILE&quot;.</p>

<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context as returned from <b>cfg_init()</b>.
<br/>
<i>fp</i> An open file stream.</p>
<p><b>See also</b></p>
<p><b>cfg_parse()</b></p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>CFG_PARSE_ERROR</b>, <b>CFG_SUCCESS</b>, <b>cfg_t::filename</b>, and <b>cfg_t::line</b>.</p> <h3>DLLIMPORT int __export cfg_print (<b>cfg_t</b> * cfg, FILE * fp)</h3>
<p>Print the options and values to a file. Note that options in any included file are expanded and printed directly to the file. Option values given with environment variables in the parsed input are also printed expanded. This means that if you parse a configuration file you can't expect that the output from this function is identical to the initial file.</p>

<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>fp</i> File stream to print to, use stdout to print to the screen.</p>
<p><b>See also</b></p>
<p><b>cfg_print_func_t</b>, <b>cfg_set_print_func</b></p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>CFGF_JSON_LISTS</b>, and <b>cfg_t::flags</b>.</p> <h3>DLLIMPORT int __export cfg_print_indent (<b>cfg_t</b> * cfg, FILE * fp, int indent)</h3>
<p>Print the options and values to a file. Same as cfg_print, but with the indentation level specified.</p>
<p><b>See also</b></p>
<p><b>cfg_print</b></p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>CFGF_JSON_LISTS</b>, and <b>cfg_t::flags</b>.</p> <h3>DLLIMPORT int __export cfg_rmnsec (<b>cfg_t</b> * cfg, const char * name, unsigned int index)</h3>
<p>Indexed version of <b>cfg_rmsec()</b>, used for CFGF_MULTI sections.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the section.
<br/>
<i>index</i> Index of the section to remove. Zero based.</p>
<p><b>See also</b></p>
<p><b>cfg_rmsec</b></p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p> <h3>DLLIMPORT int __export cfg_rmsec (<b>cfg_t</b> * cfg, const char * name)</h3>
<p>Removes and frees a config section. This is the same as calling cfg_rmnsec with index 0.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the section.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p> <h3>DLLIMPORT int __export cfg_rmtsec (<b>cfg_t</b> * cfg, const char * name, const char * title)</h3>
<p>Removes and frees a section given the title, used for section with the CFGF_TITLE flag set.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the section.
<br/>
<i>title</i> The title of this section. The CFGF_TITLE flag must have been set for this option.</p>
<p><b>See also</b></p>
<p><b>cfg_rmsec</b></p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p> <h3>DLLIMPORT char *__export cfg_searchpath (cfg_searchpath_t * path, const char * file)</h3>
<p>Search the linked-list of <b>cfg_searchpath_t</b> for the specified file. If not NULL, the return value is freshly allocated and and should be freed by the caller.</p>

<p><b>Parameters</b></p>
<p><i>path</i> The linked list of <b>cfg_searchpath_t</b> structs, each containing a directory to be searched
<br/>
<i>file</i> The file for which to search</p>
<p><b>Returns</b></p>
<p>If the file is found on the searchpath then the full path to the file is returned. If not found, NULL is returned.</p> <h3>DLLIMPORT <b>cfg_errfunc_t</b> __export cfg_set_error_function (<b>cfg_t</b> * cfg, <b>cfg_errfunc_t</b> errfunc)</h3>
<p>Install a user-defined error reporting function.</p>
<p><b>Returns</b></p>
<p>The old error reporting function is returned.</p>
<p>References <b>cfg_t::errfunc</b>.</p> <h3>DLLIMPORT <b>cfg_print_filter_func_t</b> __export cfg_set_print_filter_func (<b>cfg_t</b> * cfg, <b>cfg_print_filter_func_t</b> pff)</h3>
<p>Install a user-defined print filter function. This callback is called for each option when printing cfg, or something above cfg if cfg is a section in some parent cfg. When cfg (or something above cfg) is printed, this filter is also inherited to child sections unless the child section has its own print filter.</p>

<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>pff</i> The print filter callback function.</p>
<p><b>Returns</b></p>
<p>The old print filter function is returned.</p>
<p><b>See also</b></p>
<p><b>cfg_print_filter_func_t</b></p>
<p>References <b>cfg_t::pff</b>.</p> <h3>DLLIMPORT <b>cfg_print_func_t</b> __export cfg_set_print_func (<b>cfg_t</b> * cfg, const char * name, <b>cfg_print_func_t</b> pf)</h3>
<p>Set a print callback function for an option given its name.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>pf</i> The print callback function.</p>
<p><b>See also</b></p>
<p><b>cfg_print_func_t</b></p> <h3>DLLIMPORT <b>cfg_validate_callback_t</b> __export cfg_set_validate_func (<b>cfg_t</b> * cfg, const char * name, <b>cfg_validate_callback_t</b> vf)</h3>
<p>Register a validating callback function for an option.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>vf</i> The validating callback function.</p>
<p><b>See also</b></p>
<p><b>cfg_validate_callback_t</b></p>
<p>References <b>cfg_t::flags</b>, <b>cfg_t::opts</b>, and <b>cfg_opt_t::validcb</b>.</p> <h3>DLLIMPORT <b>cfg_validate_callback2_t</b> __export cfg_set_validate_func2 (<b>cfg_t</b> * cfg, const char * name, <b>cfg_validate_callback2_t</b> vf)</h3>
<p>Register a validating callback function for an option. This callback is called for all cfg_set*() functions, although not cfg_opt_set*(), and can be used to check and modify a value/string *before* it is actually set. The regular callbacks are run after the fact and are only called when parsing a buffer or file.</p>

<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>vf</i> The validating callback function.</p>
<p><b>See also</b></p>
<p><b>cfg_validate_callback2_t</b></p>
<p>References <b>cfg_t::flags</b>, <b>cfg_t::opts</b>, and <b>cfg_opt_t::validcb2</b>.</p> <h3>DLLIMPORT int __export cfg_setbool (<b>cfg_t</b> * cfg, const char * name, <b>cfg_bool_t</b> value)</h3>
<p>Set the value of a boolean option given its name.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>value</i> The value to set. If the option is a list (the CFGF_LIST flag is set), only the first value (with index 0) is set.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p> <h3>DLLIMPORT int __export cfg_setcomment (<b>cfg_t</b> * cfg, const char * name, char * comment)</h3>
<p>Annotate an option given its name. All options can be annotated as long as the CFGF_COMMENTS flag is given to <b>cfg_init()</b>.</p>

<p>When calling <b>cfg_print()</b>, annotations are saved as a C style one-liner comment before each option.</p>

<p>When calling <b>cfg_parse()</b>, only one-liner comments preceding an option are read and used to annotate the option.</p>

<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>comment</i> The annotation</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure. This function will fail if memory for the new comment cannot be allocated.</p> <h3>DLLIMPORT int __export cfg_setfloat (<b>cfg_t</b> * cfg, const char * name, double value)</h3>
<p>Set the value of a floating point option given its name.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>value</i> The value to set. If the option is a list (the CFGF_LIST flag is set), only the first value (with index 0) is set.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p> <h3>DLLIMPORT int __export cfg_setint (<b>cfg_t</b> * cfg, const char * name, long int value)</h3>
<p>Set the value of an integer option given its name.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>value</i> The value to set. If the option is a list (the CFGF_LIST flag is set), only the first value (with index 0) is set.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p> <h3>DLLIMPORT int __export cfg_setint16 (<b>cfg_t</b> * cfg, const char * name, int16_t value)</h3>
<p>Set the value of a CFGT_INT16 (16-bit signed) option.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>value</i> The value to set.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p> <h3>DLLIMPORT int __export cfg_setint32 (<b>cfg_t</b> * cfg, const char * name, int32_t value)</h3>
<p>Set the value of a CFGT_INT32 (32-bit signed) option.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>value</i> The value to set.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p> <h3>DLLIMPORT int __export cfg_setint64 (<b>cfg_t</b> * cfg, const char * name, int64_t value)</h3>
<p>Set the value of a CFGT_INT64 (64-bit signed) option.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>value</i> The value to set.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p> <h3>DLLIMPORT int __export cfg_setint8 (<b>cfg_t</b> * cfg, const char * name, int8_t value)</h3>
<p>Set the value of a CFGT_INT8 (8-bit signed) option.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>value</i> The value to set.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p> <h3>DLLIMPORT int __export cfg_setlist (<b>cfg_t</b> * cfg, const char * name, unsigned int nvalues, ...)</h3>
<p>Set values for a list option. All existing values are replaced with the new ones.</p>

<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>nvalues</i> Number of values to set.
<br/>
<i>...</i> The values to set, the type must match the type of the option and the number of values must be equal to the nvalues parameter.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>CFG_FAIL</b>, <b>CFG_SUCCESS</b>, <b>CFGF_LIST</b>, and <b>cfg_opt_t::flags</b>.</p> <h3>DLLIMPORT int cfg_setmulti (<b>cfg_t</b> * cfg, const char * name, unsigned int nvalues, char ** values)</h3>
<p>Set an option (create an instance of an option).</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>nvalues</i> The number of values to set for the option.
<br/>
<i>values</i> The value(s) for the option.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>CFG_FAIL</b>.</p> <h3>DLLIMPORT int __export cfg_setnbool (<b>cfg_t</b> * cfg, const char * name, <b>cfg_bool_t</b> value, unsigned int index)</h3>
<p>Set a value of a boolean option given its name and index.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>value</i> The value to set.
<br/>
<i>index</i> The index in the option value array that should be modified. It is an error to set values with indices larger than 0 for options without the CFGF_LIST flag set.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p> <h3>DLLIMPORT int __export cfg_setnfloat (<b>cfg_t</b> * cfg, const char * name, double value, unsigned int index)</h3>
<p>Set a value of a floating point option given its name and index.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>value</i> The value to set.
<br/>
<i>index</i> The index in the option value array that should be modified. It is an error to set values with indices larger than 0 for options without the CFGF_LIST flag set.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>CFG_FAIL</b>, and <b>cfg_opt_t::validcb2</b>.</p> <h3>DLLIMPORT int __export cfg_setnint (<b>cfg_t</b> * cfg, const char * name, long int value, unsigned int index)</h3>
<p>Set a value of an integer option given its name and index.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>value</i> The value to set.
<br/>
<i>index</i> The index in the option value array that should be modified. It is an error to set values with indices larger than 0 for options without the CFGF_LIST flag set.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>CFG_FAIL</b>, and <b>cfg_opt_t::validcb2</b>.</p> <h3>DLLIMPORT int __export cfg_setnint16 (<b>cfg_t</b> * cfg, const char * name, int16_t value, unsigned int index)</h3>
<p>Set a value of a CFGT_INT16 (16-bit signed) option at a given list index.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>value</i> The value to set.
<br/>
<i>index</i> Index in the value array to modify; must be 0 unless CFGF_LIST is set.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>CFG_FAIL</b>, and <b>cfg_opt_t::validcb2</b>.</p> <h3>DLLIMPORT int __export cfg_setnint32 (<b>cfg_t</b> * cfg, const char * name, int32_t value, unsigned int index)</h3>
<p>Set a value of a CFGT_INT32 (32-bit signed) option at a given list index.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>value</i> The value to set.
<br/>
<i>index</i> Index in the value array to modify; must be 0 unless CFGF_LIST is set.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>CFG_FAIL</b>, and <b>cfg_opt_t::validcb2</b>.</p> <h3>DLLIMPORT int __export cfg_setnint64 (<b>cfg_t</b> * cfg, const char * name, int64_t value, unsigned int index)</h3>
<p>Set a value of a CFGT_INT64 (64-bit signed) option at a given list index.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>value</i> The value to set.
<br/>
<i>index</i> Index in the value array to modify; must be 0 unless CFGF_LIST is set.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>CFG_FAIL</b>, and <b>cfg_opt_t::validcb2</b>.</p> <h3>DLLIMPORT int __export cfg_setnint8 (<b>cfg_t</b> * cfg, const char * name, int8_t value, unsigned int index)</h3>
<p>Set a value of a CFGT_INT8 (8-bit signed) option at a given list index.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>value</i> The value to set.
<br/>
<i>index</i> Index in the value array to modify; must be 0 unless CFGF_LIST is set.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>CFG_FAIL</b>, and <b>cfg_opt_t::validcb2</b>.</p> <h3>DLLIMPORT int __export cfg_setnstr (<b>cfg_t</b> * cfg, const char * name, const char * value, unsigned int index)</h3>
<p>Set a value of a boolean option given its name and index.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>value</i> The value to set. Memory for the string is allocated and the value is copied. Any privious string value is freed.
<br/>
<i>index</i> The index in the option value array that should be modified. It is an error to set values with indices larger than 0 for options without the CFGF_LIST flag set.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>CFG_FAIL</b>, and <b>cfg_opt_t::validcb2</b>.</p> <h3>DLLIMPORT int __export cfg_setnuint16 (<b>cfg_t</b> * cfg, const char * name, uint16_t value, unsigned int index)</h3>
<p>Set a value of a CFGT_UINT16 (16-bit unsigned) option at a given list index.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>value</i> The value to set.
<br/>
<i>index</i> Index in the value array to modify; must be 0 unless CFGF_LIST is set.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>CFG_FAIL</b>, and <b>cfg_opt_t::validcb2</b>.</p> <h3>DLLIMPORT int __export cfg_setnuint32 (<b>cfg_t</b> * cfg, const char * name, uint32_t value, unsigned int index)</h3>
<p>Set a value of a CFGT_UINT32 (32-bit unsigned) option at a given list index.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>value</i> The value to set.
<br/>
<i>index</i> Index in the value array to modify; must be 0 unless CFGF_LIST is set.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>CFG_FAIL</b>, and <b>cfg_opt_t::validcb2</b>.</p> <h3>DLLIMPORT int __export cfg_setnuint64 (<b>cfg_t</b> * cfg, const char * name, uint64_t value, unsigned int index)</h3>
<p>Set a value of a CFGT_UINT64 (64-bit unsigned) option at a given list index.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>value</i> The value to set.
<br/>
<i>index</i> Index in the value array to modify; must be 0 unless CFGF_LIST is set.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>CFG_FAIL</b>, and <b>cfg_opt_t::validcb2</b>.</p> <h3>DLLIMPORT int __export cfg_setnuint8 (<b>cfg_t</b> * cfg, const char * name, uint8_t value, unsigned int index)</h3>
<p>Set a value of a CFGT_UINT8 (8-bit unsigned) option at a given list index.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>value</i> The value to set.
<br/>
<i>index</i> Index in the value array to modify; must be 0 unless CFGF_LIST is set.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p>
<p>References <b>CFG_FAIL</b>, and <b>cfg_opt_t::validcb2</b>.</p> <h3>DLLIMPORT <b>cfg_value_t</b> * cfg_setopt (<b>cfg_t</b> * cfg, <b>cfg_opt_t</b> * opt, const char * value)</h3>
<p>Set an option (create an instance of an option).</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>opt</i> The option definition.
<br/>
<i>value</i> The initial value for the option.</p>
<p><b>Returns</b></p>
<p>Returns a pointer to the value object.</p>
<p>References <b>cfg_value_t::boolean</b>, <b>CFG_SUCCESS</b>, <b>CFGF_DEFINIT</b>, <b>CFGF_IGNORE_UNKNOWN</b>, <b>CFGF_KEYSTRVAL</b>, <b>CFGF_LIST</b>, <b>CFGF_MODIFIED</b>, <b>CFGF_MULTI</b>, <b>CFGF_NO_TITLE_DUPES</b>, <b>CFGF_NOCASE</b>, <b>CFGF_RESET</b>, <b>CFGF_TITLE</b>, <b>CFGF_USE_INCLUDE_FUNCTION</b>, <b>CFGT_BOOL</b>, <b>CFGT_FLOAT</b>, <b>CFGT_INT</b>, <b>CFGT_INT16</b>, <b>CFGT_INT32</b>, <b>CFGT_INT64</b>, <b>CFGT_INT8</b>, <b>CFGT_PTR</b>, <b>CFGT_RAWSEC</b>, <b>CFGT_SEC</b>, <b>CFGT_STR</b>, <b>CFGT_UINT16</b>, <b>CFGT_UINT32</b>, <b>CFGT_UINT64</b>, <b>CFGT_UINT8</b>, <b>cfg_t::errfunc</b>, <b>cfg_t::filename</b>, <b>cfg_opt_t::flags</b>, <b>cfg_t::flags</b>, <b>cfg_value_t::fpnumber</b>, <b>cfg_opt_t::freecb</b>, <b>cfg_value_t::i16</b>, <b>cfg_value_t::i32</b>, <b>cfg_value_t::i64</b>, <b>cfg_value_t::i8</b>, <b>cfg_t::line</b>, <b>cfg_opt_t::name</b>, <b>cfg_t::name</b>, <b>cfg_value_t::number</b>, <b>cfg_opt_t::nvalues</b>, <b>cfg_t::opts</b>, <b>cfg_opt_t::parsecb</b>, <b>cfg_t::path</b>, <b>cfg_simple_t::ptr</b>, <b>cfg_value_t::ptr</b>, <b>cfg_value_t::section</b>, <b>cfg_opt_t::simple_value</b>, <b>cfg_value_t::string</b>, <b>cfg_opt_t::subopts</b>, <b>cfg_t::title</b>, <b>cfg_opt_t::type</b>, <b>cfg_value_t::u16</b>, <b>cfg_value_t::u32</b>, <b>cfg_value_t::u64</b>, <b>cfg_value_t::u8</b>, and <b>cfg_opt_t::values</b>.</p> <h3>DLLIMPORT int __export cfg_setstr (<b>cfg_t</b> * cfg, const char * name, const char * value)</h3>
<p>Set the value of a string option given its name.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>value</i> The value to set. Memory for the string is allocated and the value is copied. Any previous string value is freed. If the option is a list (the CFGF_LIST flag is set), only the first value (with index 0) is set.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p> <h3>DLLIMPORT int __export cfg_setuint16 (<b>cfg_t</b> * cfg, const char * name, uint16_t value)</h3>
<p>Set the value of a CFGT_UINT16 (16-bit unsigned) option.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>value</i> The value to set.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p> <h3>DLLIMPORT int __export cfg_setuint32 (<b>cfg_t</b> * cfg, const char * name, uint32_t value)</h3>
<p>Set the value of a CFGT_UINT32 (32-bit unsigned) option.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>value</i> The value to set.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p> <h3>DLLIMPORT int __export cfg_setuint64 (<b>cfg_t</b> * cfg, const char * name, uint64_t value)</h3>
<p>Set the value of a CFGT_UINT64 (64-bit unsigned) option.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>value</i> The value to set.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p> <h3>DLLIMPORT int __export cfg_setuint8 (<b>cfg_t</b> * cfg, const char * name, uint8_t value)</h3>
<p>Set the value of a CFGT_UINT8 (8-bit unsigned) option.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.
<br/>
<i>value</i> The value to set.</p>
<p><b>Returns</b></p>
<p>POSIX OK(0), or non-zero on failure.</p> <h3>DLLIMPORT unsigned int __export cfg_size (<b>cfg_t</b> * cfg, const char * name)</h3>
<p>Return the number of values this option has. If no default value is given for the option and no value was found in the config file, 0 will be returned (ie, the option value is not set at all).</p>

<p>Note that there is no way to *not* specify a default value for integers, floats and booleans. Ie, they always have default values (since 0 or NULL is a valid integer/float/boolean value). Only strings and lists may have no default value.</p>

<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.
<br/>
<i>name</i> The name of the option.</p> <h3>DLLIMPORT char *__export cfg_tilde_expand (const char * filename)</h3>
<p>Does tilde expansion (~ -&gt; $HOME) on the filename.</p>
<p><b>Returns</b></p>
<p>The expanded filename is returned. If a ~user was not found, the original filename is returned. In any case, a dynamically allocated string is returned, which should be free()'d by the caller.</p> <h3>DLLIMPORT const char *__export cfg_title (<b>cfg_t</b> * cfg)</h3>
<p>Return the title of a section.</p>
<p><b>Parameters</b></p>
<p><i>cfg</i> The configuration file context.</p>
<p><b>Returns</b></p>
<p>Returns the title, or 0 if there is no title. This string should not be modified.</p>
<p>References <b>cfg_t::title</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libConfuse from the source code.</p>

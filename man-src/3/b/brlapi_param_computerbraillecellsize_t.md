---
title: "brlapi_param_computerBrailleCellSize_t(3)"
name: "brlapi_param_computerbraillecellsize_t"
section: "3"
letter: "b"
url: "/docs/linux/man/3-brlapi_param_computerbraillecellsize_t/"
description: "brlapi_param.h"
---

<p>brlapi_param.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include 'brlapi_keycodes.h'</code></pre><h3>Data Structures</h3><pre><code>struct brlapi_param_displaySize_t
struct brlapi_param_computerBrailleRowCells_t
struct brlapi_param_properties_t
#define BRLAPI_PARAM_CLIENT_PRIORITY_DEFAULT 50
#define BRLAPI_PARAM_CLIENT_PRIORITY_DISABLE 0
#define BRLAPI_PARAM_BOUND_COMMAND_CODES BRLAPI_PARAM_BOUND_COMMAND_KEYCODES
#define BRLAPI_PARAM_COMMAND_SHORT_NAME BRLAPI_PARAM_COMMAND_KEYCODE_NAME
#define BRLAPI_PARAM_COMMAND_LONG_NAME BRLAPI_PARAM_COMMAND_KEYCODE_SUMMARY
#define BRLAPI_PARAM_DEVICE_KEY_CODES BRLAPI_PARAM_DEFINED_DRIVER_KEYCODES
#define BRLAPI_PARAM_KEY_SHORT_NAME BRLAPI_PARAM_DRIVER_KEYCODE_NAME
#define BRLAPI_PARAM_KEY_LONG_NAME BRLAPI_PARAM_DRIVER_KEYCODE_SUMMARY
enum brlapi_param_t { BRLAPI_PARAM_SERVER_VERSION = 0, BRLAPI_PARAM_CLIENT_PRIORITY = 1, BRLAPI_PARAM_DRIVER_NAME = 2, BRLAPI_PARAM_DRIVER_CODE = 3, BRLAPI_PARAM_DRIVER_VERSION = 4, BRLAPI_PARAM_DEVICE_MODEL = 5, BRLAPI_PARAM_DEVICE_CELL_SIZE = 31, BRLAPI_PARAM_DISPLAY_SIZE = 6, BRLAPI_PARAM_DEVICE_IDENTIFIER = 7, BRLAPI_PARAM_DEVICE_SPEED = 8, BRLAPI_PARAM_DEVICE_ONLINE = 9, BRLAPI_PARAM_RETAIN_DOTS = 10, BRLAPI_PARAM_COMPUTER_BRAILLE_CELL_SIZE = 11, BRLAPI_PARAM_LITERARY_BRAILLE = 12, BRLAPI_PARAM_CURSOR_DOTS = 13, BRLAPI_PARAM_CURSOR_BLINK_PERIOD = 14, BRLAPI_PARAM_CURSOR_BLINK_PERCENTAGE = 15, BRLAPI_PARAM_RENDERED_CELLS = 16, BRLAPI_PARAM_SKIP_IDENTICAL_LINES = 17, BRLAPI_PARAM_AUDIBLE_ALERTS = 18, BRLAPI_PARAM_CLIPBOARD_CONTENT = 19, BRLAPI_PARAM_BOUND_COMMAND_KEYCODES = 20, BRLAPI_PARAM_COMMAND_KEYCODE_NAME = 21, BRLAPI_PARAM_COMMAND_KEYCODE_SUMMARY = 22, BRLAPI_PARAM_DEFINED_DRIVER_KEYCODES = 23, BRLAPI_PARAM_DRIVER_KEYCODE_NAME = 24, BRLAPI_PARAM_DRIVER_KEYCODE_SUMMARY = 25, BRLAPI_PARAM_COMPUTER_BRAILLE_ROWS_MASK = 26, BRLAPI_PARAM_COMPUTER_BRAILLE_ROW_CELLS = 27, BRLAPI_PARAM_COMPUTER_BRAILLE_TABLE = 28, BRLAPI_PARAM_LITERARY_BRAILLE_TABLE = 29, BRLAPI_PARAM_MESSAGE_LOCALE = 30, BRLAPI_PARAM_DRIVER_PROPERTY_VALUE = 32, BRLAPI_PARAM_COUNT = 33 }
enum brlapi_param_type_t { BRLAPI_PARAM_TYPE_STRING, BRLAPI_PARAM_TYPE_BOOLEAN, BRLAPI_PARAM_TYPE_UINT8, BRLAPI_PARAM_TYPE_UINT16, BRLAPI_PARAM_TYPE_UINT32, BRLAPI_PARAM_TYPE_UINT64, BRLAPI_PARAM_TYPE_KEYCODE = BRLAPI_PARAM_TYPE_UINT64 }
typedef uint64_t brlapi_param_subparam_t
typedef uint8_t brlapi_param_bool_t
typedef uint32_t brlapi_param_serverVersion_t
typedef uint32_t brlapi_param_clientPriority_t
typedef char * brlapi_param_driverName_t
typedef char * brlapi_param_driverCode_t
typedef char * brlapi_param_driverVersion_t
typedef char * brlapi_param_deviceModel_t
typedef uint8_t brlapi_param_deviceCellSize_t
typedef char * brlapi_param_deviceIdentifier_t
typedef uint32_t brlapi_param_deviceSpeed_t
typedef brlapi_param_bool_t brlapi_param_deviceOnline_t
typedef brlapi_param_bool_t brlapi_param_retainDots_t
typedef uint8_t brlapi_param_computerBrailleCellSize_t
typedef brlapi_param_bool_t brlapi_param_literaryBraille_t
typedef uint8_t brlapi_param_cursorDots_t
typedef uint32_t brlapi_param_cursorBlinkPeriod_t
typedef uint8_t brlapi_param_cursorBlinkPercentage_t
typedef uint8_t * brlapi_param_renderedCells_t
typedef brlapi_param_bool_t brlapi_param_skipIdenticalLines_t
typedef brlapi_param_bool_t brlapi_param_audibleAlerts_t
typedef char * brlapi_param_clipboardContent_t
typedef brlapi_keyCode_t brlapi_param_commandKeycode_t
typedef char * brlapi_param_commandKeycodeName_t
typedef char * brlapi_param_commandKeycodeSummary_t
typedef brlapi_keyCode_t brlapi_param_driverKeycode_t
typedef char * brlapi_param_driverKeycodeName_t
typedef char * brlapi_param_driverKeycodeSummary_t
typedef uint8_t brlapi_param_computerBrailleRowsMask_t[544]
typedef char * brlapi_param_computerBrailleTable_t
typedef char * brlapi_param_literaryBrailleTable_t
typedef char * brlapi_param_messageLocale_t
typedef uint64_t brlapi_param_driverPropertyValue_t
typedef brlapi_param_commandKeycode_t brlapi_param_commandCode_t
typedef brlapi_param_commandKeycodeName_t brlapi_param_commandShortName_t
typedef brlapi_param_commandKeycodeSummary_t brlapi_param_commandLongName_t
typedef brlapi_param_driverKeycode_t brlapi_param_keyCode_t
typedef brlapi_param_driverKeycodeName_t brlapi_param_keyShortName_t
typedef brlapi_param_driverKeycodeSummary_t brlapi_param_keyLongName_t
const brlapi_param_properties_t * brlapi_getParameterProperties (brlapi_param_t parameter)</code></pre><h2>Macro Definition Documentation</h2> <h3>#define BRLAPI_PARAM_BOUND_COMMAND_CODES <b>BRLAPI_PARAM_BOUND_COMMAND_KEYCODES</b></h3>
<p>Deprecated in BRLTTY-6.2 - use BRLAPI_PARAM_BOUND_COMMAND_KEYCODES</p> <h3>#define BRLAPI_PARAM_CLIENT_PRIORITY_DEFAULT 50</h3>
<p>Default value for BRLAPI_PARAM_CLIENT_PRIORITY</p> <h3>#define BRLAPI_PARAM_CLIENT_PRIORITY_DISABLE 0</h3>
<p>Value for BRLAPI_PARAM_CLIENT_PRIORITY which actually disables input and output</p> <h3>#define BRLAPI_PARAM_COMMAND_LONG_NAME <b>BRLAPI_PARAM_COMMAND_KEYCODE_SUMMARY</b></h3>
<p>Deprecated in BRLTTY-6.2 - use BRLAPI_PARAM_COMMAND_KEYCODE_SUMMARY</p> <h3>#define BRLAPI_PARAM_COMMAND_SHORT_NAME <b>BRLAPI_PARAM_COMMAND_KEYCODE_NAME</b></h3>
<p>Deprecated in BRLTTY-6.2 - use BRLAPI_PARAM_COMMAND_KEYCODE_NAME</p> <h3>#define BRLAPI_PARAM_DEVICE_KEY_CODES <b>BRLAPI_PARAM_DEFINED_DRIVER_KEYCODES</b></h3>
<p>Deprecated in BRLTTY-6.2 - use BRLAPI_PARAM_DEFINED_DRIVER_KEYCODES</p> <h3>#define BRLAPI_PARAM_KEY_LONG_NAME <b>BRLAPI_PARAM_DRIVER_KEYCODE_SUMMARY</b></h3>
<p>Deprecated in BRLTTY-6.2 - use BRLAPI_PARAM_DRIVER_KEYCODE_SUMMARY</p> <h3>#define BRLAPI_PARAM_KEY_SHORT_NAME <b>BRLAPI_PARAM_DRIVER_KEYCODE_NAME</b></h3>
<p>Deprecated in BRLTTY-6.2 - use BRLAPI_PARAM_DRIVER_KEYCODE_NAME</p> <h2>Typedef Documentation</h2> <h3>typedef <b>brlapi_param_bool_t</b> <b>brlapi_param_audibleAlerts_t</b></h3>
<p>Type to be used for BRLAPI_PARAM_AUDIBLE_ALERTS</p> <h3>typedef uint8_t <b>brlapi_param_bool_t</b></h3>
<p>Type to be used for boolean parameters</p> <h3>typedef uint32_t <b>brlapi_param_clientPriority_t</b></h3>
<p>Type to be used for BRLAPI_PARAM_CLIENT_PRIORITY</p> <h3>typedef char* <b>brlapi_param_clipboardContent_t</b></h3>
<p>Type to be used for BRLAPI_PARAM_CLIPBOARD_CONTENT</p> <h3>typedef <b>brlapi_param_commandKeycode_t</b> <b>brlapi_param_commandCode_t</b></h3>
<p>Deprecated in BRLTTY-6.2 - use <b>brlapi_param_commandKeycode_t</b></p> <h3>typedef <b>brlapi_keyCode_t</b> <b>brlapi_param_commandKeycode_t</b></h3>
<p>Type to be used for BRLAPI_PARAM_BOUND_COMMAND_KEYCODES</p> <h3>typedef char* <b>brlapi_param_commandKeycodeName_t</b></h3>
<p>Type to be used for BRLAPI_PARAM_COMMAND_KEYCODE_NAME</p> <h3>typedef char* <b>brlapi_param_commandKeycodeSummary_t</b></h3>
<p>Type to be used for BRLAPI_PARAM_COMMAND_KEYCODE_SUMMARY</p> <h3>typedef <b>brlapi_param_commandKeycodeSummary_t</b> <b>brlapi_param_commandLongName_t</b></h3>
<p>Deprecated in BRLTTY-6.2 - use <b>brlapi_param_commandKeycodeSummary_t</b></p> <h3>typedef <b>brlapi_param_commandKeycodeName_t</b> <b>brlapi_param_commandShortName_t</b></h3>
<p>Deprecated in BRLTTY-6.2 - use <b>brlapi_param_commandKeycodeName_t</b></p> <h3>typedef uint8_t <b>brlapi_param_computerBrailleCellSize_t</b></h3>
<p>Type to be used for BRLAPI_PARAM_COMPUTER_BRAILLE_CELL_SIZE</p> <h3>typedef uint8_t brlapi_param_computerBrailleRowsMask_t[544]</h3>
<p>Type to be used for BRLAPI_PARAM_COMPUTER_BRAILLE_ROWS_MASK</p> <h3>typedef char* <b>brlapi_param_computerBrailleTable_t</b></h3>
<p>Type to be used for BRLAPI_PARAM_COMPUTER_BRAILLE_TABLE</p> <h3>typedef uint8_t <b>brlapi_param_cursorBlinkPercentage_t</b></h3>
<p>Type to be used for BRLAPI_PARAM_CURSOR_BLINK_PERCENTAGE</p> <h3>typedef uint32_t <b>brlapi_param_cursorBlinkPeriod_t</b></h3>
<p>Type to be used for BRLAPI_PARAM_CURSOR_BLINK_PERIOD</p> <h3>typedef uint8_t <b>brlapi_param_cursorDots_t</b></h3>
<p>Type to be used for BRLAPI_PARAM_CURSOR_DOTS</p> <h3>typedef uint8_t <b>brlapi_param_deviceCellSize_t</b></h3>
<p>Type to be used for BRLAPI_PARAM_DEVICE_CELL_SIZE</p> <h3>typedef char* <b>brlapi_param_deviceIdentifier_t</b></h3>
<p>Type to be used for BRLAPI_PARAM_DEVICE_IDENTIFIER</p> <h3>typedef char* <b>brlapi_param_deviceModel_t</b></h3>
<p>Type to be used for BRLAPI_PARAM_DEVICE_MODEL</p> <h3>typedef <b>brlapi_param_bool_t</b> <b>brlapi_param_deviceOnline_t</b></h3>
<p>Type to be used for BRLAPI_PARAM_DEVICE_ONLINE</p> <h3>typedef uint32_t <b>brlapi_param_deviceSpeed_t</b></h3>
<p>Type to be used for BRLAPI_PARAM_DEVICE_SPEED</p> <h3>typedef char* <b>brlapi_param_driverCode_t</b></h3>
<p>Type to be used for BRLAPI_PARAM_DRIVER_CODE</p> <h3>typedef <b>brlapi_keyCode_t</b> <b>brlapi_param_driverKeycode_t</b></h3>
<p>Type to be used for BRLAPI_PARAM_DEFINED_DRIVER_KEYCODES</p> <h3>typedef char* <b>brlapi_param_driverKeycodeName_t</b></h3>
<p>Type to be used for BRLAPI_PARAM_DRIVER_KEYCODE_NAME</p> <h3>typedef char* <b>brlapi_param_driverKeycodeSummary_t</b></h3>
<p>Type to be used for BRLAPI_PARAM_DRIVER_KEYCODE_SUMMARY</p> <h3>typedef char* <b>brlapi_param_driverName_t</b></h3>
<p>Type to be used for BRLAPI_PARAM_DRIVER_NAME</p> <h3>typedef uint64_t <b>brlapi_param_driverPropertyValue_t</b></h3>
<p>Type to be used for BRLAPI_PARAM_DRIVER_PROPERTY_VALUE</p> <h3>typedef char* <b>brlapi_param_driverVersion_t</b></h3>
<p>Type to be used for BRLAPI_PARAM_DRIVER_VERSION</p> <h3>typedef <b>brlapi_param_driverKeycode_t</b> <b>brlapi_param_keyCode_t</b></h3>
<p>Deprecated in BRLTTY-6.2 - use <b>brlapi_param_driverKeycode_t</b></p> <h3>typedef <b>brlapi_param_driverKeycodeSummary_t</b> <b>brlapi_param_keyLongName_t</b></h3>
<p>Deprecated in BRLTTY-6.2 - use <b>brlapi_param_driverKeycodeSummary_t</b></p> <h3>typedef <b>brlapi_param_driverKeycodeName_t</b> <b>brlapi_param_keyShortName_t</b></h3>
<p>Deprecated in BRLTTY-6.2 - use <b>brlapi_param_driverKeycodeName_t</b></p> <h3>typedef <b>brlapi_param_bool_t</b> <b>brlapi_param_literaryBraille_t</b></h3>
<p>Type to be used for BRLAPI_PARAM_LITERARY_BRAILLE</p> <h3>typedef char* <b>brlapi_param_literaryBrailleTable_t</b></h3>
<p>Type to be used for BRLAPI_PARAM_LITERARY_BRAILLE_TABLE</p> <h3>typedef char* <b>brlapi_param_messageLocale_t</b></h3>
<p>Type to be used for BRLAPI_PARAM_MESSAGE_LOCALE</p> <h3>typedef uint8_t* <b>brlapi_param_renderedCells_t</b></h3>
<p>Type to be used for BRLAPI_PARAM_RENDERED_CELLS</p> <h3>typedef <b>brlapi_param_bool_t</b> <b>brlapi_param_retainDots_t</b></h3>
<p>Type to be used for BRLAPI_PARAM_RETAIN_DOTS</p> <h3>typedef uint32_t <b>brlapi_param_serverVersion_t</b></h3>
<p>Type to be used for BRLAPI_PARAM_SERVER_VERSION</p> <h3>typedef <b>brlapi_param_bool_t</b> <b>brlapi_param_skipIdenticalLines_t</b></h3>
<p>Type to be used for BRLAPI_PARAM_SKIP_IDENTICAL_LINES</p> <h3>typedef uint64_t <b>brlapi_param_subparam_t</b></h3>
<p>Type to be used for specifying a sub-parameter</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>brlapi_param_type_t</b></h3>
<p>Enumeration of parameter value types</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>BRLAPI_PARAM_TYPE_STRING </i></b></dt> 
<dd>Parameter is a string of UTF-8 characters</dd> 
<dt><b><i>BRLAPI_PARAM_TYPE_BOOLEAN </i></b></dt> 
<dd>Parameter is one or more booleans represented by a uint8_t</dd> 
<dt><b><i>BRLAPI_PARAM_TYPE_UINT8 </i></b></dt> 
<dd>Parameter is one or more 8-bit unsigned integers</dd> 
<dt><b><i>BRLAPI_PARAM_TYPE_UINT16 </i></b></dt> 
<dd>Parameter is one or more 16-bit unsigned integers</dd> 
<dt><b><i>BRLAPI_PARAM_TYPE_UINT32 </i></b></dt> 
<dd>Parameter is one or more 32-bit unsigned integers</dd> 
<dt><b><i>BRLAPI_PARAM_TYPE_UINT64 </i></b></dt> 
<dd>Parameter is one or more 64-bit unsigned integers</dd> 
<dt><b><i>BRLAPI_PARAM_TYPE_KEYCODE </i></b></dt> 
<dd>Parameter is one or more key codes</dd>
</dl> <h2>Function Documentation</h2> <h3>const <b>brlapi_param_properties_t</b> * brlapi_getParameterProperties (<b>brlapi_param_t</b> parameter) [extern]</h3>
<p>Enumeration of parameter types Return a description of the properties of a parameter</p>

<p><b>Parameters</b></p>
<p><i>parameter</i> is the parameter whose properties describion shall be returned.</p>
<p><b>Returns</b></p>
<p>a pointer to the description of the properties of the parameter.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for BrlAPI from the source code.</p>

---
title: "brlapi_paramCallbackDescriptor_t(3)"
name: "brlapi_paramcallbackdescriptor_t"
section: "3"
letter: "b"
url: "/docs/linux/man/3-brlapi_paramcallbackdescriptor_t/"
description: "brlapi_parameterManagement – Parameter management"
---

<p>brlapi_parameterManagement – Parameter management</p>
<p> <br/> - How to manage BrlAPI parameters.</p>
 <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define BRLAPI_PARAMF_LOCAL 0X00
#define BRLAPI_PARAMF_GLOBAL 0X01
#define BRLAPI_PARAMF_SELF 0X02</code></pre><h3>Typedefs</h3><pre><code>typedef uint32_t brlapi_param_flags_t
typedef void(* brlapi_paramCallback_t) (brlapi_param_t parameter, brlapi_param_subparam_t subparam, brlapi_param_flags_t flags, void *priv, const void *data, size_t len)
typedef void * brlapi_paramCallbackDescriptor_t</code></pre><h3>Functions</h3><p>ssize_t BRLAPI_STDCALL brlapi_getParameter (brlapi_param_t parameter, brlapi_param_subparam_t subparam, brlapi_param_flags_t flags, void *data, size_t len) ssize_t BRLAPI_STDCALL brlapi__getParameter (brlapi_handle_t *handle, brlapi_param_t parameter, brlapi_param_subparam_t subparam, brlapi_param_flags_t flags, void *data, size_t len) void *BRLAPI_STDCALL brlapi_getParameterAlloc (brlapi_param_t parameter, brlapi_param_subparam_t subparam, brlapi_param_flags_t flags, size_t *len) void *BRLAPI_STDCALL brlapi__getParameterAlloc (brlapi_handle_t *handle, brlapi_param_t parameter, brlapi_param_subparam_t subparam, brlapi_param_flags_t flags, size_t *len) int BRLAPI_STDCALL brlapi_setParameter (brlapi_param_t parameter, brlapi_param_subparam_t subparam, brlapi_param_flags_t flags, const void *data, size_t len) int BRLAPI_STDCALL brlapi__setParameter (brlapi_handle_t *handle, brlapi_param_t parameter, brlapi_param_subparam_t subparam, brlapi_param_flags_t flags, const void *data, size_t len) brlapi_paramCallbackDescriptor_t BRLAPI_STDCALL brlapi_watchParameter (brlapi_param_t parameter, brlapi_param_subparam_t subparam, brlapi_param_flags_t flags, brlapi_paramCallback_t func, void *priv, void *data, size_t len) brlapi_paramCallbackDescriptor_t BRLAPI_STDCALL brlapi__watchParameter (brlapi_handle_t *handle, brlapi_param_t parameter, brlapi_param_subparam_t subparam, brlapi_param_flags_t flags, brlapi_paramCallback_t func, void *priv, void *data, size_t len) int BRLAPI_STDCALL brlapi_unwatchParameter (brlapi_paramCallbackDescriptor_t descriptor) int BRLAPI_STDCALL brlapi__unwatchParameter (brlapi_handle_t *handle, brlapi_paramCallbackDescriptor_t descriptor) enum brlapi_param_t { BRLAPI_PARAM_SERVER_VERSION = 0, BRLAPI_PARAM_CLIENT_PRIORITY = 1, BRLAPI_PARAM_DRIVER_NAME = 2, BRLAPI_PARAM_DRIVER_CODE = 3, BRLAPI_PARAM_DRIVER_VERSION = 4, BRLAPI_PARAM_DEVICE_MODEL = 5, BRLAPI_PARAM_DEVICE_CELL_SIZE = 31, BRLAPI_PARAM_DISPLAY_SIZE = 6, BRLAPI_PARAM_DEVICE_IDENTIFIER = 7, BRLAPI_PARAM_DEVICE_SPEED = 8, BRLAPI_PARAM_DEVICE_ONLINE = 9, BRLAPI_PARAM_RETAIN_DOTS = 10, BRLAPI_PARAM_COMPUTER_BRAILLE_CELL_SIZE = 11, BRLAPI_PARAM_LITERARY_BRAILLE = 12, BRLAPI_PARAM_CURSOR_DOTS = 13, BRLAPI_PARAM_CURSOR_BLINK_PERIOD = 14, BRLAPI_PARAM_CURSOR_BLINK_PERCENTAGE = 15, BRLAPI_PARAM_RENDERED_CELLS = 16, BRLAPI_PARAM_SKIP_IDENTICAL_LINES = 17, BRLAPI_PARAM_AUDIBLE_ALERTS = 18, BRLAPI_PARAM_CLIPBOARD_CONTENT = 19, BRLAPI_PARAM_BOUND_COMMAND_KEYCODES = 20, BRLAPI_PARAM_COMMAND_KEYCODE_NAME = 21, BRLAPI_PARAM_COMMAND_KEYCODE_SUMMARY = 22, BRLAPI_PARAM_DEFINED_DRIVER_KEYCODES = 23, BRLAPI_PARAM_DRIVER_KEYCODE_NAME = 24, BRLAPI_PARAM_DRIVER_KEYCODE_SUMMARY = 25, BRLAPI_PARAM_COMPUTER_BRAILLE_ROWS_MASK = 26, BRLAPI_PARAM_COMPUTER_BRAILLE_ROW_CELLS = 27, BRLAPI_PARAM_COMPUTER_BRAILLE_TABLE = 28, BRLAPI_PARAM_LITERARY_BRAILLE_TABLE = 29, BRLAPI_PARAM_MESSAGE_LOCALE = 30, BRLAPI_PARAM_DRIVER_PROPERTY_VALUE = 32, BRLAPI_PARAM_COUNT = 33 }</p><h2>Detailed Description</h2>
<p>There are several kinds of parameters:</p>
<ul> <li>states associated with the braille device itself, such as its size or parameters of the device port</li> <li>states of the BrlAPI connection itself, such as the displaying level or key passing preferences.</li> <li>general states such as the cut buffer,</li> <li>braille parameters: braille table, contraction, cursor shape, etc,</li> <li>browse parameters: line skip, beep, etc.</li>
</ul>
<p>Some of them are subdivided in subparameters. Others have only subparameter 0.</p>

<p>Some of them are read-only, others are read/write.</p>

<p>A client can either request the immediate content of a parameter by using <b>brlapi_getParameter()</b>; set the content of a parameter by using <b>brlapi_setParameter()</b>; or register a callback that may be called immediately and on each change of a given parameter, by using <b>brlapi_watchParameter()</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define BRLAPI_PARAMF_GLOBAL 0X01</h3>
<p>Refer to the global value instead of the value local to the connection</p> <h3>#define BRLAPI_PARAMF_LOCAL 0X00</h3>
<p>Refer to the value local to the connection instead of the global value</p> <h3>#define BRLAPI_PARAMF_SELF 0X02</h3>
<p>Specify whether to receive notifications of value self-changes</p> <h2>Typedef Documentation</h2> <h3>typedef uint32_t <b>brlapi_param_flags_t</b></h3>
<p>Flags for parameter requests</p> <h3>typedef void(* brlapi_paramCallback_t) (<b>brlapi_param_t</b> parameter, <b>brlapi_param_subparam_t</b> subparam, <b>brlapi_param_flags_t</b> flags, void *priv, const void *data, size_t len)</h3>
<p>Callback for parameter changes</p>

<p>When a parameter gets changed, application-defined callbacks set by the <b>brlapi_watchParameter()</b> function are called.</p>

<p><b>Parameters</b></p>
<p><i>parameter</i> is the parameter that changed;
<br/>
<i>subparam</i> is a specific instance of the parameter;
<br/>
<i>flags</i> specify which value and how it was changed;
<br/>
<i>priv</i> is the void pointer that was passed to the brlapi_watchParameter call which registered the callback;
<br/>
<i>data</i> is a buffer containing the new value of the parameter;
<br/>
<i>len</i> is the size of the data.</p>
<p>This callback only gets called when the application calls some brlapi_ function (i.e. BrlAPI gets direct control of the execution), BrlAPI itself does not start a separate thread or such.</p>

<p>If an application wants to see such event trigger a callback getting called e.g. in another thread, it can use <b>brlapi_pause()</b> to give BrlAPI an opportunity to receive messages and call the callbacks.</p> <h3>typedef void* <b>brlapi_paramCallbackDescriptor_t</b></h3>
<p>Type for callback descriptors This is returned by brlapi_watchParameter, to be passed to brlapi_unwatchParameter.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>brlapi_param_t</b></h3>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>BRLAPI_PARAM_SERVER_VERSION </i></b></dt> 
<dd>Version of the server: uint32_t</dd> 
<dt><b><i>BRLAPI_PARAM_CLIENT_PRIORITY </i></b></dt> 
<dd>Priority of the client: uint32_t (from 0 through 100, default is 50)</dd> 
<dt><b><i>BRLAPI_PARAM_DRIVER_NAME </i></b></dt> 
<dd>Full name of the driver: string</dd> 
<dt><b><i>BRLAPI_PARAM_DRIVER_CODE </i></b></dt> 
<dd>Code (short name) of the driver: string</dd> 
<dt><b><i>BRLAPI_PARAM_DRIVER_VERSION </i></b></dt> 
<dd>Version of the driver: string</dd> 
<dt><b><i>BRLAPI_PARAM_DEVICE_MODEL </i></b></dt> 
<dd>Model of the device: string</dd> 
<dt><b><i>BRLAPI_PARAM_DEVICE_CELL_SIZE </i></b></dt> 
<dd>Number of dots in a cell: uint8_t</dd> 
<dt><b><i>BRLAPI_PARAM_DISPLAY_SIZE </i></b></dt> 
<dd>Dimensions of the braille display: { uint32_t columns; uint32_t rows; }</dd> 
<dt><b><i>BRLAPI_PARAM_DEVICE_IDENTIFIER </i></b></dt> 
<dd>Identifier of the device: string</dd> 
<dt><b><i>BRLAPI_PARAM_DEVICE_SPEED </i></b></dt> 
<dd>Speed of the device: uint32_t</dd> 
<dt><b><i>BRLAPI_PARAM_DEVICE_ONLINE </i></b></dt> 
<dd>Device is online: boolean</dd> 
<dt><b><i>BRLAPI_PARAM_RETAIN_DOTS </i></b></dt> 
<dd>Pass dot combinations (rather than characters): boolean</dd> 
<dt><b><i>BRLAPI_PARAM_COMPUTER_BRAILLE_CELL_SIZE </i></b></dt> 
<dd>Number of dots used to render a computer braille character: uint8_t (8 or 6)</dd> 
<dt><b><i>BRLAPI_PARAM_LITERARY_BRAILLE </i></b></dt> 
<dd>Whether braille is literary (rather than computer): boolean</dd> 
<dt><b><i>BRLAPI_PARAM_CURSOR_DOTS </i></b></dt> 
<dd>Representation of the cursor: uint8_t (ISO 11548-1)</dd> 
<dt><b><i>BRLAPI_PARAM_CURSOR_BLINK_PERIOD </i></b></dt> 
<dd>Blinking period of the cursor: uint32_t (milliseconds)</dd> 
<dt><b><i>BRLAPI_PARAM_CURSOR_BLINK_PERCENTAGE </i></b></dt> 
<dd>Portion of the blinking period that the cursor is visible: uint8_t (from 0 through 100)</dd> 
<dt><b><i>BRLAPI_PARAM_RENDERED_CELLS </i></b></dt> 
<dd>Cells rendered by the client: uint8_t[] (ISO 11548-1), one cell per element</dd> 
<dt><b><i>BRLAPI_PARAM_SKIP_IDENTICAL_LINES </i></b></dt> 
<dd>Whether to skip identical screen lines: boolean</dd> 
<dt><b><i>BRLAPI_PARAM_AUDIBLE_ALERTS </i></b></dt> 
<dd>Whether to use audible alerts: boolean</dd> 
<dt><b><i>BRLAPI_PARAM_CLIPBOARD_CONTENT </i></b></dt> 
<dd>Content of the clipboard: UTF-8 string</dd> 
<dt><b><i>BRLAPI_PARAM_BOUND_COMMAND_KEYCODES </i></b></dt> 
<dd>Commands bound by the driver: uint64_t[], one command keycode per element</dd> 
<dt><b><i>BRLAPI_PARAM_COMMAND_KEYCODE_NAME </i></b></dt> 
<dd>Name for a command keycode (specified via the subparam argument): string (usually a few characters)</dd> 
<dt><b><i>BRLAPI_PARAM_COMMAND_KEYCODE_SUMMARY </i></b></dt> 
<dd>Description for a command keycode (specified via the subparam argument): string (usually a few words)</dd> 
<dt><b><i>BRLAPI_PARAM_DEFINED_DRIVER_KEYCODES </i></b></dt> 
<dd>Keycodes defined by the driver: uint64_t[], one keycode per element</dd> 
<dt><b><i>BRLAPI_PARAM_DRIVER_KEYCODE_NAME </i></b></dt> 
<dd>Name for a driver keycode (specified via the subparam argument): string (usually a few characters)</dd> 
<dt><b><i>BRLAPI_PARAM_DRIVER_KEYCODE_SUMMARY </i></b></dt> 
<dd>Description for a driver keycode (specified via the subparam argument): string (usually a few words)</dd> 
<dt><b><i>BRLAPI_PARAM_COMPUTER_BRAILLE_ROWS_MASK </i></b></dt> 
<dd>Set of Unicode rows that are defined for computer braille (from U+0000 through U+10FFFF): uint8_t[544], one bit per row, eight rows per element</dd> 
<dt><b><i>BRLAPI_PARAM_COMPUTER_BRAILLE_ROW_CELLS </i></b></dt> 
<dd>Computer braille cells for a Unicode row (specified via the subparam argument): uint8_t[256] (ISO 11548-1), one cell per element</dd> 
<dt><b><i>BRLAPI_PARAM_COMPUTER_BRAILLE_TABLE </i></b></dt> 
<dd>Name of the computer braille table: string</dd> 
<dt><b><i>BRLAPI_PARAM_LITERARY_BRAILLE_TABLE </i></b></dt> 
<dd>Name of the literary braille table: string</dd> 
<dt><b><i>BRLAPI_PARAM_MESSAGE_LOCALE </i></b></dt> 
<dd>Locale to use for messages: string</dd> 
<dt><b><i>BRLAPI_PARAM_DRIVER_PROPERTY_VALUE </i></b></dt> 
<dd>Value of a driver-specific property: uint32_t</dd> 
<dt><b><i>BRLAPI_PARAM_COUNT </i></b></dt> 

</dl> <h2>Function Documentation</h2> <h3>ssize_t <b>BRLAPI_STDCALL</b> brlapi__getParameter (<b>brlapi_handle_t</b> * handle, <b>brlapi_param_t</b> parameter, <b>brlapi_param_subparam_t</b> subparam, <b>brlapi_param_flags_t</b> flags, void * data, size_t len)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>void *<b>BRLAPI_STDCALL</b> brlapi__getParameterAlloc (<b>brlapi_handle_t</b> * handle, <b>brlapi_param_t</b> parameter, <b>brlapi_param_subparam_t</b> subparam, <b>brlapi_param_flags_t</b> flags, size_t * len)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi__setParameter (<b>brlapi_handle_t</b> * handle, <b>brlapi_param_t</b> parameter, <b>brlapi_param_subparam_t</b> subparam, <b>brlapi_param_flags_t</b> flags, const void * data, size_t len)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi__unwatchParameter (<b>brlapi_handle_t</b> * handle, <b>brlapi_paramCallbackDescriptor_t</b> descriptor)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3><b>brlapi_paramCallbackDescriptor_t</b> <b>BRLAPI_STDCALL</b> brlapi__watchParameter (<b>brlapi_handle_t</b> * handle, <b>brlapi_param_t</b> parameter, <b>brlapi_param_subparam_t</b> subparam, <b>brlapi_param_flags_t</b> flags, <b>brlapi_paramCallback_t</b> func, void * priv, void * data, size_t len)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>ssize_t <b>BRLAPI_STDCALL</b> brlapi_getParameter (<b>brlapi_param_t</b> parameter, <b>brlapi_param_subparam_t</b> subparam, <b>brlapi_param_flags_t</b> flags, void * data, size_t len)</h3>
<p>Get the content of a parameter</p>

<p>brlapi_getParameter gets the current content of a parameter</p>

<p><b>Parameters</b></p>
<p><i>parameter</i> is the parameter whose content shall be gotten;
<br/>
<i>subparam</i> is a specific instance of the parameter;
<br/>
<i>flags</i> specify which value and how it should be returned;
<br/>
<i>data</i> is a buffer where content of the parameter shall be stored;
<br/>
<i>len</i> is the size of the buffer.</p>
<p><b>Returns</b></p>
<p>the real size of the parameter's content. If the parameter does not fit in the provided buffer, it is truncated to len bytes (but the real size of the parameter is still returned). In that case, the client must call brlapi_getParameter again with a big enough buffer.</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>void *<b>BRLAPI_STDCALL</b> brlapi_getParameterAlloc (<b>brlapi_param_t</b> parameter, <b>brlapi_param_subparam_t</b> subparam, <b>brlapi_param_flags_t</b> flags, size_t * len)</h3>
<p>Return the content of a parameter</p>

<p>brlapi_getParameterAlloc gets the current content of a parameter, by returning it as a newly-allocated buffer. The buffer is allocated to one byte more than the parameter value. This byte is set to zero. This allows, for string parameters, to be able to immediately use it as a C string.</p>

<p><b>Parameters</b></p>
<p><i>parameter</i> is the parameter whose content shall be gotten;
<br/>
<i>subparam</i> is a specific instance of the parameter;
<br/>
<i>flags</i> specify which value and how it should be returned;
<br/>
<i>len</i> is the address where to store the size of the parameter value.</p>
<p><b>Returns</b></p>
<p>a newly-allocated buffer that contains the value of the parameter. The caller must call free() on it after use. NULL is returned on errors</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi_setParameter (<b>brlapi_param_t</b> parameter, <b>brlapi_param_subparam_t</b> subparam, <b>brlapi_param_flags_t</b> flags, const void * data, size_t len)</h3>
<p>Set the content of a parameter</p>

<p>brlapi_setParameter sets the content of a parameter</p>

<p><b>Parameters</b></p>
<p><i>parameter</i> is the parameter to set;
<br/>
<i>subparam</i> is a specific instance of the parameter;
<br/>
<i>flags</i> specify which value and how it should be set;
<br/>
<i>data</i> is a buffer containing the data to store in the parameter;
<br/>
<i>len</i> is the size of the data.</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on error (read-only parameter for instance).</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi_unwatchParameter (<b>brlapi_paramCallbackDescriptor_t</b> descriptor)</h3>
<p>Clear a parameter change callback</p>

<p>brlapi_unwatchParameter unregisters a parameter change callback: the callback function previously registered with brlapi_watchParameter will not be called any longer.</p>

<p><b>Parameters</b></p>
<p><i>descriptor</i> refers to the callback to be removed.</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3><b>brlapi_paramCallbackDescriptor_t</b> <b>BRLAPI_STDCALL</b> brlapi_watchParameter (<b>brlapi_param_t</b> parameter, <b>brlapi_param_subparam_t</b> subparam, <b>brlapi_param_flags_t</b> flags, <b>brlapi_paramCallback_t</b> func, void * priv, void * data, size_t len)</h3>
<p>Set a parameter change callback</p>

<p>brlapi_watchParameter registers a parameter change callback: whenever the given parameter changes, the given function is called.</p>

<p><b>Parameters</b></p>
<p><i>parameter</i> is the parameter to watch;
<br/>
<i>subparam</i> is a specific instance of the parameter;
<br/>
<i>flags</i> specify which value and how it should be monitored;
<br/>
<i>func</i> is the function to call on parameter change;
<br/>
<i>priv</i> is a void pointer which will be passed as such to the function;
<br/>
<i>data</i> is a buffer where the current content of the parameter shall be stored;
<br/>
<i>len</i> is the size of the buffer.</p>
<p><b>Returns</b></p>
<p>the callback descriptor (to be passed to brlapi_unwatchParameter to unregister the callback), or NULL on error.</p>
<p><b>Note</b></p>
<p>Default parameter callbacks don't do anything, except the ones for display size which just raise SIGWINCH.</p>
<p>If data is NULL, the callback will be called immediately by brlapi_watchParameter, for providing the initial value</p> <p>References <b>BRLAPI_STDCALL</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for BrlAPI from the source code.</p>

---
title: "dnsjit.core.log(3)"
name: "dnsjit-core-log"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-core-log/"
description: "dnsjit.core.log – Core logging facility"
---

<p>dnsjit.core.log – Core logging facility</p> <h2>SYNOPSIS</h2>
<h3>Usage to control global log level</h3><pre><code>local log = require("dnsjit.core.log")
log.enable("all")
log.disable("debug")</code></pre><h3>Usage to control module log level</h3><pre><code>local example = require("example") -- Example as below
example.log():enable("all")
example.log():disable("debug")</code></pre><h3>Usage to control object instance log level</h3><pre><code>local example = require("example") -- Example as below
local obj = example.new()
obj:log():enable("all")
obj:log():disable("debug")</code></pre><h3>Usage in C module</h3><p>NOTE naming of variables and module only globals are required to exactly as described in order for the macros to work; self is the pointer to the object instance, self-&gt;_log is the object instance logging configuration struct, _log is the module logging configuration struct.</p><pre><code>Include logging:
#include "core/log.h"
Add the logging struct to the module struct:
typedef struct example {
core_log_t _log;
...
} example_t;
Add a module logging configuration and a struct default:
static core_log_t _log = LOG_T_INIT("example");
static example_t _defaults = {
LOG_T_INIT_OBJ("example"),
...
};
Use new/free and/or init/destroy functions (depends if you create the object in Lua or not):
example_t* example_new() {
example_t* self = calloc(1, sizeof(example_t));
*self = _defaults;
ldebug("new()");</code></pre><p>return self; }</p><p>void example_free(example_t* self) { ldebug("free()"); free(self); }</p><pre><code>int example_init(example_t* self) {
*self = _defaults;
ldebug("init()");</code></pre><p>return 0; }</p><p>void example_destroy(example_t* self) { ldebug("destroy()"); ... }</p><p>In the Lua part of the C module you need to create a function that returns either the object instance Log or the modules Log.</p><p>Add C function to get module only Log: core_log_t* example_log() { return &amp;_log; }</p><p>For the structures metatable add the following function: local ffi = require("ffi") local C = ffi.C</p><p>function Example:log() if self == nil then return C.example_log() end return self._log end</p><h3>Usage in pure Lua module</h3><p>local log = require("dnsjit.core.log") local ffi = require("ffi") local C = ffi.C</p><pre><code>local Example = {}
local module_log = log.new("example")
function Example.new()
local self = setmetatable({
_log = log.new("example", module_log),
}, { __index = Example })
self._log:debug("new()")</code></pre><p>return self end</p><p>function Example:log() if self == nil then return module_log end return self._log end</p><h2>DESCRIPTION</h2>
<p>Core logging facility used by all modules.</p> <h3>Log levels</h3>
<dl> 
<dt>all</dt> 
<dd>Keyword to enable/disable all changeable log levels.</dd> 
<dt>debug</dt> 
<dd>Used for debug information.</dd> 
<dt>info</dt> 
<dd>Used for informational processing messages.</dd> 
<dt>notice</dt> 
<dd>Used for messages of that may have impact on processing.</dd> 
<dt>warning</dt> 
<dd>Used for messages that has impact on processing.</dd> 
<dt>critical</dt> 
<dd>Used for messages that have severe impact on processing, this level can not be disabled.</dd> 
<dt>fatal</dt> 
<dd>Used to display a message before stopping all processing and existing, this level can not be disabled.</dd>
</dl> <h3>C macros</h3>
<dl> 
<dt>Object instance macros</dt> 
<dd>The following macros uses <i>&amp;self-&gt;_log</i>: <b>ldebug(msg...)</b>, <b>linfo(msg...)</b>, <b>lnotice(msg...)</b>, <b>lwarning(msg...)</b>, <b>lcritical(msg...)</b>, <b>lfatal(msg...)</b>.</dd> 
<dt>Object pointer instance macros</dt> 
<dd>The following macros uses <i>self-&gt;_log</i>: <b>lpdebug(msg...)</b>, <b>lpinfo(msg...)</b>, <b>lpnotice(msg...)</b>, <b>lpwarning(msg...)</b>, <b>lpcritical(msg...)</b>, <b>lpfatal(msg...)</b>.</dd> 
<dt>Module macros</dt> 
<dd>The following macros uses <i>&amp;_log</i>: <b>mldebug(msg...)</b>, <b>mlinfo(msg...)</b>, <b>mlnotice(msg...)</b>, <b>mlwarning(msg...)</b>, <b>mlcritical(msg...)</b>, <b>mlfatal(msg...)</b>.</dd> 
<dt>Global macros</dt> 
<dd>The following macros uses the global logging configuration: <b>gldebug(msg...)</b>, <b>glinfo(msg...)</b>, <b>glnotice(msg...)</b>, <b>glwarning(msg...)</b>, <b>glcritical(msg...)</b>, <b>glfatal(msg...)</b>.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt><b>Log.new</b>(name, module)</dt> 
<dd>Create a new Log object with the given module <i>name</i> and an optional shared <i>module</i> Log object.</dd> 
<dt><b>Log:enable</b>(level)</dt> 
<dd>Enable specified log level.</dd> 
<dt><b>Log:disable</b>(level)</dt> 
<dd>Disable specified log level.</dd> 
<dt><b>Log:clear</b>(level)</dt> 
<dd>Clear specified log level, which means it will revert back to default or inherited settings.</dd> 
<dt><b>Log:display_file_line</b>(bool)</dt> 
<dd>Enable or disable the displaying of file and line for messages.</dd> 
<dt><b>Log.errstr</b>(errno)</dt> 
<dd>Convert error number to its text representation.</dd> 
<dt><b>Log.debug</b>(self, ...)</dt> 
<dd>Generate a debug message.</dd> 
<dt><b>Log.info</b>(self, ...)</dt> 
<dd>Generate an info message.</dd> 
<dt><b>Log.notice</b>(self, ...)</dt> 
<dd>Generate a notice message.</dd> 
<dt><b>Log.warning</b>(self, ...)</dt> 
<dd>Generate a warning message.</dd> 
<dt><b>Log.critical</b>(self, ...)</dt> 
<dd>Generate a critical message.</dd> 
<dt><b>Log.fatal</b>(self, ...)</dt> 
<dd>Generate a fatal message.</dd>
</dl> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>

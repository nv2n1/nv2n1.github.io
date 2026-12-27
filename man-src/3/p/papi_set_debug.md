---
title: "papi_set_debug(3)"
name: "papi_set_debug"
section: "3"
letter: "p"
url: "/docs/linux/man/3-papi_set_debug/"
description: "PAPI_set_debug – Set the current debug level for error output from PAPI."
---

<p>PAPI_set_debug – Set the current debug level for error output from PAPI.</p>
  <h2>Detailed Description</h2>
<p><b>C Prototype:</b></p>
<p>#include &lt;<b>papi.h</b>&gt;
<br/> int PAPI_set_debug( int level );</p>
<p><b>Parameters</b></p>
<p><i>level</i> one of the constants shown in the table below and defined in the <b>papi.h</b> header file.
<br/> The possible debug levels for debugging are shown below.</p><ul> <li>PAPI_QUIET Do not print anything, just return the error code</li> <li>PAPI_VERB_ECONT Print error message and continue</li> <li>PAPI_VERB_ESTOP Print error message and exit  </li>
</ul> <p><b>Return values</b></p>
<p><i>PAPI_OK</i>
<br/>
<i>PAPI_EINVAL</i> The debug level is invalid.</p><p> <br/> The current debug level is used by both the internal error and debug message handler subroutines. <br/> The debug handler is only used if the library was compiled with -DDEBUG. <br/> The debug handler is called when there is an error upon a call to the PAPI API. <br/> The error handler is always active and its behavior cannot be modified except for whether or not it prints anything.</p> <p>The default PAPI debug handler prints out messages in the following form: <br/> PAPI Error: Error Code code, symbol, description</p>
<p>If the error was caused from a system call and the return code is PAPI_ESYS, the message will have a colon space and the error string as reported by strerror() appended to the end.</p>
<p>The PAPI error handler prints out messages in the following form: <br/> PAPI Error: message.</p>

<p><b>Note</b></p>
<p>This is the ONLY function that may be called BEFORE PAPI_library_init().</p> <p><b>Example:</b></p> 

<pre>int ret;
ret = PAPI_set_debug(PAPI_VERB_ECONT);
if ( ret != PAPI_OK ) handle_error();
</pre> <p><b>See also</b></p>
<p><b>PAPI_library_init</b></p><p><b>PAPI_get_opt</b></p>
<p><b>PAPI_set_opt</b></p> 
 <h2>Author</h2>
<p>Generated automatically by Doxygen for PAPI from the source code.</p>

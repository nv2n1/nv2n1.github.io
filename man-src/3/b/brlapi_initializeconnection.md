---
title: "brlapi_initializeconnection(3)"
name: "brlapi_initializeconnection"
section: "3"
letter: "b"
url: "/docs/linux/man/3-brlapi_initializeconnection/"
description: "brlapi_deprecated – Deprecated names"
---

<p>brlapi_deprecated – Deprecated names</p> <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct brlapi_writeStruct</p><h3>Macros</h3><pre><code>#define brlapi_settings_t brlapi_connectionSettings_t
#define BRLAPI_WRITESTRUCT_INITIALIZER BRLAPI_WRITEARGUMENTS_INITIALIZER
#define brl_keycode_t brlapi_keyCode_t
#define brl_type_t brlapi_packetType_t
#define BRLCOMMANDS NULL
#define BRL_KEYCODE_MAX BRLAPI_KEY_MAX
#define brlapi_initializeConnection brlapi_openConnection
#define brlapi_getTty brlapi_enterTtyMode
#define brlapi_getTtyPath brlapi_enterTtyModeWithPath
#define brlapi_leaveTty brlapi_leaveTtyMode
#define brlapi_unignoreKeyRange brlapi_acceptKeyRange
#define brlapi_unignoreKeySet brlapi_acceptKeySet
#define brlapi_getRaw brlapi_enterRawMode
#define brlapi_leaveRaw brlapi_leaveRawMode
#define brlapi_suspend brlapi_suspendDriver
#define brlapi_resume brlapi_resumeDriver
#define BRLERR_SUCCESS BRLAPI_ERROR_SUCCESS
#define BRLERR_NOMEM BRLAPI_ERROR_NOMEM
#define BRLERR_TTYBUSY BRLAPI_ERROR_TTYBUSY
#define BRLERR_DEVICEBUSY BRLAPI_ERROR_DEVICEBUSY
#define BRLERR_UNKNOWN_INSTRUCTION BRLAPI_ERROR_UNKNOWN_INSTRUCTION
#define BRLERR_ILLEGAL_INSTRUCTION BRLAPI_ERROR_ILLEGAL_INSTRUCTION
#define BRLERR_INVALID_PARAMETER BRLAPI_ERROR_INVALID_PARAMETER
#define BRLERR_INVALID_PACKET BRLAPI_ERROR_INVALID_PACKET
#define BRLERR_CONNREFUSED BRLAPI_ERROR_CONNREFUSED
#define BRLERR_OPNOTSUPP BRLAPI_ERROR_OPNOTSUPP
#define BRLERR_GAIERR BRLAPI_ERROR_GAIERR
#define BRLERR_LIBCERR BRLAPI_ERROR_LIBCERR
#define BRLERR_UNKNOWNTTY BRLAPI_ERROR_UNKNOWNTTY
#define BRLERR_PROTOCOL_VERSION BRLAPI_ERROR_PROTOCOL_VERSION
#define BRLERR_EOF BRLAPI_ERROR_EOF
#define BRLERR_EMPTYKEY BRLAPI_ERROR_EMPTYKEY
#define BRLERR_DRIVERERROR BRLAPI_ERROR_DRIVERERROR</code></pre><h2>Detailed Description</h2>
<p>With version 0.5.0, BrlAPI is now provided through including &lt;<b>brlapi.h</b>&gt; and got a big renaming pass. Old names are still available through macros, but they are deprecated since they will get dropped in the next release. This documentation is for you to know the new names.</p>

<p>For checking that you have completely switched to new names, just define BRLAPI_NO_DEPRECATED: that will disable compatibility macros.</p> <h2>Macro Definition Documentation</h2> <h3>#define BRL_KEYCODE_MAX <b>BRLAPI_KEY_MAX</b></h3> <h3>#define brl_keycode_t <b>brlapi_keyCode_t</b></h3> <h3>#define brl_type_t <b>brlapi_packetType_t</b></h3> <h3>#define brlapi_getRaw <b>brlapi_enterRawMode</b></h3> <h3>#define brlapi_getTty <b>brlapi_enterTtyMode</b></h3> <h3>#define brlapi_getTtyPath <b>brlapi_enterTtyModeWithPath</b></h3> <h3>#define brlapi_initializeConnection <b>brlapi_openConnection</b></h3> <h3>#define brlapi_leaveRaw <b>brlapi_leaveRawMode</b></h3> <h3>#define brlapi_leaveTty <b>brlapi_leaveTtyMode</b></h3> <h3>#define brlapi_resume <b>brlapi_resumeDriver</b></h3> <h3>#define brlapi_settings_t <b>brlapi_connectionSettings_t</b></h3> <h3>#define brlapi_suspend <b>brlapi_suspendDriver</b></h3> <h3>#define brlapi_unignoreKeyRange brlapi_acceptKeyRange</h3> <h3>#define brlapi_unignoreKeySet brlapi_acceptKeySet</h3> <h3>#define BRLAPI_WRITESTRUCT_INITIALIZER <b>BRLAPI_WRITEARGUMENTS_INITIALIZER</b></h3> <h3>#define BRLCOMMANDS NULL</h3> <h3>#define BRLERR_CONNREFUSED <b>BRLAPI_ERROR_CONNREFUSED</b></h3> <h3>#define BRLERR_DEVICEBUSY <b>BRLAPI_ERROR_DEVICEBUSY</b></h3> <h3>#define BRLERR_DRIVERERROR <b>BRLAPI_ERROR_DRIVERERROR</b></h3> <h3>#define BRLERR_EMPTYKEY <b>BRLAPI_ERROR_EMPTYKEY</b></h3> <h3>#define BRLERR_EOF <b>BRLAPI_ERROR_EOF</b></h3> <h3>#define BRLERR_GAIERR <b>BRLAPI_ERROR_GAIERR</b></h3> <h3>#define BRLERR_ILLEGAL_INSTRUCTION <b>BRLAPI_ERROR_ILLEGAL_INSTRUCTION</b></h3> <h3>#define BRLERR_INVALID_PACKET <b>BRLAPI_ERROR_INVALID_PACKET</b></h3> <h3>#define BRLERR_INVALID_PARAMETER <b>BRLAPI_ERROR_INVALID_PARAMETER</b></h3> <h3>#define BRLERR_LIBCERR <b>BRLAPI_ERROR_LIBCERR</b></h3> <h3>#define BRLERR_NOMEM <b>BRLAPI_ERROR_NOMEM</b></h3> <h3>#define BRLERR_OPNOTSUPP <b>BRLAPI_ERROR_OPNOTSUPP</b></h3> <h3>#define BRLERR_PROTOCOL_VERSION <b>BRLAPI_ERROR_PROTOCOL_VERSION</b></h3> <h3>#define BRLERR_SUCCESS <b>BRLAPI_ERROR_SUCCESS</b></h3> <h3>#define BRLERR_TTYBUSY <b>BRLAPI_ERROR_TTYBUSY</b></h3> <h3>#define BRLERR_UNKNOWN_INSTRUCTION <b>BRLAPI_ERROR_UNKNOWN_INSTRUCTION</b></h3> <h3>#define BRLERR_UNKNOWNTTY <b>BRLAPI_ERROR_UNKNOWNTTY</b></h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for BrlAPI from the source code.</p>

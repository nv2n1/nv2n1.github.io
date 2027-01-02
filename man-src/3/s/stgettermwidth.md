---
title: "stGetTermWidth(3)"
name: "stgettermwidth"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stgettermwidth/"
description: "stLog, stQuietFlag, stShutupFlag, stProgramName, stMessage, stGetFromStdin, stAskConfirm, stGetTermWidth – user interaction"
---

<p>stLog, stQuietFlag, stShutupFlag, stProgramName, stMessage, stGetFromStdin, stAskConfirm, stGetTermWidth – user interaction</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;config.h&gt;
#include &lt;sttk.h.h&gt;
void stLog (char *logMsg, int logType);
int stQuietFlag;
int stShutupFlag;
char* stProgramName;
char stMessage[];
char* stGetFromStdin (int termChar);
int stAskConfirm (char *message, char *defaultAnswer);
int stGetTermWidth (int fdes);</code></pre><h2>DESCRIPTION</h2>
<p>These functions do the dialogue with the user. <i>stLog</i> outputs a message to the user's terminal. The message text is given in the <i>logMsg</i> buffer. <i>logType</i> is one of</p>
<dl> 
<dt>ST_LOG_MSG</dt> 
<dd>Message to be sent to standard output.</dd> 
<dt>ST_LOG_MSGERR</dt> 
<dd>Message to be sent to standard error.</dd> 
<dt>ST_LOG_WARNING</dt> 
<dd>Warning message, preceded by the string `programName - warning:', going to standard error.</dd> 
<dt>ST_LOG_ERROR</dt> 
<dd>Error message, preceded by the string `programName - error:', going to standard error.</dd>
</dl>
<p>Additionally, when the flag</p>
<dl> 
<dt>ST_LOG_NONL</dt> 
<dd>is <i>or</i>ed to the message type (e.g. `ST_LOG_MSG | ST_LOG_NONL'), the message is printed without adding a newline character. Otherwise, a newline is always added.</dd>
</dl>
<p>Whether a message really makes it's way to the user, depends on the variables <i>stQuietFlag</i> and <i>stShutupFlag</i>. When <i>stQuietFlag</i> is set to a non null value, all messages except error messages (ST_LOG_ERROR) will be suppressed. With the stShutupFlag set to a null value, <i>all</i> messages will be suppressed. Initially, both flags are set to NULL.</p>
<p>The <i>stProgramName</i> pointer should be set pointing to a buffer containing the name how the program was called. It is used for composing proper error messages and warnings (see above).</p>
<p><i>stMessage</i> is a buffer for constructing messages using <a href="/docs/linux/man/3-sprintf/">sprintf</a>(3). It is designed to be large enough to hold a file's pathname and an additional short message. It's size is MAXPATHLEN+128.</p>
<p><i>stGetFromStdin</i> reads from stdin a text terminated by ^D or by the specified single character <i>termChar</i> at the beginning of a new line. If termChar is -1 text is terminated by ^D.</p>
<p><i>stAskConfirm</i> returns true if the answer is equivalent to <i>defaultAnswer</i> (assumption).</p>
<p><i>stGetTermWidth</i> returns the actual with of the user's termainal in columns.</p> <h2>BUGS</h2>
<p>stGetTermWidth will not work on all machines properly. In it's current implementation, it is quite SUN specific.</p>

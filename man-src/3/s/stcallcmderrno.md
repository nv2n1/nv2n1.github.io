---
title: "stCallCmdErrno(3)"
name: "stcallcmderrno"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stcallcmderrno/"
description: "stCallEditor, stCallCmd, stCallCmdErrno, stFindProgram – call command processor with command string"
---

<p>stCallEditor, stCallCmd, stCallCmdErrno, stFindProgram – call command processor with command string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;config.h&gt;
#include &lt;sttk.h.h&gt;
int stCallEditor (char *editor, char *file, char *contents, char **newcontents);
int stCallCmd (char *commandProcessor, char *commandString);
int stCallCmdErrno;
char* stFindProgram (char *fileName)</code></pre><h2>DESCRIPTION</h2>
<p><i>stCallEditor</i> calls editor <i>editor</i> with file <i>file</i> and returns its contents after the editor session in <i>newcontents</i>. Return value is the length of the new text. On failure, 0 is returned to indicate the error. Newcontents is <i>not</i> updated and points to nowhere. On error the file will be removed. If <i>contents</i> points to a valid text, this text is put (not appended) into the temporary file before editor starts. Contents must be NULL terminated, otherwise strange things will happen.</p>
<p><i>stCallCmd</i> invokes <i>commandProcessor</i> as a child process and writes <i>commandString</i> to its standard input. The current process waits for termination of the child process. stCallCmd returns the exit status of the child process reported by <a href="/docs/linux/man/2-wait/">wait</a>(2). The commandProcessor string may contain command line arguments to the command processor, separated by whitespace. (This is necessary for some programs to make them read commands from standard input.) The command processor program is searched for in the directories given in the environment variable PATH. If commandString does not end with a newline, a newline is added.</p>
<p><i>stFindProgram</i> returns the full pathname of <i>programName</i> if program is found and executable. Otherwise NULL.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>PATH</dt> 
<dd>List of colon-separated directoriy names where <a href="/docs/linux/man/3-execvp/">execvp</a>(3) searches for the program to execute (default /bin:/usr/bin:/usr/ucb).</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-wait/">wait</a>(2)</p> <h2>DIAGNOSTICS</h2>
<p>On a successful call stCallCmd returns the exit status of the child process. If an error occured, stCallCmd returns a negative number as defined in sttk.h:</p>
<dl> 
<dt>CMDPROC_EMPTY</dt> 
<dd>An empty or NULL string has been supplied for commandProcessor.</dd> 
<dt>NO_MORE_CORE</dt> 
<dd>A call to <a href="/docs/linux/man/3-malloc/">malloc</a>(3) or <a href="/docs/linux/man/3-calloc/">calloc</a>(3) returned a NULL pointer.</dd> 
<dt>FORK_FAILED</dt> 
<dd><a href="/docs/linux/man/2-fork/">fork</a>(2) could not create a child process.</dd> 
<dt>PIPE_FAILED</dt> 
<dd>A call to <a href="/docs/linux/man/2-pipe/">pipe</a>(2) failed.</dd> 
<dt>WAIT_ERROR</dt> 
<dd>A call to <a href="/docs/linux/man/2-wait/">wait</a>(2) failed.</dd> 
<dt>EXEC_FAILED</dt> 
<dd><a href="/docs/linux/man/3-execvp/">execvp</a>(3) could not execute commandProcessor.</dd> 
<dt>CHILD_KILLED</dt> 
<dd>The child process was killed by an uncaught signal.</dd> 
<dt>WRITE_FAILED</dt> 
<dd><a href="/docs/linux/man/2-write/">write</a>(2) could not write commandString to the pipe. This usually happens when commandProcessor does not read its standard input and terminates before commandString is written.</dd> 
<dt>NO_PROGRAM</dt> 
<dd>commandProcessor could not be found.</dd>
</dl>
<p>For the most error conditions the integer variable <i>stCallCmdErrno</i> (declared in sttk.h) contains additional information about the error condition, usually the contents of <a href="/docs/linux/man/3-errno/">errno</a>(3) after a failed system call. <br/> In the case of CHILD_KILLED, stCallCmdErrno contains the stat�us of the child process as reported by <a href="/docs/linux/man/2-wait/">wait</a>(2).</p> <h2>BUGS</h2>
<p>On systems where no usable <a href="/docs/linux/man/2-vfork/">vfork</a>(2) is available, the value of stCallCmdErrno does not make sense in case of EXEC_FAILED.</p>
<p>Under IRIX stCallCmd sometimes (or always?) returns WAIT_ERROR where it should be EXEC_FAILED, NO_PROGRAM, or WRITE_FAILED.</p> <h2>AUTHORS</h2>
<p>J�rgen Nickelsen &lt;nickel@cs.tu-berlin.de&gt; and Andreas.Lampen@cs.tu-berlin.de</p>

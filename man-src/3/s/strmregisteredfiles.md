---
title: "stRmRegisteredFiles(3)"
name: "strmregisteredfiles"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strmregisteredfiles/"
description: "stTmpFile, stRegisterFile, stUnRegisterFile, stRmRegisteredFiles – temporary files handling"
---

<p>stTmpFile, stRegisterFile, stUnRegisterFile, stRmRegisteredFiles – temporary files handling</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;config.h&gt;
#include &lt;sttk.h&gt;
char* stTmpFile (char *path);
void stRegisterFile (char *fileName);
void stUnRegisterFile (char *fileName);
void stRmRegisteredFiles (void);</code></pre><h2>DESCRIPTION</h2>
<p><i>stTmpFile</i> creates a unique filename for a temporary file, registers it (see stRegisterFile below), and returns it. The return value resides in static memory and will be overwritten on the next call of stTmpFile. The temporary file is located in the <i>/tmp</i> directory.</p>
<p><i>stRegisterFile</i> adds the given <i>fileName</i> to an internal static list of file names. This list helps to keep track of the names of all temporary files to be deleted until the end of the program execution. On abnormal program termination (signal), the termination handler may call <i>stRmRegisteredFiles</i> to delete all registered files. This avoids bogus temporary files to survive abnormal program termination.</p>
<p><i>stUnRegisterFile</i> removes <i>fileName</i> from the internal list of file names. It should be called when the corresponding file was removed due to the regular control flow.</p>
<p><i>stRmRegisteredFiles</i> removes all files named in the internal list set up by stTmpFile and stRegisterFile and clears the list. Bogus entries in the list (names without a correponding file) are ignored. Invoking stCatchSigs(3) causes stRmRegisteredFiles to be called on occurence of the signals SIGQUIT, SIGFPE, SIGBUS, SIGSEGV, and SIGTERM. stCleanup(3) also calls stRmRegisteredFiles.</p> <h2>SEE ALSO</h2>
<p>stCatchSigs(3), stCleanup(3)</p> <h2>LIMITS</h2>
<p>The maximum number of temporary files to be registered is 16.</p>

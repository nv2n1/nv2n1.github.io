---
title: "afopenfile(3)"
name: "afopenfile"
section: "3"
letter: "a"
url: "/docs/linux/man/3-afopenfile/"
description: "afOpenFile – open an audio file and create a file handle structure used for subsequent calls to the Audio File Library"
---

<p>afOpenFile – open an audio file and create a file handle structure used for subsequent calls to the Audio File Library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;audiofile.h&gt;
AFfilehandle afOpenFile(const char *path, const char *mode,
    AFfilesetup setup);</code></pre><h2>PARAMETERS</h2>
<p><i>path</i> is the path to the file to be opened.</p>
<p><i>mode</i> specifies a mode for opening the file: &quot;r&quot; for reading or &quot;w&quot; for writing.</p>
<p><i>setup</i> is an AFfilesetup created by <b><a href="/docs/linux/man/3-afnewfilesetup/">afNewFileSetup</a></b>(3). This value is ignored for files opened for reading except when the file format is AF_FILE_RAWDATA.</p> <h2>RETURN VALUE</h2>
<p>Upon success, afOpenFile returns a valid AFfilehandle which can be used in subsequent calls to the Audio File Library. Upon failure, afOpenFile returns NULL and generates an error.</p>
<p><b><a href="/docs/linux/man/3-afclosefile/">afCloseFile</a></b>(3) is used to close the file when it is no longer needed.</p> <h2>ERRORS</h2>
<p>afOpenFile can produce the following errors:</p>
<p>AF_BAD_OPEN</p>
<p>A call to open failed.</p>
<p>AF_BAD_READ</p>
<p>A call to read failed</p>
<p>AF_BAD_WRITE</p>
<p>A call to write failed.</p>
<p>AF_BAD_LSEEK</p>
<p>A call to lseek failed.</p>
<p>AF_BAD_MALLOC</p>
<p>Memory allocation failed.</p>
<p>AF_BAD_FILEFMT</p> <p>setup specifies a file format which is unsupported for mode.</p> <p>AF_BAD_SAMPFMT</p>
<p>The file’s sample format is not supported.</p>
<p>AF_BAD_WIDTH</p>
<p>The file’s sample width is not supported.</p>
<p>AF_BAD_RATE</p>
<p>The file’s sample rate is not supported.</p>
<p>AF_BAD_CHANNELS</p>
<p>The number of channels in the file is not supported.</p>
<p>AF_BAD_FILESETUP</p> <p>setup specifies an invalid or unsupported configuration.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-afclosefile/">afCloseFile</a></b>(3), <b><a href="/docs/linux/man/3-afnewfilesetup/">afNewFileSetup</a></b>(3), <b><a href="/docs/linux/man/3-afinitfileformat/">afInitFileFormat</a></b>(3), <b><a href="/docs/linux/man/3-afinitsampleformat/">afInitSampleFormat</a></b>(3), <b><a href="/docs/linux/man/3-afreadframes/">afReadFrames</a></b>(3), <b><a href="/docs/linux/man/3-afwriteframes/">afWriteFrames</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Michael Pruett &lt;michael@68k.org&gt;</p>

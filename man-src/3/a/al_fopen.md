---
title: "al_fopen(3)"
name: "al_fopen"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_fopen/"
description: "al_fopen – Allegro 5 API"
---

<p>al_fopen – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_FILE *al_fopen(const char *path, const char *mode)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Creates and opens a file (real or virtual) given the path and mode. The current file interface is used to open the file.</p>
<p>Parameters:</p>
<dl> 
<dt>•</dt> 
<dd>path - path to the file to open</dd> 
<dt>•</dt> 
<dd>mode - access mode to open the file in (“r”, “w”, etc.)</dd>
</dl>
<p>Depending on the stream type and the mode string, files may be opened in “text” mode. The handling of newlines is particularly important. For example, using the default stdio-based streams on DOS and Windows platforms, where the native end-of-line terminators are CR+LF sequences, a call to al_fgetc(3alleg5) may return just one character (`\n') where there were two bytes (CR+LF) in the file. When writing out `\n', two bytes would be written instead. (As an aside, `\n' is not defined to be equal to LF either.)</p>
<p>Newline translations can be useful for text files but is disastrous for binary files. To avoid this behaviour you need to open file streams in binary mode by using a mode argument containing a “b”, e.g. “rb”, “wb”.</p>
<p>Returns a file handle on success, or NULL on error.</p> <h2>SEE ALSO</h2>
<p>al_set_new_file_interface(3alleg5), al_fclose(3alleg5).</p>

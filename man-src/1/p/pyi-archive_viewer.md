---
title: "pyi-archive_viewer(1)"
name: "pyi-archive_viewer"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyi-archive_viewer/"
description: "pyi-archive_viewer – View a PyInstaller archive"
---

<p>pyi-archive_viewer – View a PyInstaller archive</p> <h2>DESCRIPTION</h2>
<p>usage: pyi-archive_viewer [-h] [-l] [-r] [-b] [--log-level LEVEL] pyi_archive</p> <h3>positional arguments:</h3>
<dl> 
<dt><b>pyi_archive</b></dt> 
<dd>PyInstaller archive to process (required).</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this help message and exit.</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>List the archive contents and exit (default: False).</dd> 
<dt><b>-r</b>, <b>--recursive</b></dt> 
<dd>Recursively print an archive log (default: False). Implies <b>--list</b>.</dd> 
<dt><b>-b</b>, <b>--brief</b></dt> 
<dd>When displaying archive contents, show only file names. (default: False).</dd> 
<dt><b>--log-level</b> LEVEL</dt> 
<dd>Amount of detail in build-time console messages. LEVEL may be one of TRACE, DEBUG, INFO, WARN, DEPRECATION, ERROR, FATAL (default: INFO). Also settable via and overrides the PYI_LOG_LEVEL environment variable.</dd>
</dl>

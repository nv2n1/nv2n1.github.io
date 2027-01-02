---
title: "mini-buildd-import-08x(8)"
name: "mini-buildd-import-08x"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mini-buildd-import-08x/"
description: "mini-buildd-import-08x – Import package from an old mini-buildd 08x distribution into a reprepro distribution in cwd."
---

<p>mini-buildd-import-08x – Import package from an old mini-buildd 08x distribution into a reprepro distribution in cwd.</p> <h2>DESCRIPTION</h2>
<p>usage: mini-buildd-import-08x [-h] [--version] [-l LOG_LEVEL] [-n]</p>
<dl> 
 
<dd>path distribution</dd>
</dl>
<p>Import package from an old mini-buildd 08x distribution into a reprepro distribution in cwd.</p> <h3>positional arguments:</h3>
<dl> 
<dt>path</dt> 
<dd>complete path to a 08x dist repo</dd> 
<dt>distribution</dt> 
<dd>reprepro distribution to import to</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-l</b>, <b>--log-level</b> LOG_LEVEL</dt> 
<dd>set log level (if none given, ['WARNING', 'mini_buildd.INFO'] is applied by default). May also be given as ``&lt;logger&gt;.&lt;level&gt;`` to effect individual loggers only, and multiple times (check existing logs for actual logger names). (default: None)</dd> 
<dt><b>-n</b>, <b>--dry-run</b></dt> 
<dd>dry run, just show what commands would be run (default: False)</dd>
</dl>

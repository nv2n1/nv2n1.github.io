---
title: "pyside6-genpyi(1)"
name: "pyside6-genpyi"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyside6-genpyi/"
description: "pyside6-genpyi – genpyi"
---

<p>pyside6-genpyi – genpyi</p> <h2>DESCRIPTION</h2>
<p>usage: generate_pyi.py [-h] [--quiet] [--outpath OUTPATH]</p>
<dl> 
<dt>[--sys-path SYS_PATH [SYS_PATH ...]]</dt> 
<dd>[--feature {snake_case,true_property} [{snake_case,true_property} ...]] modules [modules ...]</dd>
</dl>
<p>This script generates the .pyi file for all PySide modules.</p> <h3>positional arguments:</h3>
<dl> 
<dt>modules</dt> 
<dd>'all' or the names of modules to build (QtCore QtGui etc.)</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--quiet</b></dt> 
<dd>Run quietly</dd> 
<dt><b>--outpath</b> OUTPATH</dt> 
<dd>the output directory (default = binary location)</dd> 
<dt><b>--sys-path</b> SYS_PATH [SYS_PATH ...]</dt> 
<dd>a list of strings prepended to sys.path</dd> 
<dt><b>--feature</b> {snake_case,true_property} [{snake_case,true_property} ...]</dt> 
<dd>a list of feature names. Example: `--feature snake_case true_property`. Currently not available for PyPy.</dd>
</dl>

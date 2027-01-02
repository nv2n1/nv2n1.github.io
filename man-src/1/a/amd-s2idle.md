---
title: "amd-s2idle(1)"
name: "amd-s2idle"
section: "1"
letter: "a"
url: "/docs/linux/man/1-amd-s2idle/"
description: "amd-s2idle – AMD s2idle debugging tool"
---

<p>amd-s2idle – AMD s2idle debugging tool</p> <h2>DESCRIPTION</h2>
<p>usage: amd-s2idle [-h] [--version] {test,report} ...</p>
<p>Swiss army knife for analyzing Linux s2idle problems</p> <h3>positional arguments:</h3>
<dl> 
<dt>{test,report}</dt> 
<dd>Possible commands</dd> 
<dt>test</dt> 
<dd>Run amd-s2idle test and report</dd> 
<dt>report</dt> 
<dd>Generate amd-s2idle report from previous runs</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information</dd>
</dl>
<p>The tool can run an immediate test with the 'test' command or can be used to hook into systemd for building reports later. All optional arguments will be prompted if needed. To use non-interactively, please populate all optional arguments.</p>

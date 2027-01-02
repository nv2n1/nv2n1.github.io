---
title: "mini-buildd-ssh-uploader-command(8)"
name: "mini-buildd-ssh-uploader-command"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mini-buildd-ssh-uploader-command/"
description: "mini-buildd-ssh-uploader-command – Script to use as a 'command' in an authorized_key file to allow authorization to mini-buildd uploads via SSH"
---

<p>mini-buildd-ssh-uploader-command – Script to use as a 'command' in an authorized_key file to allow authorization to mini-buildd uploads via SSH</p> <h2>DESCRIPTION</h2>
<p>usage: mini-buildd-ssh-uploader-command [-h] [--version] [-l LOG_LEVEL]</p>
<p>Script to use as a 'command' in an authorized_key file to allow authorization to mini-buildd uploads via SSH</p> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-l</b>, <b>--log-level</b> LOG_LEVEL</dt> 
<dd>set log level (if none given, ['WARNING', 'mini_buildd.INFO'] is applied by default). May also be given as ``&lt;logger&gt;.&lt;level&gt;`` to effect individual loggers only, and multiple times (check existing logs for actual logger names). (default: None)</dd>
</dl>
<p>See ``mini-buildd-ssh-setup <b>--help</b>`` for further explanations.</p>

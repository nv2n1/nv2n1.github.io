---
title: "mini-buildd-dput(1)"
name: "mini-buildd-dput"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mini-buildd-dput/"
description: "mini-buildd-dput – Upload it like mini-buildd (unlike dput/dput-ng, supports ftps)"
---

<p>mini-buildd-dput – Upload it like mini-buildd (unlike dput/dput-ng, supports ftps)</p> <h2>DESCRIPTION</h2>
<p>usage: mini-buildd-dput [-h] [--version] [-l LOG_LEVEL] [-c CONFIG] [-f] [-C]</p>
<dl> 
 
<dd>TARGET CHANGES</dd>
</dl>
<p>Upload it like mini-buildd (unlike dput/dput-ng, supports ftps)</p> <h3>positional arguments:</h3>
<dl> 
<dt>TARGET</dt> 
<dd>dput target (configuration section id in .dput.cf)</dd> 
<dt>CHANGES</dt> 
<dd>changes file</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-l</b>, <b>--log-level</b> LOG_LEVEL</dt> 
<dd>set log level (if none given, ['WARNING', 'mini_buildd.INFO'] is applied by default). May also be given as ``&lt;logger&gt;.&lt;level&gt;`` to effect individual loggers only, and multiple times (check existing logs for actual logger names). (default: None)</dd> 
<dt><b>-c</b>, <b>--config</b> CONFIG</dt> 
<dd>Configuration file to parse (default: ~/.dput.cf)</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Disable check for unique upload (default: False)</dd> 
<dt><b>-C</b>, <b>--check-result</b></dt> 
<dd>Wait for and check packaging results (fails if package is not installed) (default: False)</dd>
</dl>

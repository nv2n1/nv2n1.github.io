---
title: "mini-buildd-internals(1)"
name: "mini-buildd-internals"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mini-buildd-internals/"
description: "mini-buildd-internals – Utility toolbox (makes miscellaneous internals available for manual use)"
---

<p>mini-buildd-internals – Utility toolbox (makes miscellaneous internals available for manual use)</p> <h2>DESCRIPTION</h2>
<p>usage: mini-buildd-internals [-h] [--version] [-l LOG_LEVEL]</p>
<dl> 
 
<dd>&lt;utility&gt; [options] ...</dd>
</dl>
<p>Utility toolbox (makes miscellaneous internals available for manual use)</p> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-l</b>, <b>--log-level</b> LOG_LEVEL</dt> 
<dd>set log level (if none given, ['WARNING', 'mini_buildd.INFO'] is applied by default). May also be given as ``&lt;logger&gt;.&lt;level&gt;`` to effect individual loggers only, and multiple times (check existing logs for actual logger names). (default: None)</dd>
</dl> <h3>Utility (run 'mini-buildd-internals &lt;utility&gt; --help' for full single command help):</h3>
<dl> 
 
<dd>&lt;utility&gt; [options]</dd>
</dl>
<dl> 
<dt>sbuild-setup-blocks</dt> 
<dd>Print or run sbuild setup blocks</dd>
</dl>

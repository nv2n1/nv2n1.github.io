---
title: "unmerdify(1)"
name: "unmerdify"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unmerdify/"
description: "unmerdify – get the content, only the content: unenshittificator for the web"
---

<p><code>unmerdify</code> – get the content, only the content: unenshittificator for the web</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>unmerdify</code></td> <td>[<code>-u</code> | <code>--url</code> <var>URL</var>] [<code>-l</code> | <code>--loglevel</code> <var>LEVEL</var>] <var>ftr_site_config</var> [<var>FILE ...</var>]</td> </tr>
</table><table> <tr> <td><code>unmerdify</code></td> <td><code>-h</code> | <code>--help</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>unmerdify is an unenshittificator for the web. It filters out the noise from web pages in order to allow the reader to focus on the content and only the content.</p>
<p>This implementation is shipped as part of offpunk(1), the Gemini browser.</p> <h3>Positional arguments</h3> <dl> 
<dt><var>ftr_site_config</var></dt> 
<dd>The path to the https://github.com/fivefilters/ftr-site-config directory, or a path to a config file.</dd> 
<dt><var>FILE</var></dt> 
<dd>Files to read, if empty, stdin is used.</dd>
</dl> <h3>Keyword arguments</h3> <dl> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Show a help message and exit.</dd> 
<dt><code>-u</code>, <code>--url</code> <var>URL</var></dt> 
<dd>The url you want to unmerdify.</dd> 
<dt><code>-l</code>, <code>--loglevel</code> <var>LEVEL</var></dt> 
<dd>Set log level. <var>LEVEL</var> can be any of: CRITICAL, FATAL, ERROR, WARN, WARNING, INFO, DEBUG, or NOTSET.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>unmerdify</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>AUTHORS</h2>
<p>Vincent Jousse</p>

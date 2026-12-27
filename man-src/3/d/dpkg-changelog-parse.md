---
title: "Dpkg::Changelog::Parse(3)"
name: "dpkg-changelog-parse"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-changelog-parse/"
description: "Dpkg::Changelog::Parse – generic changelog parser for dpkg-parsechangelog"
---

<p>Dpkg::Changelog::Parse – generic changelog parser for dpkg-parsechangelog</p> <h2>DESCRIPTION</h2>
<p>This module provides a set of functions which reproduce all the features of dpkg-parsechangelog.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>$fields = changelog_parse(%opts)</dt> 
<dd>This function will parse a changelog. In list context, it returns as many Dpkg::Control objects as the parser did create. In scalar context, it will return only the first one. If the parser did not return any data, it will return an empty list in list context or undef on scalar context. If the parser failed, it will die. Any parse errors will be printed as warnings on standard error, but this can be disabled by passing $opts{verbose} to 0. <p>The parsing itself is done by a parser module (searched in the standard perl library directories. That module is named according to the format that it is able to parse, with the name capitalized. By default it is either Dpkg::Changelog::Debian (from the &quot;debian&quot; format) or the format name looked up in the 40 last lines of the changelog itself (extracted with this perl regular expression &quot;\schangelog-format:\s+([0-9a-z]+)\W&quot;). But it can be overridden with $opts{changelogformat}.</p> <p>All the other keys in %opts are forwarded to the parser module constructor.</p> <p>Options:</p> </dd>
</dl> <dl> 
<dt><b>filename</b></dt> 
<dd>Set the changelog file to parse. Defaults to <i>debian/changelog</i>.</dd> 
<dt><b>file</b></dt> 
<dd>Deprecated alias for <b>filename</b>. It emits a deprecation warning, but if it is required for backwards compatibility it can be passed alongside <b>filename</b> and the warning will not be emitted.</dd> 
<dt><b>label</b></dt> 
<dd>Set the changelog name used in output messages. Defaults to $opts{filename}.</dd> 
<dt><b>compression</b></dt> 
<dd>Set a boolean on whether to load the file without compression support. If the file is the default compression is disabled, otherwise the default is to enable compression.</dd> 
<dt><b>changelogformat</b></dt> 
<dd>Set the changelog input format to use.</dd> 
<dt><b>format</b></dt> 
<dd>Set the output format to use. Defaults to &quot;dpkg&quot;.</dd> 
<dt><b>verbose</b></dt> 
<dd>Set whether to print any parse errors as warnings to standard error. Defaults to true.</dd>
</dl>  <h2>CHANGES</h2> <h3>Version 2.02 (dpkg 1.23.0)</h3>
<p>New options: 'filename in <b>changelog_parse()</b>.</p>
<p>Deprecated options: 'file' in <b>changelog_parse()</b>.</p> <h3>Version 2.01 (dpkg 1.20.6)</h3>
<p>New option: 'verbose' in <b>changelog_parse()</b>.</p> <h3>Version 2.00 (dpkg 1.20.0)</h3>
<p>Remove functions: <b>changelog_parse_debian()</b>, <b>changelog_parse_plugin()</b>.</p>
<p>Remove warnings: For options 'forceplugin', 'libdir'.</p> <h3>Version 1.03 (dpkg 1.19.0)</h3>
<p>New option: 'compression' in <b>changelog_parse()</b>.</p> <h3>Version 1.02 (dpkg 1.18.8)</h3>
<p>Deprecated functions: <b>changelog_parse_debian()</b>, <b>changelog_parse_plugin()</b>.</p>
<p>Obsolete options: forceplugin, libdir.</p> <h3>Version 1.01 (dpkg 1.18.2)</h3>
<p>New functions: <b>changelog_parse_debian()</b>, <b>changelog_parse_plugin()</b>.</p> <h3>Version 1.00 (dpkg 1.15.6)</h3>
<p>Mark the module as public.</p>

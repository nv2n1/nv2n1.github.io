---
title: "plutil(1)"
name: "plutil"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plutil/"
description: "plutil – Property list utility"
---

<p><code>plutil</code> – Property list utility</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>progname</code></td> <td>[<code>-command</code>] [<code>-options</code>] <var>file</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>plutil</code> utility can be used to edit property lists, to verify the syntax, or to convert from one format to another. If ‘<code>-</code>’ is given as the file path, stdin and stdout are used.</p>
<p>The first part is the action to perform, one of:</p>
<dl> 
<dt>-p</dt> 
<dd>Print the whole plist to stdout, in the human-readable GNUStep format.</dd> 
<dt>-lint</dt> 
<dd>Verifies the plist can be parsed.</dd> 
<dt>-convert <var>FMT</var></dt> 
<dd>Converts the plist to another format. ‘<code>FMT</code>’ can be one of: <dl> 
<dt>xml1</dt> 
<dd>Apple XML.</dd> 
<dt>binary1</dt> 
<dd>Apple binary.</dd> 
<dt>openstep</dt> 
<dd>OpenStep (untyped human-readable).</dd> 
<dt>gnustep</dt> 
<dd>GNUStep (typed human-readable).</dd> 
<dt>json</dt> 
<dd>JSON (lossy human-readable).</dd> </dl> The NSPropertyListFormat names are accepted too.</dd> 
<dt>-insert <var>PATH</var> <var>KEY</var> <var>Value</var></dt> <dd style="width: auto;"> </dd>
</dl><p>The default action is ‘<code>-lint.</code>’</p><p>The general options are:</p>
<dl>
</dl>
<p>The plutil &quot;keypath&quot; is a dot-separated chain of keys for traversing a plist object. An empty keypath refers to the object itself. The format of keys conform to that of GNUStep plist string literals.</p> <h2>IMPLEMENTATION NOTES</h2>
<dl> 
<dt>1</dt> 
<dd>Quoted strings in the keypath is a GNUStep extension.</dd> 
<dt>2</dt> 
<dd>The Objective-C and Swift literal output formats are not yet implemented.</dd>
</dl>    <h2>SEE ALSO</h2>
<p>pl(1) <a href="/docs/linux/man/1-pldes/">pldes</a>(1)</p> <h2>AUTHORS</h2>
<p>This version of <code>plutil</code> was written by Mingye Wang &lt;<a href="mailto:arthur2e5@aosc.io">arthur2e5@aosc.io</a>&gt;. <code>plutil</code> first appeared in Mac OS X 10.2. It received path-related capabilities around Mac OS X 10.13.</p>

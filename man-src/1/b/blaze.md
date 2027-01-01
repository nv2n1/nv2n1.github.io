---
title: "blaze(1)"
name: "blaze"
section: "1"
letter: "b"
url: "/docs/linux/man/1-blaze/"
description: "blaze – allows you to run BlazeBlogger utilities with a single command"
---

<p>blaze – allows you to run BlazeBlogger utilities with a single command</p> <h2>SYNOPSIS</h2>
<p>blaze command [option...]</p><p>blaze help|man [command]</p><p>blaze -h|-v</p><h2>DESCRIPTION</h2>
<p><b>blaze</b> provides a common way to run BlazeBlogger utilities with a single command.</p> <h2>OPTIONS</h2> <h3>Command Line Options</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays usage information and exits.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Displays version information and exits.</dd>
</dl> <h3>Available Commands</h3>
<dl> 
<dt><b>init</b>, <b>in</b></dt> 
<dd>Runs <b>blaze-init</b>, a utility that either creates a BlazeBlogger repository, or recovers a previously corrupted one.</dd> 
<dt><b>config</b>, <b>cf</b>, <b>cfg</b></dt> 
<dd>Runs <b>blaze-config</b>, a utility that either displays, or sets BlazeBlogger configuration options.</dd> 
<dt><b>add</b></dt> 
<dd>Runs <b>blaze-add</b>, a utility that adds a blog post or a page to the BlazeBlogger repository.</dd> 
<dt><b>edit</b>, <b>ed</b></dt> 
<dd>Runs <b>blaze-edit</b>, a utility that edits a blog post or a page in the BlazeBlogger repository.</dd> 
<dt><b>remove</b>, <b>rm</b>, <b>del</b></dt> 
<dd>Runs <b>blaze-remove</b>, a utility that removes a blog post or a page from the BlazeBlogger repository.</dd> 
<dt><b>list</b>, <b>ls</b></dt> 
<dd>Runs <b>blaze-list</b>, a utility that lists blog posts or pages in the BlazeBlogger repository.</dd> 
<dt><b>make</b>, <b>mk</b></dt> 
<dd>Runs <b>blaze-make</b>, a utility that generates a blog from the BlazeBlogger repository.</dd> 
<dt><b>log</b></dt> 
<dd>Runs <b>blaze-log</b>, a utility that displays the BlazeBlogger repository log.</dd> 
<dt><b>help</b></dt> 
<dd>Displays usage information, either for the utility itself, or for the selected <i>command</i>.</dd> 
<dt><b>man</b></dt> 
<dd>Displays a manual page, either for the utility itself, or for the selected <i>command</i>.</dd> 
<dt><b>version</b>, <b>vs</b>, <b>ver</b></dt> 
<dd>Displays version information.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>EDITOR</b></dt> 
<dd>Unless the <b>core.editor</b> option is set, <b>blaze</b> tries to use system-wide settings to decide which editor to use.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-blaze-init/">blaze-init</a></b>(1), <b><a href="/docs/linux/man/1-blaze-config/">blaze-config</a></b>(1), <b><a href="/docs/linux/man/1-blaze-add/">blaze-add</a></b>(1), <b><a href="/docs/linux/man/1-blaze-edit/">blaze-edit</a></b>(1), <b><a href="/docs/linux/man/1-blaze-remove/">blaze-remove</a></b>(1), <b><a href="/docs/linux/man/1-blaze-list/">blaze-list</a></b>(1), <b><a href="/docs/linux/man/1-blaze-make/">blaze-make</a></b>(1), <b><a href="/docs/linux/man/1-blaze-log/">blaze-log</a></b>(1)</p> <h2>BUGS</h2>
<p>To report a bug or to send a patch, please, add a new issue to the bug tracker at &lt;http://code.google.com/p/blazeblogger/issues/&gt;, or visit the discussion group at &lt;http://groups.google.com/group/blazeblogger/&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009-2011 Jaromir Hradilek</p>
<p>This program is free software; see the source for copying conditions. It is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>

---

title: "blaze-edit(1)"
name: "blaze-edit"
section: "1"
letter: "b"
url: "/docs/linux/man/1-blaze-edit/"
description: "blaze-edit – edits a blog post or a page in the BlazeBlogger repository"
---

<p>blaze-edit – edits a blog post or a page in the BlazeBlogger repository</p> <h2>SYNOPSIS</h2>
<p>blaze-edit [-fpqCPV] [-b directory] [-E editor] id</p><p>blaze-edit -h|-v</p><h2>DESCRIPTION</h2>
<p><b>blaze-edit</b> opens an existing blog post or a page with the specified <i>id</i> in an external text editor. Note that there are several special forms and placeholders that can be used in the text, and that will be replaced with a proper data when the blog is generated.</p> <h3>Special Forms</h3>
<dl> 
<dt><b>&lt;!-- break --&gt;</b></dt> 
<dd>A mark to delimit a blog post synopsis.</dd>
</dl> <h3>Placeholders</h3>
<dl> 
<dt><b>%root</b><b>%</b></dt> 
<dd>A relative path to the root directory of the blog.</dd> 
<dt><b>%home</b><b>%</b></dt> 
<dd>A relative path to the index page of the blog.</dd> 
<dt><b>%page</b><b>[</b><i>id</i><b>]%</b></dt> 
<dd>A relative path to a page with the supplied <i>id</i>.</dd> 
<dt><b>%post</b><b>[</b><i>id</i><i>]%</i></dt> 
<dd>A relative path to a blog post with the supplied <i>id</i>.</dd> 
<dt><b>%tag</b><b>[</b><i>name</i><b>]%</b></dt> 
<dd>A relative path to a tag with the supplied <i>name</i>.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b> <i>directory</i>, <b>--blogdir</b> <i>directory</i></dt> 
<dd>Allows you to specify a <i>directory</i> in which the BlazeBlogger repository is placed. The default option is a current working directory.</dd> 
<dt><b>-E</b> <i>editor</i>, <b>--editor</b> <i>editor</i></dt> 
<dd>Allows you to specify an external text <i>editor</i>. When supplied, this option overrides the relevant configuration option.</dd> 
<dt><b>-p</b>, <b>--page</b></dt> 
<dd>Tells <b>blaze-edit</b> to edit a page or pages.</dd> 
<dt><b>-P</b>, <b>--post</b></dt> 
<dd>Tells <b>blaze-edit</b> to edit a blog post or blog posts. This is the default option.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Tells <b>blaze-edit</b> to create an empty source file in case it does not already exist. If the <b>core.processor</b> option is enabled, this file is used as the input to be processed by the selected application.</dd> 
<dt><b>-C</b>, <b>--no-processor</b></dt> 
<dd>Disables processing a blog post or page with an external application.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Disables displaying of unnecessary messages.</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Enables displaying of all messages. This is the default option.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays usage information and exits.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Displays version information and exits.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>EDITOR</b></dt> 
<dd>Unless the <b>core.editor</b> option is set, BlazeBlogger tries to use system-wide settings to decide which editor to use.</dd>
</dl> <h2>EXAMPLE USAGE</h2>
<p>Edit a blog post in an external text editor:</p>

<pre>  ~]$ blaze-edit 10
</pre>
<p>Edit a page in an external text editor:</p>

<pre>  ~]$ blaze-edit -p 4
</pre>
<p>Edit a page in <b>nano</b>:</p>

<pre>  ~]$ blaze-edit -p 2 -E nano
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-blaze-config/">blaze-config</a></b>(1), <b><a href="/docs/linux/man/1-blaze-add/">blaze-add</a></b>(1), <b><a href="/docs/linux/man/1-blaze-list/">blaze-list</a></b>(1)</p> <h2>BUGS</h2>
<p>To report a bug or to send a patch, please, add a new issue to the bug tracker at &lt;http://code.google.com/p/blazeblogger/issues/&gt;, or visit the discussion group at &lt;http://groups.google.com/group/blazeblogger/&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008-2011 Jaromir Hradilek</p>
<p>This program is free software; see the source for copying conditions. It is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>

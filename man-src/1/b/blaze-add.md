---

title: "blaze-add(1)"
name: "blaze-add"
section: "1"
letter: "b"
url: "/docs/linux/man/1-blaze-add/"
description: "blaze-add – adds a blog post or a page to the BlazeBlogger repository"
---

<p>blaze-add – adds a blog post or a page to the BlazeBlogger repository</p> <h2>SYNOPSIS</h2>
<p>blaze-add [-pqCPV] [-b directory] [-E editor] [-a author] [-d date] [-t title] [-k keywords] [-T tags] [-u url] [file...]</p><p>blaze-add -h|-v</p><h2>DESCRIPTION</h2>
<p><b>blaze-add</b> adds a blog post or a page to the BlazeBlogger repository. If a <i>file</i> is supplied, it adds the content of that file, otherwise an external text editor is opened for you. Note that there are several special forms and placeholders that can be used in the text, and that will be replaced with a proper data when the blog is generated.</p> <h3>Special Forms</h3>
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
<dt><b>%post</b><b>[</b><i>id</i><b>]%</b></dt> 
<dd>A relative path to a blog post with the supplied <i>id</i>.</dd> 
<dt><b>%tag</b><b>[</b><i>name</i><b>]%</b></dt> 
<dd>A relative path to a tag with the supplied <i>name</i>.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b> <i>directory</i>, <b>--blogdir</b> <i>directory</i></dt> 
<dd>Allows you to specify a <i>directory</i> in which the BlazeBlogger repository is placed. The default option is a current working directory.</dd> 
<dt><b>-E</b> <i>editor</i>, <b>--editor</b> <i>editor</i></dt> 
<dd>Allows you to specify an external text <i>editor</i>. When supplied, this option overrides the relevant configuration option.</dd> 
<dt><b>-t</b> <i>title</i>, <b>--title</b> <i>title</i></dt> 
<dd>Allows you to specify the <i>title</i> of a blog post or page.</dd> 
<dt><b>-a</b> <i>author</i>, <b>--author</b> <i>author</i></dt> 
<dd>Allows you to specify the <i>author</i> of a blog post or page.</dd> 
<dt><b>-d</b> <i>date</i>, <b>--date</b> <i>date</i></dt> 
<dd>Allows you to specify the <i>date</i> of publishing of a blog post or page.</dd> 
<dt><b>-k</b> <i>keywords</i>, <b>--keywords</b> <i>keywords</i></dt> 
<dd>Allows you to specify a comma-separated list of <i>keywords</i> attached to a blog post or page.</dd> 
<dt><b>-T</b> <i>tags</i>, <b>--tags</b> <i>tags</i></dt> 
<dd>Allows you to supply a comma-separated list of <i>tags</i> attached to a blog post.</dd> 
<dt><b>-u</b> <i>url</i>, <b>--url</b> <i>url</i></dt> 
<dd>Allows you to specify the <i>url</i> of a blog post or page. Allowed characters are letters, numbers, hyphens, and underscores.</dd> 
<dt><b>-p</b>, <b>--page</b>, <b>--pages</b></dt> 
<dd>Tells <b>blaze-add</b> to add a page or pages.</dd> 
<dt><b>-P</b>, <b>--post</b>, <b>--posts</b></dt> 
<dd>Tells <b>blaze-add</b> to add a blog post or blog posts. This is the default option.</dd> 
<dt><b>-C</b>, <b>--no-processor</b></dt> 
<dd>Disables processing a blog post or page with an external application. For example, if you use Markdown to convert the lightweight markup language to the valid HTML output, this will enable you to write this particular post in plain HTML directly.</dd> 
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
<p>Write a new blog post in an external text editor:</p>

<pre>  ~]$ blaze-add
</pre>
<p>Add a new blog post from a file:</p>

<pre>  ~]$ blaze-add new_packages.txt
  Successfully added the post with ID 10.
</pre>
<p>Write a new page in an external text editor:</p>

<pre>  ~]$ blaze-add -p
</pre>
<p>Write a new page in <b>nano</b>:</p>

<pre>  ~]$ blaze-add -p -E nano
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-blaze-init/">blaze-init</a></b>(1), <b><a href="/docs/linux/man/1-blaze-config/">blaze-config</a></b>(1), <b><a href="/docs/linux/man/1-blaze-edit/">blaze-edit</a></b>(1), <b><a href="/docs/linux/man/1-blaze-remove/">blaze-remove</a></b>(1), <b><a href="/docs/linux/man/1-blaze-make/">blaze-make</a></b>(1)</p> <h2>BUGS</h2>
<p>To report a bug or to send a patch, please, add a new issue to the bug tracker at &lt;http://code.google.com/p/blazeblogger/issues/&gt;, or visit the discussion group at &lt;http://groups.google.com/group/blazeblogger/&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008-2011 Jaromir Hradilek</p>
<p>This program is free software; see the source for copying conditions. It is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>

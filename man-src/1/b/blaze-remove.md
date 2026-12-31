---

title: "blaze-remove(1)"
name: "blaze-remove"
section: "1"
letter: "b"
url: "/docs/linux/man/1-blaze-remove/"
description: "blaze-remove – removes a post or page from the BlazeBlogger repository"
---

<p>blaze-remove – removes a post or page from the BlazeBlogger repository</p> <h2>SYNOPSIS</h2>
<p>blaze-remove [-fipqPV] [-b directory] id...</p><p>blaze-remove -h|-v</p><h2>DESCRIPTION</h2>
<p><b>blaze-remove</b> removes a blog post or a page with the specified <i>id</i> from the BlazeBlogger repository.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b> <i>directory</i>, <b>--blogdir</b> <i>directory</i></dt> 
<dd>Allows you to specify a <i>directory</i> in which the BlazeBlogger repository is placed. The default option is a current working directory.</dd> 
<dt><b>-p</b>, <b>--page</b>, <b>--pages</b></dt> 
<dd>Tells <b>blaze-remove</b> to remove a page or pages.</dd> 
<dt><b>-P</b>, <b>--post</b>, <b>--posts</b></dt> 
<dd>Tells <b>blaze-remove</b> to remove a blog post or blog posts. This is the default option.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Disables requiring manual confirmation of each blog post or page removal. This is the default option.</dd> 
<dt><b>-i</b>, <b>--interactive</b></dt> 
<dd>Enables requiring manual confirmation of each blog post or page removal.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Disables displaying of unnecessary messages.</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Enables displaying of all messages. This is the default option.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays usage information and exits.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Displays version information and exits.</dd>
</dl> <h2>EXAMPLE USAGE</h2>
<p>Remove a blog post:</p>

<pre>  ~]$ blaze-remove 10
  Successfully removed the post with ID 10.
</pre>
<p>Remove a page:</p>

<pre>  ~]$ blaze-remove -p 4
  Successfully removed the page with ID 4.
</pre>
<p>Remove multiple blog posts:</p>

<pre>  ~]$ blaze-remove 10 4 6
  Successfully removed the post with ID 10, 4 and 6.
</pre>
<p>Remove multiple blog posts safely:</p>

<pre>  ~]$ blaze-remove -i 10 4 6
  Remove the post with ID 10 titled `Debian and Fedora Packages'? y
  Remove the post with ID 4 titled `BlazeBlogger 0.8.0 RC2'? y
  Remove the post with ID 6 titled `BlazeBlogger 0.8.1'? y
  Successfully removed the post with ID 10, 4 and 6.
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-blaze-config/">blaze-config</a></b>(1), <b><a href="/docs/linux/man/1-blaze-add/">blaze-add</a></b>(1), <b><a href="/docs/linux/man/1-blaze-list/">blaze-list</a></b>(1)</p> <h2>BUGS</h2>
<p>To report a bug or to send a patch, please, add a new issue to the bug tracker at &lt;http://code.google.com/p/blazeblogger/issues/&gt;, or visit the discussion group at &lt;http://groups.google.com/group/blazeblogger/&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008-2011 Jaromir Hradilek</p>
<p>This program is free software; see the source for copying conditions. It is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>

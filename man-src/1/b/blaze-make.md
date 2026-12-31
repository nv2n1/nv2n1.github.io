---

title: "blaze-make(1)"
name: "blaze-make"
section: "1"
letter: "b"
url: "/docs/linux/man/1-blaze-make/"
description: "blaze-make – generates a blog from the BlazeBlogger repository"
---

<p>blaze-make – generates a blog from the BlazeBlogger repository</p> <h2>SYNOPSIS</h2>
<p>blaze-make [-cpqrIFPTV] [-b directory] [-d directory]</p><p>blaze-make -h|-v</p><h2>DESCRIPTION</h2>
<p><b>blaze-make</b> reads the BlazeBlogger repository, and generates a complete directory tree of static pages, including blog posts, single pages, monthly and yearly archives, tags, and even an RSS feed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b> <i>directory</i>, <b>--blogdir</b> <i>directory</i></dt> 
<dd>Allows you to specify a <i>directory</i> in which the BlazeBlogger repository is placed. The default option is a current working directory.</dd> 
<dt><b>-d</b> <i>directory</i>, <b>--destdir</b> <i>directory</i></dt> 
<dd>Allows you to specify a <i>directory</i> in which the generated blog is to be placed. The default option is a current working directory.</dd> 
<dt><b>-c</b>, <b>--no-css</b></dt> 
<dd>Disables creating a style sheet.</dd> 
<dt><b>-I</b>, <b>--no-index</b></dt> 
<dd>Disables creating the index page.</dd> 
<dt><b>-p</b>, <b>--no-posts</b></dt> 
<dd>Disables creating blog posts.</dd> 
<dt><b>-P</b>, <b>--no-pages</b></dt> 
<dd>Disables creating pages.</dd> 
<dt><b>-T</b>, <b>--no-tags</b></dt> 
<dd>Disables creating tags.</dd> 
<dt><b>-r</b>, <b>--no-rss</b></dt> 
<dd>Disables creating the RSS feed.</dd> 
<dt><b>-F</b>, <b>--full-paths</b></dt> 
<dd>Enables including page names in generated links.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Disables displaying of unnecessary messages.</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Enables displaying of all messages, including a list of created files.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays usage information and exits.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Displays version information and exits.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>.blaze/theme/</i></dt> 
<dd>A directory containing blog themes.</dd> 
<dt><i>.blaze/style/</i></dt> 
<dd>A directory containing style sheets.</dd> 
<dt><b>.blaze/lang/</b></dt> 
<dd>A directory containing language files.</dd>
</dl> <h2>EXAMPLE USAGE</h2>
<p>Generate a blog in a current working directory:</p>

<pre>  ~]$ blaze-make
  Done.
</pre>
<p>Generate a blog in the &quot;~/public_html/&quot; directory:</p>

<pre>  ~]$ blaze-make -d ~/public_html
  Done.
</pre>
<p>Generate a blog with full paths enabled:</p>

<pre>  ~]$ blaze-make -F
  Done.
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-blaze-init/">blaze-init</a></b>(1), <b><a href="/docs/linux/man/1-blaze-config/">blaze-config</a></b>(1), <b><a href="/docs/linux/man/1-blaze-add/">blaze-add</a></b>(1)</p> <h2>BUGS</h2>
<p>To report a bug or to send a patch, please, add a new issue to the bug tracker at &lt;http://code.google.com/p/blazeblogger/issues/&gt;, or visit the discussion group at &lt;http://groups.google.com/group/blazeblogger/&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009-2011 Jaromir Hradilek</p>
<p>This program is free software; see the source for copying conditions. It is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>

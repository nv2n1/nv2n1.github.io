---

title: "blaze-list(1)"
name: "blaze-list"
section: "1"
letter: "b"
url: "/docs/linux/man/1-blaze-list/"
description: "blaze-list – lists blog posts or pages in the BlazeBlogger repository"
---

<p>blaze-list – lists blog posts or pages in the BlazeBlogger repository</p> <h2>SYNOPSIS</h2>
<p>blaze-list [-cpqrsCPSV] [-b directory] [-I id] [-a author] [-t title] [-T tag] [-d day] [-m month] [-y year] [-n number]</p><p>blaze-list -h|-v</p><h2>DESCRIPTION</h2>
<p><b>blaze-list</b> lists existing blog posts or pages in the BlazeBlogger repository. Additionally, it can also display basic repository statistics.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b> <i>directory</i>, <b>--blogdir</b> <i>directory</i></dt> 
<dd>Allows you to specify a <i>directory</i> in which the BlazeBlogger repository is placed. The default option is a current working directory.</dd> 
<dt><b>-I</b> <i>id</i>, <b>--id</b> <i>id</i></dt> 
<dd>Allows you to display a single blog post or a page with the specified <i>id</i>.</dd> 
<dt><b>-a</b> <i>author</i>, <b>--author</b> <i>author</i></dt> 
<dd>Allows you to list blog posts or pages by the selected <i>author</i>.</dd> 
<dt><b>-t</b> <i>title</i>, <b>--title</b> <i>title</i></dt> 
<dd>Allows you to list blog posts or pages with matching <i>title</i>.</dd> 
<dt><b>-T</b> <i>tag</i>, <b>--tag</b> <i>tag</i></dt> 
<dd>Allows you to list blog posts or pages with matching <i>tag</i>.</dd> 
<dt><b>-d</b> <i>day</i>, <b>--day</b> <i>day</i></dt> 
<dd>Allows you to list blog posts or pages from the specified <i>day</i> of a month. The value has to be in the &quot;DD&quot; form.</dd> 
<dt><b>-m</b> <i>month</i>, <b>--month</b> <i>month</i></dt> 
<dd>Allows you to list blog posts or pages from the specified <i>month</i>. The value has to be in the &quot;MM&quot; form.</dd> 
<dt><b>-y</b> <i>year</i>, <b>--year</b> <i>year</i></dt> 
<dd>Allows you to list blog posts or pages from the specified <i>year</i>. The value has to be in the &quot;YYYY&quot; form.</dd> 
<dt><b>-n</b> <i>number</i>, <b>--number</b> <i>number</i></dt> 
<dd>Allows you to specify a <i>number</i> of blog posts or pages to be listed.</dd> 
<dt><b>-p</b>, <b>--page</b></dt> 
<dd>Tells <b>blaze-list</b> to list pages.</dd> 
<dt><b>-P</b>, <b>--post</b></dt> 
<dd>Tells <b>blaze-list</b> to list blog posts. This is the default option.</dd> 
<dt><b>-S</b>, <b>--stats</b></dt> 
<dd>Tells <b>blaze-list</b> to display statistics.</dd> 
<dt><b>-s</b>, <b>--short</b></dt> 
<dd>Tells <b>blaze-list</b> to display each blog post or page information on a single line.</dd> 
<dt><b>-r</b>, <b>--reverse</b></dt> 
<dd>Tells <b>blaze-list</b> to display blog posts or pages in reverse order.</dd> 
<dt><b>-c</b>, <b>--color</b></dt> 
<dd>Enables colored output. When supplied, this option overrides the relevant configuration option.</dd> 
<dt><b>-C</b>, <b>--no-color</b></dt> 
<dd>Disables colored output. When supplied, this option overrides the relevant configuration option.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Disables displaying of unnecessary messages.</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Enables displaying of all messages. This is the default option.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays usage information and exits.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Displays version information and exits.</dd>
</dl> <h2>EXAMPLE USAGE</h2>
<p>List all blog post:</p>

<pre>  ~]$ blaze-list
  ID: 11 | 2010-07-05 | Jaromir Hradilek
      Title: Join #blazeblogger on IRC
      Tags:  announcement
  ID: 10 | 2009-12-16 | Jaromir Hradilek
      Title: Debian and Fedora Packages
      Tags:  announcement
  etc.
</pre>
<p>List all blog post in reverse order:</p>

<pre>  ~]$ blaze-list -r
  ID: 1 | 2009-02-10 | Jaromir Hradilek
      Title: BlazeBlogger 0.7.0
      Tags:  release
  ID: 2 | 2009-02-11 | Jaromir Hradilek
      Title: BlazeBlogger 0.7.1
      Tags:  release
  etc.
</pre>
<p>List all pages:</p>

<pre>  ~]$ blaze-list -p
  ID: 5 | 2009-02-10 | Jaromir Hradilek
      Title: Downloads
  ID: 4 | 2009-02-10 | Jaromir Hradilek
      Title: Themes
  etc.
</pre>
<p>List each blog post on a single line:</p>

<pre>  ~]$ blaze-list -s
  ID: 11 | 2010-07-05 | Join #blazeblogger on IRC
  ID: 10 | 2009-12-16 | Debian and Fedora Packages
  etc.
</pre>
<p>Display a short version of blog statistics:</p>

<pre>  ~]$ blaze-list -Ss
  There is a total number of 11 blog posts and 5 pages in the repository.
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-blaze-config/">blaze-config</a></b>(1), <b><a href="/docs/linux/man/1-blaze-add/">blaze-add</a></b>(1)</p> <h2>BUGS</h2>
<p>To report a bug or to send a patch, please, add a new issue to the bug tracker at &lt;http://code.google.com/p/blazeblogger/issues/&gt;, or visit the discussion group at &lt;http://groups.google.com/group/blazeblogger/&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009-2011 Jaromir Hradilek</p>
<p>This program is free software; see the source for copying conditions. It is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>

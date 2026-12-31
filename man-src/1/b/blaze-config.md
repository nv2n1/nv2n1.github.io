---

title: "blaze-config(1)"
name: "blaze-config"
section: "1"
letter: "b"
url: "/docs/linux/man/1-blaze-config/"
description: "blaze-config – displays or sets BlazeBlogger configuration options"
---

<p>blaze-config – displays or sets BlazeBlogger configuration options</p> <h2>SYNOPSIS</h2>
<p>blaze-config [-qV] [-b directory] [-E editor] option [value...]</p><p>blaze-config -e [-b directory]</p><p>blaze-config -h|-v</p><h2>DESCRIPTION</h2>
<p><b>blaze-config</b> either sets BlazeBlogger configuration options, or displays their current value. Additionally, it can also open a configuration file in an external text editor.</p> <h2>OPTIONS</h2> <h3>Command Line Options</h3>
<dl> 
<dt><b>-b</b> <i>directory</i>, <b>--blogdir</b> <i>directory</i></dt> 
<dd>Allows you to specify a <i>directory</i> in which the BlazeBlogger repository is placed. The default option is a current working directory.</dd> 
<dt><b>-E</b> <i>editor</i>, <b>--editor</b> <i>editor</i></dt> 
<dd>Allows you to specify an external text <i>editor</i>. When supplied, this option overrides the relevant configuration option.</dd> 
<dt><b>-e</b>, <b>--edit</b></dt> 
<dd>Allows you to edit the configuration in a text editor.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Disables displaying of unnecessary messages.</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Enables displaying of all messages. This is the default option.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays usage information and exits.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Displays version information and exits.</dd>
</dl> <h3>Configuration Options</h3>
<dl> 
<dt><b>blog.title</b>=<i>string</i></dt> 
<dd>A title of your blog.</dd> 
<dt><b>blog.subtitle</b>=<i>string</i></dt> 
<dd>A subtitle of your blog.</dd> 
<dt><b>blog.description</b>=<i>string</i></dt> 
<dd>A brief description of your blog.</dd> 
<dt><b>blog.keywords</b>=<i>list</i></dt> 
<dd>A comma-separated list of keywords.</dd> 
<dt><b>blog.theme</b>=<i>string</i></dt> 
<dd>A theme for your blog. Note that it must point to an existing file in the &quot;.blaze/theme/&quot; directory. The default option is &quot;default.html&quot;.</dd> 
<dt><b>blog.style</b>=<i>string</i></dt> 
<dd>A style sheet for your blog. Note that it must point to an existing file in the &quot;.blaze/style/&quot; directory. The default option is &quot;default.css&quot;.</dd> 
<dt><b>blog.lang</b>=<i>string</i></dt> 
<dd>A translation of your blog. Note that it must point to an existing file in the &quot;.blaze/lang/&quot; directory. The default option is &quot;en_US&quot;.</dd> 
<dt><b>blog.posts</b>=<i>integer</i></dt> 
<dd>A number of blog posts to be listed on a single page. The default option is 10.</dd> 
<dt><b>color.list</b>=<i>boolean</i></dt> 
<dd>A boolean to enable (&quot;true&quot;) or disable (&quot;false&quot;) colors in the <b>blaze-list</b> output. The default option is &quot;false&quot;.</dd> 
<dt><b>color.log</b>=<i>boolean</i></dt> 
<dd>A boolean to enable (&quot;true&quot;) or disable (&quot;false&quot;) colors in the <b>blaze-log</b> output. The default option is &quot;false&quot;.</dd> 
<dt><b>core.doctype</b>=<i>string</i></dt> 
<dd>A document type. It can be either &quot;html&quot; for HTML, or &quot;xhtml&quot; for the XHTML standard. The default option is &quot;html&quot;.</dd> 
<dt><b>core.extension</b>=<i>string</i></dt> 
<dd>A file extension. The default option is &quot;html&quot;.</dd> 
<dt><b>core.encoding</b>=<i>string</i></dt> 
<dd>A character encoding. Note that it has to be in a form that is recognized by W3C standards. The default option is &quot;UTF-8&quot;.</dd> 
<dt><b>core.editor</b>=<i>string</i></dt> 
<dd>An external text editor. When supplied, this option overrides the system-wide settings.</dd> 
<dt><b>core.processor</b>=<i>string</i></dt> 
<dd>An external application to be used to process newly added or edited blog posts and pages. Note that you must supply &quot;%in%&quot; and &quot;%out%&quot; in place of an input and output file name respectively. This option is disabled by default.</dd> 
<dt><b>feed.baseurl</b>=<i>string</i></dt> 
<dd>A URL of your blog, for example &quot;http://example.com&quot;.</dd> 
<dt><b>feed.posts</b>=<i>integer</i></dt> 
<dd>A number of blog posts to be listed in the feed. The default option is 10.</dd> 
<dt><b>feed.fullposts</b>=<i>boolean</i></dt> 
<dd>A boolean to enable (&quot;true&quot;) or disable (&quot;false&quot;) inclusion of the whole content of a blog post in the feed, even though the <b>&lt;!-- break --&gt;</b> form is used. The default option is &quot;false&quot;.</dd> 
<dt><b>post.author</b>=<i>string</i></dt> 
<dd>A location of a blog post author name. It can be placed above the post (&quot;top&quot;), below it (&quot;bottom&quot;), or nowhere on the page (&quot;none&quot;). The default option is &quot;top&quot;.</dd> 
<dt><b>post.date</b>=<i>string</i></dt> 
<dd>A location of a date of publishing. It can be placed above the post (&quot;top&quot;), below it (&quot;bottom&quot;), or nowhere on the page (&quot;none&quot;). The default option is top.</dd> 
<dt><b>post.tags</b>=<i>string</i></dt> 
<dd>A location of post tags. They can be placed above the post (&quot;top&quot;), below it (&quot;bottom&quot;), or nowhere on the page (&quot;none&quot;). The default option is &quot;top&quot;.</dd> 
<dt><b>user.name</b>=<i>string</i></dt> 
<dd>Your full name to be used in the copyright notice, and as the default post author. The default option is &quot;admin&quot;.</dd> 
<dt><b>user.nickname</b>=<i>string</i></dt> 
<dd>Your nickname to be used as the default post author. When supplied, it overrides the <b>user.name</b> setting. This option is disabled by default.</dd> 
<dt><b>user.email</b>=<i>string</i></dt> 
<dd>Your email address. The default option is &quot;admin@localhost&quot;.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>EDITOR</b></dt> 
<dd>Unless the <b>core.editor</b> option is set, BlazeBlogger tries to use system-wide settings to decide which editor to use.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>.blaze/config</i></dt> 
<dd>A file containing the configuration.</dd> 
<dt><i>.blaze/theme/</i></dt> 
<dd>A directory containing blog themes.</dd> 
<dt><i>.blaze/style/</i></dt> 
<dd>A directory containing style sheets.</dd> 
<dt><i>.blaze/lang/</i></dt> 
<dd>A directory containing language files.</dd>
</dl> <h2>EXAMPLE USAGE</h2>
<p>Configure the default text editor:</p>

<pre>  ~]$ blaze-config core.editor nano
  The option has been successfully saved.
</pre>
<p>Configure the user information:</p>

<pre>  ~]$ blaze-config user.name Jaromir Hradilek
  The option has been successfully saved.
  ~]$ blaze-config user.email jhradilek@gmail.com
  The option has been successfully saved.
</pre>
<p>Configure the blog appearance:</p>

<pre>  ~]$ blaze-config blog.title BlazeBlogger
  The option has been successfully saved.
  ~]$ blaze-config blog.subtitle a CMS without boundaries
  The option has been successfully saved.
  ~]$ blaze-config blog.theme keepitsimple.html
  The option has been successfully saved.
  ~]$ blaze-config blog.style keepitsimple.css
  The option has been successfully saved.
</pre>
<p>Configure the RSS feed:</p>

<pre>  ~]$ blaze-config feed.fullposts true
  The option has been successfully saved.
  ~]$ blaze-config feed.posts 10
  The option has been successfully saved.
  ~]$ blaze-config feed.baseurl http://blaze.blackened.cz/
  The option has been successfully saved.
</pre>
<p>Open the configuration in a text editor:</p>

<pre>  ~]$ blaze-config -e
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-blaze-init/">blaze-init</a></b>(1)</p> <h2>BUGS</h2>
<p>To report a bug or to send a patch, please, add a new issue to the bug tracker at &lt;http://code.google.com/p/blazeblogger/issues/&gt;, or visit the discussion group at &lt;http://groups.google.com/group/blazeblogger/&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008-2011 Jaromir Hradilek</p>
<p>This program is free software; see the source for copying conditions. It is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>

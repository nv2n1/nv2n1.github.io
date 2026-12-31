---

title: "blaze-init(1)"
name: "blaze-init"
section: "1"
letter: "b"
url: "/docs/linux/man/1-blaze-init/"
description: "blaze-init – creates or recovers a BlazeBlogger repository"
---

<p>blaze-init – creates or recovers a BlazeBlogger repository</p> <h2>SYNOPSIS</h2>
<p>blaze-init [-fqV] [-b directory]</p><p>blaze-init -h|-v</p><h2>DESCRIPTION</h2>
<p><b>blaze-init</b> either creates a fresh new BlazeBlogger repository, or recovers an existing one in case it is corrupted. Optionally, it can also revert a configuration and default templates to their original state, leaving all user data (that is, both blog posts and pages) intact.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b> <i>directory</i>, <b>--blogdir</b> <i>directory</i></dt> 
<dd>Allows you to specify a <i>directory</i> in which the BlazeBlogger repository is to be blaced. The default option is a current working directory.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Reverts existing configuration, theme, and language files to their initial state. By default, these files are kept intact.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Disables displaying of unnecessary messages.</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Enables displaying of all messages, including a list of created files.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays usage information and exits.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Displays version information and exits.</dd>
</dl> <h2>EXAMPLE USAGE</h2>
<p>Create a new blog in a current directory:</p>

<pre>  ~]$ blaze-init
  Created a BlazeBlogger repository in .blaze.
</pre>
<p>Create a new blog in ~/public_html:</p>

<pre>  ~]$ blaze-init -b ~/public_html
  Created a BlazeBlogger repository in /home/joe/public_html/.blaze.
</pre>
<p>Revert a configuration file and default templates to their initial state:</p>

<pre>  ~]$ blaze-init -f
  Recovered a BlazeBlogger repository in .blaze.
</pre>
<p>Or if you want to see what files have been reverted:</p>

<pre>  ~]$ blaze-init -fV
  Created .blaze/config
  Created .blaze/theme/default.html
  Created .blaze/style/default.css
  Created .blaze/lang/en_US
  Recovered a BlazeBlogger repository in .blaze.
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-blaze-config/">blaze-config</a></b>(1), <b><a href="/docs/linux/man/1-blaze-add/">blaze-add</a></b>(1)</p> <h2>BUGS</h2>
<p>To report a bug or to send a patch, please, add a new issue to the bug tracker at &lt;http://code.google.com/p/blazeblogger/issues/&gt;, or visit the discussion group at &lt;http://groups.google.com/group/blazeblogger/&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008-2011 Jaromir Hradilek</p>
<p>This program is free software; see the source for copying conditions. It is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>

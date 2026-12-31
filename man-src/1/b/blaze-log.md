---

title: "blaze-log(1)"
name: "blaze-log"
section: "1"
letter: "b"
url: "/docs/linux/man/1-blaze-log/"
description: "blaze-log – displays the BlazeBlogger repository log"
---

<p>blaze-log – displays the BlazeBlogger repository log</p> <h2>SYNOPSIS</h2>
<p>blaze-log [-cqrsCV] [-b directory] [-n number]</p><p>blaze-log -h|-v</p><h2>DESCRIPTION</h2>
<p><b>blaze-log</b> displays the content of the BlazeBlogger repository log.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b> <i>directory</i>, <b>--blogdir</b> <i>directory</i></dt> 
<dd>Allows you to specify a <i>directory</i> in which the BlazeBlogger repository is placed. The default option is a current working directory.</dd> 
<dt><b>-n</b> <i>number</i>, <b>--number</b> <i>number</i></dt> 
<dd>Allows you to specify a <i>number</i> of log entries to be listed.</dd> 
<dt><b>-s</b>, <b>--short</b></dt> 
<dd>Tells <b>blaze-log</b> to display each log entry on a single line.</dd> 
<dt><b>-r</b>, <b>--reverse</b></dt> 
<dd>Tells <b>blaze-log</b> to display log entries in reverse order.</dd> 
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
</dl> <h2>FILES</h2>
<dl> 
<dt><i>.blaze/log</i></dt> 
<dd>A file containing the repository log.</dd>
</dl> <h2>EXAMPLE USAGE</h2>
<p>List the whole repository history:</p>

<pre>  ~]$ blaze-log
  Date: Sun Jul 25 16:48:22 2010
      Edited the page with ID 5.
  Date: Tue Jul  6 18:54:59 2010
      Edited the page with ID 5.
  etc.
</pre>
<p>List the whole repository history in reverse order:</p>

<pre>  ~]$ blaze-log -r
  Date: Tue Feb 10 00:40:16 2009
      Created/recovered a BlazeBlogger repository.
  Date: Tue Feb 10 01:06:44 2009
      Added the page with ID 1.
  etc.
</pre>
<p>Display the very first log entry on a single line:</p>

<pre>  ~]$ blaze-log -rs -n 1
  Tue Feb 10 00:40:16 2009 - Created/recovered a BlazeBlogger repository.
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-blaze-init/">blaze-init</a></b>(1), <b><a href="/docs/linux/man/1-blaze-config/">blaze-config</a></b>(1)</p> <h2>BUGS</h2>
<p>To report a bug or to send a patch, please, add a new issue to the bug tracker at &lt;http://code.google.com/p/blazeblogger/issues/&gt;, or visit the discussion group at &lt;http://groups.google.com/group/blazeblogger/&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009-2011 Jaromir Hradilek</p>
<p>This program is free software; see the source for copying conditions. It is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>

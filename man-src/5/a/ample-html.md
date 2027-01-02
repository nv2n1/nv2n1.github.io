---
title: "ample.html(5)"
name: "ample-html"
section: "5"
letter: "a"
url: "/docs/linux/man/5-ample-html/"
description: "ample.html – html template for Ample"
---

<p>ample.html – html template for Ample</p>
 <h2>DESCRIPTION</h2>
<p>This file, by default <i>/etc/ample.html</i>, is read by Ample at startup and used as a base for it's HTML pages. These pages are rendered whenever a webbrowser connects and requests a list of available songs and directories (typically done by connecting to <b>http://server:port/index.html</b>).</p>
<p>The file is divided into three sections, the header, the middle and the footer. The header and the footer are the same on each page generated while the “middle” is copied into the final HTML document once for each file or directory that is going to be listed. Although this may sound confusing, it will probably become much more evident once you look at the example below.</p>
<p>Variables are written in uppercase and enclosed within “at” signs (example: <b>@NAME@</b>) and are replaced dynamically when the page is constructed. Some variables can exist anywhere in the document and some can only exist in the “middle” section, see the information about each variable for details.</p>
 <h2>EXAMPLE</h2>
<dl> 
 
<dd> <pre>&lt;!-- Beginning of header --&gt;
&lt;!DOCTYPE HTML PUBLIC “-//W3C//DTD HTML 4.01 Transitional//EN”&gt;
&lt;html&gt;&lt;head&gt;
&lt;title&gt;<b>@SERVERNAME@</b>&lt;/title&gt;
&lt;/head&gt;&lt;body&gt;
&lt;center&gt;
&lt;p&gt;&lt;h1&gt;<b>@SERVERNAME@</b>&lt;/h1&gt;&lt;/p&gt;
&lt;p&gt;&lt;h2&gt;Tracks currently available in <b>@PATH@</b>&lt;/h2&gt;&lt;/p&gt;
&lt;p&gt;&lt;font size=“-1”&gt;[
&lt;a href=“index.m3u”&gt;playlist for this dir&lt;/a&gt; | 
&lt;a href=“rindex.m3u”&gt;recursive playlist&lt;/a&gt; ]
&lt;/font&gt;&lt;/p&gt;
&lt;p&gt;&lt;font size=“-1”&gt;
[ &lt;a href=“../index.html”&gt;Up one level&lt;/a&gt; ]
&lt;/font&gt;&lt;/p&gt;
&lt;div align=“center”&gt;
&lt;table border=“1” cellspacing=“0” cellpadding=“0” bordercolor=“#000000”&gt;
&lt;tr&gt;&lt;td&gt;
&lt;b&gt;TYPE&lt;/b&gt;
&lt;/td&gt;&lt;td&gt;
&lt;b&gt;URL&lt;/b&gt;
&lt;/td&gt;&lt;/tr&gt;
&lt;!-- End of header --&gt;</pre> </dd>
</dl>
<pre><b>@BEGIN@</b></pre>
<pre>&lt;!-- Beginning of “middle” --&gt;
&lt;tr&gt;&lt;td&gt;
<b>@TYPE@</b>
&lt;/td&gt;&lt;td&gt;
&lt;a href=“<b>@URL@</b>”&gt;<b>@NAME@</b>&lt;/a&gt;
&lt;/td&gt;&lt;/tr&gt;
&lt;!-- End of “middle” --&gt;</pre>
<pre><b>@END@</b></pre>
<pre>&lt;!-- Beginning of footer --&gt;
&lt;/table&gt;
&lt;/div&gt;
&lt;p align=“right”&gt;&lt;font size=“-1”&gt;
powered by Ample, for more information, see the
&lt;a href=“http://ample.sourceforge.net”&gt;project homepage&lt;/a&gt;
&lt;/font&gt;&lt;/p&gt;
&lt;/center&gt;
&lt;/body&gt;
&lt;/html&gt;
&lt;!-- End of footer --&gt;
</pre> <h2>SUMMARY OF VARIABLES</h2>
<dl> 
 
<dd> <pre><b>SPECIAL - Only used once</b>
BEGIN
END</pre> </dd> 
 
<dd> <pre><b>GLOBAL - Can be used anywhere</b>
SERVERNAME
PORT
PATH</pre> </dd> 
 
<dd> <pre><b>NON-GLOBAL - Can only be used in the ”middle“ section</b>
NAME
URL
LENGTH
TITLE
SIZE
TYPE
    </pre> </dd>
</dl> <h2>SPECIAL VARIABLES</h2>
<p>These can only be used once.</p>

<dl> 
<dt><b>BEGIN</b></dt> 
<dd>This variable (when placed in the beginning of a new line) marks the end of the header section and the start of the ”middle“ section.  </dd> 
<dt><b>END</b></dt> 
<dd>This variable (when placed in the beginning of a new line) marks the end of the ”middle“ section and the start of the footer section.  </dd>
</dl> <h2>GLOBAL VARIABLES</h2>
<p>These can be used anywhere.</p>

<dl> 
<dt><b>SERVERNAME</b></dt> 
<dd>The name of the server as given in <b>ample.conf</b>(5).  </dd> 
<dt><b>PORT</b></dt> 
<dd>The port that the server is listening to.  </dd> 
<dt><b>PATH</b></dt> 
<dd>The current path the user is viewing.  </dd>
</dl> <h2>NON-GLOBAL VARIABLES</h2>
<p>These can only be used in the “middle” section.</p>

<dl> 
<dt><b>NAME</b></dt> 
<dd>The name of the song or directory.  </dd> 
<dt><b>URL</b></dt> 
<dd>The URL of the song or directory.  </dd> 
<dt><b>LENGTH</b></dt> 
<dd>The song length (in seconds) or blank if it is a directory.  </dd> 
<dt><b>TITLE</b></dt> 
<dd>The title of the song or “DIR” if it is a directory.  </dd> 
<dt><b>SIZE</b></dt> 
<dd>The file size or blank if it is a directory.  </dd> 
<dt><b>TYPE</b></dt> 
<dd>“FILE” if it is a file or “DIR” if it is a directory.  </dd>
</dl> <h2>AUTHOR</h2>
<p>David Härdeman &lt;david@2gen.com&gt;</p>
 <h2>SEE ALSO</h2>
<p><b>ample</b>(1), <b>ample.conf</b>(5)</p>

---

title: "lessecho(1)"
name: "lessecho"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lessecho/"
description: "lessecho – expand metacharacters"
---

<p>lessecho – expand metacharacters</p> <h2>SYNOPSIS</h2>
<pre><code>lessecho [-ox] [-cx] [-pn] [-dn] [-mx] [-nn] [-ex] [-a]
    file ...</code></pre><h2>DESCRIPTION</h2>
<p><b>lessecho</b> is a program that simply echos its arguments on standard output. But any metacharacter in the output is preceded by an &quot;escape&quot; character, which by default is a backslash. <b>lessecho</b> is invoked internally by <b>less</b>, and is not intended to be used directly by humans.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-e<i>x</i></b></dt> 
<dd>Specifies &quot;<i>x</i>&quot;, rather than backslash, to be the escape char for metachars. If <i>x</i> is &quot;-&quot;, no escape char is used and arguments containing metachars are surrounded by quotes instead.</dd> 
<dt><b>-o<i>x</i></b></dt> 
<dd>Specifies &quot;<i>x</i>&quot;, rather than double-quote, to be the open quote character, which is used if the -e- option is specified.</dd> 
<dt><b>-c<i>x</i></b></dt> 
<dd>Specifies &quot;<i>x</i>&quot; to be the close quote character.</dd> 
<dt><b>-p<i>n</i></b></dt> 
<dd>Specifies &quot;<i>n</i>&quot; to be the open quote character, as an integer.</dd> 
<dt><b>-d<i>n</i></b></dt> 
<dd>Specifies &quot;<i>n</i>&quot; to be the close quote character, as an integer.</dd> 
<dt><b>-m<i>x</i></b></dt> 
<dd>Specifies &quot;<i>x</i>&quot; to be a metachar. By default, no characters are considered metachars.</dd> 
<dt><b>-n<i>n</i></b></dt> 
<dd>Specifies &quot;<i>n</i>&quot; to be a metachar, as an integer.</dd> 
<dt><b>-f<i>n</i></b></dt> 
<dd>Specifies &quot;<i>n</i>&quot; to be the escape char for metachars, as an integer.</dd> 
<dt><b>-a</b></dt> 
<dd>Specifies that all arguments are to be quoted. The default is that only arguments containing metacharacters are quoted.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-less/">less</a></b>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Thomas Schoepf &lt;schoepf@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
<p>Report bugs at https://github.com/gwsw/less/issues.</p>

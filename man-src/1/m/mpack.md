---
title: "mpack(1)"
name: "mpack"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mpack/"
description: "mpack – pack a file in MIME format"
---

<p>mpack – pack a file in MIME format</p> <h2>SYNOPSIS</h2>
<pre><code>mpack [ -a ] [ -s subject ] [ -d descriptionfile ] [ -m maxsize ] [ -c content-type ] file address ...
mpack [ -a ] [ -s subject ] [ -d descriptionfile ] [ -m maxsize ] [ -c content-type ] -o outputfile file
mpack [ -a ] [ -s subject ] [ -d descriptionfile ] [ -m maxsize ] [ -c content-type ] -n newsgroups file</code></pre><h2>DESCRIPTION</h2>
<p>The <i>mpack</i> program encodes the named file in one or more MIME messages. The resulting messages are mailed to one or more recipients, written to a named file or set of files, or posted to a set of newsgroups.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Set the Content-Disposition to attachment. If -a is not used the Content-Disposition is inline.</dd> 
<dt><b>-s</b><i> subject</i></dt> 
<dd>Set the <b>Subject</b> header field to <i>Subject</i>. By default, <b>mpack</b> will prompt for the contents of the subject header.</dd> 
<dt><b>-d</b><i> descriptionfile</i></dt> 
<dd>Include the contents of the file <i>descriptionfile</i> in an introductory section at the beginning of the first generated message.</dd> 
<dt><b>-m</b><i> maxsize</i></dt> 
<dd>Split the message (if necessary) into partial messages, each not exceeding <i>maxsize</i> characters. The default limit is the value of the <b>SPLITSIZE</b> environment variable, or no limit if the environment variable does not exist. Specifying a <i>maxsize</i> of 0 means there is no limit to the size of the generated message.</dd> 
<dt><b>-c</b><i> content-type</i></dt> 
<dd>Label the included file as being of MIME type <i>content-type</i>, which must be a subtype of <b>application</b>, <b>audio</b>, <b>image</b>, or <b>video</b>. If this switch is not given, <b>mpack</b> examines the file to determine its type.</dd> 
<dt><b>-o</b><i> outputfile</i></dt> 
<dd>Write the generated message to the file <i>outputfile</i>. If the message has to be split, the partial messages will instead be written to the files <i>outputfile</i>.01, <i>outputfile</i>.02, etc.</dd> 
<dt><b>-n</b><i> newsgroups</i></dt> 
<dd>Post the generated message(s) to the comma-separated netnews <i>newsgroups</i>.</dd> 
<dt><i>file</i></dt> 
<dd>Encode the named <i>file</i>.</dd> 
<dt><i>address ...</i></dt> 
<dd>Mail the generated messages to the specified addresses.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>TMPDIR</b></dt> 
<dd>Directory to store temporary files. Default is /tmp.</dd> 
<dt><b>SPLITSIZE</b></dt> 
<dd>Default value of the -m switch.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Send all bug reports to mpack-bugs@andrew.cmu.edu.</p>

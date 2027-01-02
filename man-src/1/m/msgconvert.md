---
title: "msgconvert(1)"
name: "msgconvert"
section: "1"
letter: "m"
url: "/docs/linux/man/1-msgconvert/"
description: "msgconvert – Convert Outlook .msg files to mbox format"
---

<p>msgconvert – Convert Outlook .msg files to mbox format</p> <h2>SYNOPSIS</h2>
<p>msgconvert [options] &lt;file.msg&gt;...</p><p>msgconvert --outfile &lt;outfile&gt; &lt;file.msg&gt;</p><pre><code>  Options:
    --mbox &lt;file&gt;      deliver messages to mbox file &lt;file&gt;
    --outfile &lt;oufile&gt; write message to &lt;outfile&gt; or - for STDOUT
    --verbose          be verbose
    --help             help message</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--mbox</b></dt> 
<dd> <pre>    Deliver to the given mbox file instead of creating individual .eml
    files.
    </pre> </dd> 
<dt><b>--outfile</b></dt> 
<dd> <pre>    Writes the message into the outfile instead of individual .eml files. For
    STDOUT &quot;-&quot; can be used as outfile. This option cannot be used together with
    multiple &lt;file.msg&gt; instances.
    </pre> </dd> 
<dt><b>--verbose</b></dt> 
<dd> <pre>    Print information about skipped parts of the .msg file.
    </pre> </dd> 
<dt><b>--help</b></dt> 
<dd> <pre>    Print a brief help message.
    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p>This program will convert the messages contained in the Microsoft Outlook files &lt;file.msg&gt;... to message/rfc822 files with extension .eml. Alternatively, if the --mbox option is present, all messages will be put in the given mbox file. This program will complain about unrecognized OLE parts in the input files on stderr.</p> <h2>BUGS</h2>
<p>The program will not check whether output files already exist. Also, if you feed it &quot;foo.MSG&quot; and &quot;foo.msg&quot;, you'll end up with one &quot;foo.eml&quot;, containing one of the messages.</p>
<p>Not all data that's in the .MSG file is converted. There simply are some parts whose meaning escapes me. One of these must contain the date the message was sent, for example. Formatting of text messages will also be lost. YMMV.</p> <h2>AUTHOR</h2>
<p>Matijs van Zuijlen, &quot;matijs@matijs.net&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2002--2020 by Matijs van Zuijlen</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

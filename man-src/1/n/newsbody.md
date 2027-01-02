---
title: "newsbody(1)"
name: "newsbody"
section: "1"
letter: "n"
url: "/docs/linux/man/1-newsbody/"
description: "newsbody – Run a program on the body of a mail or news message"
---

<p>newsbody – Run a program on the body of a mail or news message</p>
 <h2>SYNOPSIS</h2>
<pre><code>newsbody [-fhqsv] [-k headername ] -n message -p program [-- [ arguments... ]]</code></pre><h2>DESCRIPTION</h2>
<p><b>newsbody</b> copies the body of a news or email article in <i>message</i> to a temporary file (called the <i>bodyfile</i>) and then calls <i>program</i> with its <i>arguments</i>. <i>program</i> is supposed to somehow change the <i>bodyfile</i>. It can for instance be a spell checker. Afterwards the possibly changed body is remerged with the headers and copied back into the <i>message</i>.</p>

<p>If <i>message</i> is specified as <i>-</i> then <b>newsbody</b> will act as a filter, i.e. standard input and standard output will be used.</p>

<p><b>%f</b> in the <i>arguments</i> will be expanded to the name of the <i>bodyfile</i>, or <b>-</b> if the -f option is used. Use <b>%%</b> for a real % character.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-f</dt> 
<dd>The called program is a filter so don't make a temporary file, but pipe the body to its standard input and read it back from its standard output.</dd> 
<dt>-h</dt> 
<dd>Keep the entire header. This flag can also be used if <i>newsfile</i> doesn't have a header at all.</dd> 
<dt>-q</dt> 
<dd>Also remove quotes before filtering the body. Lines starting with &gt; are considered quotes.</dd> 
<dt>-s</dt> 
<dd>Also remove signature before filtering the body.</dd> 
<dt>-k headername</dt> 
<dd>Keep these header lines in the bodyfile. Multiple -k flags are allowed.</dd> 
<dt>-v</dt> 
<dd>Print the version and exit.  </dd>
</dl> <h2>FILES</h2>
<p><b>newsbody</b> uses one or two temporary files with names given by the <b><a href="/docs/linux/man/3-mkstemp/">mkstemp</a></b>(3) or the <b><a href="/docs/linux/man/3-tmpnam/">tmpnam</a></b>(3) function.</p>
 <h2>BUGS</h2>
<p>If some system call gives an unexpected error <b>newsbody</b> will stop immediately with an error message leaving its temporary files.</p>
 <h2>AUTHOR</h2>
<p>Byrial Jensen &lt;byrial@image.dk&gt;</p>
 <h2>SEE ALSO</h2>
<p><b>pospell</b>(1).</p>

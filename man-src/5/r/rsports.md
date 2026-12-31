---
title: "rsports(5)"
name: "rsports"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rsports/"
description: "rsports – Rose port configuration file."
---

<p>rsports – Rose port configuration file.</p> <h2>DESCRIPTION</h2>
<p><b>Rsports</b> is an ASCII file that contains information about each of the Rose ports that are to be used. When dealing with a Rose utility such as <b>call,</b> it takes an optional argument that is the port name. This port name is a reference to the line within <b>rsports,</b> which has the same name. The information on each line contains enough information to bind the command to a particular Rose interface, this binding is done by matching the address on the line in <b>rsports</b> with the address of the port set by <b>ifconfig</b> or <b>rsattach.</b></p>
<p>The <b>rsports</b> file may contain comments that begin with a # in the first column, or a port description in the following format, each field being delimited by white space:</p>

<p>name address description</p>
<p>The field descriptions are:</p>
 <dl> 
<dt><b>name</b></dt> 
<dd>this is the unique Rose port identifier.</dd> 
<dt><b>address</b></dt> 
<dd>the address of the Rose interface to bind to.</dd> 
<dt><b>description</b></dt> 
<dd>a free format description of this interface, this field extends to the end of the line. It may contain spaces.</dd>
</dl> <h2>FILES</h2>
<p>/etc/ax25/rsports</p> <h2>SEE ALSO</h2>
<p><b>call</b>(1), <b><a href="/docs/linux/man/4-rose/">rose</a></b>(4), <b><a href="/docs/linux/man/8-ifconfig/">ifconfig</a></b>(8), <b><a href="/docs/linux/man/8-rsparms/">rsparms</a></b>(8).</p>

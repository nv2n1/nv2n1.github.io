---
title: "nrports(5)"
name: "nrports"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nrports/"
description: "nrports – NET/ROM port configuration file."
---

<p>nrports – NET/ROM port configuration file.</p> <h2>DESCRIPTION</h2>
<p><b>Nrports</b> is an ASCII file that contains information about each of the NET/ROM ports that are to be used. When dealing with an NET/ROM utility such as <b>call,</b> it takes an optional argument that is the port name. This port name is a reference to the line within <b>nrports,</b> which has the same name. The information on each line contains enough information to bind the command to a particular NET/ROM interface, this binding is done by matching the callsign on the line in <b>nrports</b> with the callsign of the port set by <b>ifconfig.</b></p>
<p>The <b>nrports</b> file may contain comments that begin with a # in the first column, or a port description in the following format, each field being delimited by white space:</p>

<p>name callsign alias paclen description</p>
<p>The field descriptions are:</p>
 <dl> 
<dt><b>name</b></dt> 
<dd>this is the unique NET/ROM port identifier.</dd> 
<dt><b>callsign</b></dt> 
<dd>the callsign of the NET/ROM interface to bind to.</dd> 
<dt><b>alias</b></dt> 
<dd>this is the alias of the NET/ROM port.</dd> 
<dt><b>paclen</b></dt> 
<dd>is the default packet size for this interface.</dd> 
<dt><b>description</b></dt> 
<dd>a free format description of this interface, this field extends to the end of the line. It may contain spaces.</dd>
</dl> <h2>FILES</h2>
<p>/etc/ax25/nrports</p> <h2>SEE ALSO</h2>
<p><b>call</b>(1), <b><a href="/docs/linux/man/4-netrom/">netrom</a></b>(4), <b><a href="/docs/linux/man/8-ifconfig/">ifconfig</a></b>(8), <b><a href="/docs/linux/man/8-nrparms/">nrparms</a></b>(8).</p>

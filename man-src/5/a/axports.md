---
title: "axports(5)"
name: "axports"
section: "5"
letter: "a"
url: "/docs/linux/man/5-axports/"
description: "/etc/ax25/axports – AX.25 port configuration file."
---

<p><i>/etc/ax25/axports</i> - AX.25 port configuration file.</p> <h2>DESCRIPTION</h2>
<p><i>axports</i> is an ASCII file that contains information about each of the physical AX.25 ports that are to be used. When dealing with an AX.25 utility such as <b>call</b>, it takes an argument that is the port name. This port name is a reference to the line within <b>axports,</b> which has that name as its first argument. The information on each line contains enough information to bind the command to a particular physical AX.25 interface, this binding is done by matching the callsign on the line in <b>axports</b> with the callsign of the port set by <b>kissattach.</b></p>
<p>The lines within <i>axports</i> must either be a comment line, which starts with a # in the first column, or a port description in the following format, each field being delimited by white space:</p>

<p>name callsign speed paclen window description</p>
<p>The field descriptions are:</p>
 <dl> 
<dt><b>name</b></dt> 
<dd>is the unique identifier of the port. This is the name given as the port argument of many of the AX.25 support programs. This is <i>not</i> in any way related to actual device identities, just unique</dd> 
<dt><b>callsign</b></dt> 
<dd>the callsign of the physical interface to bind to.</dd> 
<dt><b>speed</b></dt> 
<dd>this is the speed of interface, a value of zero means that no speed will be set by <a href="/docs/linux/man/8-kissattach/">kissattach</a>(8).</dd> 
<dt><b>paclen</b></dt> 
<dd>is the default maximum packet size for this interface.</dd> 
<dt><b>window</b></dt> 
<dd>the default window size for this interface.</dd> 
<dt><b>description</b></dt> 
<dd>a free format description of this interface, this field extends to the end of the line. This field may contain spaces.</dd>
</dl> <h2>FILES</h2>
<p>/etc/ax25/axports</p> <h2>SEE ALSO</h2>
<p><b>call</b>(1), <b><a href="/docs/linux/man/4-ax25/">ax25</a></b>(4), <b><a href="/docs/linux/man/8-axparms/">axparms</a></b>(8), <b><a href="/docs/linux/man/8-kissattach/">kissattach</a></b>(8).</p>

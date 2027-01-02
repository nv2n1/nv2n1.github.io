---
title: "pts_quit(1)"
name: "pts_quit"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pts_quit/"
description: "pts_quit – Exit from pts interactive mode"
---

<p>pts_quit – Exit from pts interactive mode</p> <h2>SYNOPSIS</h2>
<p>pts quit [-cell] &lt;cell name&gt; [-noauth] [-localauth] [-force] [-help] [-auth] [-encrypt] [-config &lt;config directory&gt;]</p><p>pts q [-c] &lt;cell name&gt; [-n] [-l] [-f] [-h] [-a] [-e] [-co &lt;config directory&gt;]</p><h2>DESCRIPTION</h2>
<p>The <b>pts quit</b> command exits from <b>pts interactive</b> mode. The command can be run from the command line or interactively, but on the command line it does nothing and is therefore of questionable utility.</p> <h2>CAUTIONS</h2>
<p>Prior to OpenAFS 1.4.5 and OpenAFS 1.5.23, the <b>pts quit</b> command was only available on Unix or Linux and when OpenAFS was compiled with the supergroups option (disabled by default). As of OpenAFS 1.4.5 and 1.5.23, it is always available.</p> <h2>OPTIONS</h2>
<p>Although they have no effect, <b>pts quit</b> takes the following standard <b>pts</b> options:</p>
<dl> 
<dt><b>-auth</b></dt> 
<dd>Use the calling user's tokens to communicate with the Protection Server. For more details, see <b>pts</b>(1).</dd> 
<dt><b>-cell</b> &lt;<i>cell name</i>&gt;</dt> 
<dd>Names the cell in which to run the command. For more details, see <b>pts</b>(1).</dd> 
<dt><b>-config</b> &lt;<i>config directory</i>&gt;</dt> 
<dd>Use an alternate config directory. For more details, see <b>pts</b>(1).</dd> 
<dt><b>-encrypt</b></dt> 
<dd>Encrypts any communication with the Protection Server. For more details, see <b>pts</b>(1).</dd> 
<dt><b>-force</b></dt> 
<dd>Enables the command to continue executing as far as possible when errors or other problems occur, rather than halting execution at the first error.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd> 
<dt><b>-localauth</b></dt> 
<dd>Constructs a server ticket using a key from the local <i>/etc/openafs/server/KeyFile</i> file. Do not combine this flag with the <b>-cell</b> or <b>-noauth</b> options. For more details, see <b>pts</b>(1).</dd> 
<dt><b>-noauth</b></dt> 
<dd>Assigns the unprivileged identity anonymous to the issuer. For more details, see <b>pts</b>(1).</dd>
</dl> <h2>OUTPUT</h2>
<p>This command produces no output.</p> <h2>EXAMPLES</h2>
<p>Here is an example of a <b>pts interactive</b> session:</p>

<pre>   % pts interactive
   pts&gt; quit
   %
</pre> <h2>SEE ALSO</h2>
<p><b>pts</b>(1), <b>pts_interactive</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007 Jason Edgecombe &lt;jason@rampaginggeek.com&gt;</p>
<p>This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Jason Edgecombe for OpenAFS.</p>

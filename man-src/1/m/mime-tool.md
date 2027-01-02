---
title: "mime-tool(1)"
name: "mime-tool"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mime-tool/"
description: "mime-tool – a simple program to construct MIME messages with attached files"
---

<p>mime-tool – a simple program to construct MIME messages with attached files</p>
 <h2>SYNOPSIS</h2>
<pre><code>mime [ -dDvV ] [ -S subject ] [ -F from-address ] [ -T to-address ] [ -C carbon-copy address ] [ -P prolog-text ] [ -E epiplogue-text ] [ -B boundary ] [ -O overall content-type ] { [ -78abiquxopm ] [ -t content-type ] filename }</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mime</b> program constructs MIME messages with attached files. The user can specify the content type (application/octet-stream, text/plain or a user specified type), content type encoding (7bit, 8bit, binary, base64 and auto-detect), content disposition (attached or inline) and the content boundary string. The user can also specify some mail related options: subject, from-address, to-address, carbon-copy address, prolog-text and epilog-text.</p>
<p>The output of the MIME-tool program can be sent directly to the <i>mail</i>, <i>mailx</i> or <i>sendmail</i> commands (or any other command that accepts RFC-822 formatted messages).</p>
<p><b>NOTE:</b> Specifying 7-bit encoding for an attachment that contains 8-bit data will convert any data bytes whose high-bit is set to question marks.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-7</b></dt> 
<dd>7-bit ASCII encoding</dd> 
<dt><b>-8</b></dt> 
<dd>8-bit ASCII encoding</dd> 
<dt><b>-a</b></dt> 
<dd>application/octet-stream content type</dd> 
<dt><b>-b</b></dt> 
<dd>binary encoding</dd> 
<dt><b>-d</b></dt> 
<dd>low detail debugging</dd> 
<dt><b>-D</b></dt> 
<dd>high detail debugging</dd> 
<dt><b>-s</b></dt> 
<dd>write a subpart</dd> 
<dt><b>-i</b></dt> 
<dd>disposition: inline (instead of attachment)</dd> 
<dt><b>-q</b></dt> 
<dd>quoted-printable encoding</dd> 
<dt><b>-c content-type</b></dt> 
<dd>explicit content type</dd> 
<dt><b>-t</b></dt> 
<dd>text/plain content type</dd> 
<dt><b>-o</b></dt> 
<dd>omit disposition line</dd> 
<dt><b>-u</b></dt> 
<dd>unknown encoding, auto-detect</dd> 
<dt><b>-v</b></dt> 
<dd>verbose messages</dd> 
<dt><b>-V</b></dt> 
<dd>very verbose messages</dd> 
<dt><b>-x</b></dt> 
<dd>base64 encoding</dd> 
<dt><b>-p</b></dt> 
<dd>copy existing MIME part</dd> 
<dt><b>-o</b></dt> 
<dd>omit content-disposition</dd> 
<dt><b>-m</b></dt> 
<dd>omit content-transfer-encoding</dd> 
<dt><b>-n filename</b></dt> 
<dd>override the filename in the disposition header</dd> 
<dt><b>-N</b></dt> 
<dd>don't add a filename parameter in the disposition header</dd> 
<dt><b>-0</b></dt> 
<dd>no-op  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Using MIME-tool to write a mail message to a file:</p>

<p>mime -S &quot;test message&quot; -F me@foo.net -T someone@somewhere.net file1 &gt; test.msg</p>
<p>Using MIME-tool with the <i>mail</i> command:</p>

<p>mime -S &quot;test message&quot; -F me@foo.net file1 | mail someone@somewhere.net</p>
<p>Using MIME-tool with the <i>mailx</i> command:</p>

<p>mime -S &quot;test message&quot; -F me@foo.net file1 | mailx someone@somewhere.net</p>
<p>Using MIME-tool with the <i>sendmail</i> command:</p>

<p>mime -S &quot;test message&quot; -F me@foo.net file1 | sendmail someone@somewhere.net</p>
 <h2>VERSION</h2>
<p>This is version 1.5.topal3 from June 2009.</p>
 <h2>KNOWN BUGS</h2>
<p>Most of the header values are not properly quoted or folded, so long or complex values for these headers may cause problems. Specifically, the from-address, to-address, carbon-copy-address and content-type headers may not be properly quoted or folded.</p>
<p>For some reason, certain e-mail clients (espcially from a large software company located in Redmond, Washington) don't seem to recognize file attachments as attachments, but instead displays them as inline attachments. (maybe this isn't MIME-tool's fault, but I've gotten a few e-mails about it, so I'm mentioning it here)</p>
 <h2>AUTHOR</h2>
<p><b>mime</b> is written by Jeffrey Dutky &lt;dutky@bellatlantic.net&gt;</p>
<p>Oscar Esteban spotted an off-by-one error in the base64 encoding function.</p>
<p>Sergey Lapin spotted a bug in the filename header construction.</p>
<p>Chris Hemphill noticed that the documentation (this manual page and the README file) didn't include any examples of how to call the program with common mail commands.</p>
<p>Some additional fixes and additions by Phil Brooke to support Topal.</p>
 <h2>AVAILABILITY</h2>
<p>The original MIME-tool package can be downloaded from my web page at http://members.bellatlantic.net/~dutky</p>
<p>This modified version is distributed with Topal:</p>
<p>http://homepage.ntlworld.com/phil.brooke/topal/</p>

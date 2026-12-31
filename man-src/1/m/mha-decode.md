---

title: "mha-decode(1)"
name: "mha-decode"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mha-decode/"
description: "mha-decode – Decode MIME messages"
---

<p>mha-decode – Decode MIME messages</p> <h2>SYNOPSIS</h2>
<p>mha-decode [options] mailfolder ...</p><p>mha-decode [options] -single msg.822</p><h2>DESCRIPTION</h2>
<p><b>mha-decode</b> is a utility program that is part of the <b>MHonArc</b> software package. <b>mha-decode</b> provides basic MIME decoding for mail messages.</p>
<p>If given mail folders as input, all messages within in the mail folders will be decoded. All message parts are written to files. If a filename is specified for a message part, that filename will be used when writing the part to a file. If no filename is specified in the message, a unique name will be used based upon the content-type of the message part.</p>
<p>A single message can be decoded by using the &quot;-single&quot; option.</p> <h2>OPTIONS</h2>
<p><b>mha-decode</b> takes options available to <b>mhonarc</b>, but only those options affect parsing of mail folders are applicable: &quot;-conlen&quot;, &quot;-mhpattern&quot;, &quot;-msgsep&quot;, &quot;-noconlen&quot;, &quot;-outdir&quot;, &quot;-perlinc&quot;, &quot;-rcfile&quot;, &quot;-single&quot;, &quot;-umask&quot;.</p>
<p>Also, <b>mha-decode</b> supports the following additional options:</p>
<dl> 
<dt>&quot;-dcd-digest&quot;</dt> 
<dd>Run in message digest mode. When this option is specified, any embedded &quot;message/rfc822&quot; and &quot;message/news&quot; parts will be saved instead of recursively decoding any parts contained within.</dd>
</dl> <h2>NOTES</h2>
<p>The documentation for <b>MHonArc</b> is distributed in HTML format. Due to its size and organization, it is not suited for manpage format. Consult your system administrator for where the documentation has been installed, or see &quot;AVAILABILITY&quot; on where you can access the documentation on the web.</p> <h2>AVAILABILITY</h2>
<p>&lt;<i>http://www.mhonarc.org/</i>&gt;</p> <h2>AUTHOR</h2>
<p>Earl Hood, mhonarc@mhonarc.org</p>
<p>MHonArc comes with ABSOLUTELY NO WARRANTY and MHonArc may be copied only under the terms of the GNU General Public License, which may be found in the MHonArc distribution.</p>

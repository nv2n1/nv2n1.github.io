---
title: "mshow(1)"
name: "mshow"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mshow/"
description: "mshow – render messages and extract MIME parts"
---

<p><code>mshow</code> – render messages and extract MIME parts</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mshow</code></td> <td>[<code>-h</code> <var>headers</var>] [<code>-A</code> <var>mimetypes</var>] [<code>-nqrBFHLN</code>] [<var>msgs ...</var>]</td> </tr>
</table><table> <tr> <td><code>mshow</code></td> <td><code>-x</code> <var>msg</var> <var>parts ...</var></td> </tr>
</table><table> <tr> <td><code>mshow</code></td> <td><code>-O</code> <var>msg</var> <var>parts ...</var></td> </tr>
</table><table> <tr> <td><code>mshow</code></td> <td><code>-t</code> <var>msgs ...</var></td> </tr>
</table><table> <tr> <td><code>mshow</code></td> <td><code>-R</code> <var>msg</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>mshow</code> renders the specified <var>msgs</var> to the standard output, by default. (See mmsg(7) for the message argument syntax.) If used interactively and no <var>msgs</var> are specified, <code>mshow</code> displays the current message using colorization and a pager.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-h</code> <var>headers</var></dt> 
<dd>Display the headers in the colon-separated list <var>headers</var>, instead of the default headers ‘<code>from:subject:to:cc:date:reply-to:</code>’.</dd> 
<dt><code>-A</code> <var>mimetypes</var></dt> 
<dd>Define ‘<code>mixed/alternative</code>’ preference. <var>mimetypes</var> is a colon-separated list of MIME types which will be preferred, in the order given, when rendering ‘<code>mixed/alternative</code>’ parts. If no MIME type matches, the first MIME part will be rendered. <p>Defaults to ‘<code>text/plain:text/html</code>’.</p> </dd> 
<dt><code>-n</code></dt> 
<dd>Don't update the current message link.</dd> 
<dt><code>-q</code></dt> 
<dd>Don't render the body, stop after header output.</dd> 
<dt><code>-r</code></dt> 
<dd>Don't render the body, print raw body. This may be dangerous to use on a tty.</dd> 
<dt><code>-B</code></dt> 
<dd>Decode encoded-words also in MIME parameters in direct violation of RFC 2047. This is useful if the attachment names look like ‘<code>=?UTF-8?Q?stuff?=</code>’.</dd> 
<dt><code>-F</code></dt> 
<dd>Don't apply filters to MIME parts.</dd> 
<dt><code>-H</code></dt> 
<dd>Don't decode the headers, print all raw headers. This may be dangerous to use on a tty.</dd> 
<dt><code>-L</code></dt> 
<dd>Don't filter the headers, print all decoded headers.</dd> 
<dt><code>-N</code></dt> 
<dd>Don't show MIME structure markers.</dd> 
<dt><code>-x</code> <var>msg</var></dt> 
<dd>Switch to extraction mode: extract <var>parts</var> from the message <var>msg</var> into files. <var>parts</var> can be specified by number, filename or <a href="/docs/linux/man/3-fnmatch/">fnmatch</a>(3) pattern. If no <var>parts</var> are specified, extracts all attachments with a filename.</dd> 
<dt><code>-O</code> <var>msg</var></dt> 
<dd>Like <code>-x</code> but write to standard output. This may be dangerous to use on a tty. When used together with <code>-r</code>, the whole part is raw, that is, un-decoded and including MIME part headers.</dd> 
<dt><code>-t</code></dt> 
<dd>Switch to list mode: list all MIME parts of each <var>msg</var>.</dd> 
<dt><code>-R</code> <var>msg</var></dt> 
<dd>Render the text parts from <var>msg</var>, suitable for use in a reply.</dd>
</dl> <h2>FILTERS</h2>
<p><code>mshow</code>, by default, decodes all ‘<code>text/*</code>’, ‘<code>message/rfc822</code>’ and ‘<code>multipart/*</code>’ parts, and re-encodes them into UTF-8 if necessary.</p>
<p>Other filters can be specified in the file ${MBLAZE:-$HOME/.mblaze}/filter (or via <code>MAILFILTER</code>), in the format:</p>

<p><var>type/subtype</var><code>:</code> <var>command</var></p><p>or</p><p><var>type</var><code>:</code> <var>command</var></p>
<p><code>mshow</code> will then spawn a pipe to <var>command</var>, write the MIME part to standard input and display the output. The environment variable <code>PIPE_CHARSET</code> will be set to the charset declared in the MIME part, if known.</p>
<p>Filters can communicate with <code>mshow</code> using their exit status:</p>
<dl> 
<dt>0</dt> 
<dd>The output is printed as plain text.</dd> 
<dt>62</dt> 
<dd>The output is printed raw, without escaping.</dd> 
<dt>63</dt> 
<dd>Behave as if the filter never ran.</dd> 
<dt>64</dt> 
<dd>The output is an RFC 5322 message that should be rendered again.</dd> 
<dt>65 to 80</dt> 
<dd>Render the <var>n</var>-64th part of this text/multipart part.</dd>
</dl><p>All other exit statuses are regarded as errors.</p><h2>ENVIRONMENT</h2>
<dl> 
<dt><code>MAILFILTER</code></dt> 
<dd>Path to an alternative filter file.</dd> 
<dt><code>MBLAZE_NOCOLOR</code></dt> 
<dd>If non-empty, <code>mshow</code> will not spawn a colorization filter.</dd> 
<dt><code>MBLAZE_PAGER</code></dt> 
<dd>Any non-empty value of the environment variable <code>MBLAZE_PAGER</code> is used instead of the standard pagination program, specified in <code>PAGER</code>. When empty or set to ‘<code>cat</code>’, no pager is spawned.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>mshow</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p>mmsg(7)</p> <h2>AUTHORS</h2>
<p>Leah Neukirchen &lt;<a href="mailto:leah@vuxu.org">leah@vuxu.org</a>&gt;</p> <h2>LICENSE</h2>
<p><code>mshow</code> is in the public domain.</p>
<p>To the extent possible under law, the creator of this work has waived all copyright and related or neighboring rights to this work.</p>
<p><a href="http://creativecommons.org/publicdomain/zero/1.0/">http://creativecommons.org/publicdomain/zero/1.0/</a></p>

---
title: "inline-detox(1)"
name: "inline-detox"
section: "1"
letter: "i"
url: "/docs/linux/man/1-inline-detox/"
description: "inline-detox – clean up filenames (stream-based)"
---

<p><code>inline-detox</code> – clean up filenames (stream-based)</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>inline-detox</code></td> <td>[<code>-f</code> configfile] [<code>-s</code> <var>sequence</var>] [<code>-v</code>]</td> </tr>
</table><table> <tr> <td><code>inline-detox</code></td> <td>[<code>-f</code> configfile] [<code>-s</code> <var>sequence</var>] [<code>-v</code>] <var>file ...</var></td> </tr>
</table><table> <tr> <td><code>inline-detox</code></td> <td>[<code>-L</code>] [<code>-f</code> configfile] [<code>-v</code>]</td> </tr>
</table><table> <tr> <td><code>inline-detox</code></td> <td>[<code>-h</code> | <code>--help</code>]</td> </tr>
</table><table> <tr> <td><code>inline-detox</code></td> <td>[<code>-V</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>inline-detox</code> utility generates new filenames to make them easier to work with under Linux and other Unix-like operating systems. It replaces characters that make it hard to type out a filename with dashes and underscores. It also provides transcoding-based filters, converting ISO-8859-1 or CP-1252 to UTF-8. An additional filter unescapes CGI-escaped filenames.</p>
<p><code>inline-detox</code> reads filename(s) from the input stream and writes the updated filename(s) to the output stream.</p>
<p>If a filename is passed on the command line, <code>inline-detox</code> reads this file and processes each line before writing it to the output stream.</p>
<p>Running <code>detox</code> <code>--inline</code> is identical to running <code>inline-detox</code>.</p> <h3>Sequences</h3>
<p><code>inline-detox</code> is driven by a configurable series of filters, called a sequence. Sequences are covered in more detail in detoxrc(5) and are discoverable with the <code>-L</code> option. The default sequence will run the <var>safe</var> and <var>wipeup</var> filters. Other examples of pre-configured sequences are <var>iso8859_1</var> and <var>iso8859_1-legacy</var>, which both provide transcoding to UTF-8, and then finish with the <var>safe</var> and <var>wipeup</var> filters.</p> <h3>Options</h3>
<dl> 
<dt><code>-f</code> configfile</dt> 
<dd>Use configfile instead of the default configuration files for loading translation sequences. No other config file will be parsed.</dd> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Display helpful information.</dd> 
<dt><code>-L</code></dt> 
<dd>List the currently available sequences. When paired with <code>-v</code> this option shows what filters are used in each sequence and any properties applied to the filters.</dd> 
<dt><code>-s</code> <var>sequence</var></dt> 
<dd>Use <var>sequence</var> instead of <code>default</code>.</dd> 
<dt><code>-v</code></dt> 
<dd>Be verbose about which files are being renamed.</dd> 
<dt><code>-V</code></dt> 
<dd>Show the current version of <code>inline-detox</code>.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/detoxrc</dt> 
<dd>The system-wide detoxrc file.</dd> 
<dt>~/.detoxrc</dt> 
<dd>A user's personal detoxrc. Normally it extends the system-wide detoxrc, unless <code>-f</code> has been specified, in which case, it is ignored.</dd> 
<dt>/usr/share/detox/cp1252.tbl</dt> 
<dd>The provided CP-1252 transcoding table.</dd> 
<dt>/usr/share/detox/iso8859_1.tbl</dt> 
<dd>The provided ISO-8859-1 transcoding table.</dd> 
<dt>/usr/share/detox/safe.tbl</dt> 
<dd>The provided safe character translation table.</dd> 
<dt>/usr/share/detox/unicode.tbl</dt> 
<dd>The provided Unicode control character filtering table, used by the UTF-8 filter.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>echo Foo Bar | <code>inline-detox</code> <code>-s</code> <var>lower</var> <code>-v</code></dt> 
<dd>Will run the sequence <var>lower</var>, listing any changes and returning the result to the output stream.</dd>
</dl> <h2>SEE ALSO</h2>
<p>detox(1), detox.tbl(5), detoxrc(5), <a href="/docs/linux/man/7-ascii/">ascii</a>(7), <a href="/docs/linux/man/7-iso_8859-1/">iso_8859-1</a>(7), <a href="/docs/linux/man/7-unicode/">unicode</a>(7), <a href="/docs/linux/man/7-utf-8/">utf-8</a>(7)</p> <h2>HISTORY</h2>
<p><code>inline-detox</code> was originally designed to clean up files that I had received from friends which had been created using other operating systems. It's trivial to create a filename with spaces, parenthesis, brackets, and ampersands under some operating systems. These have special meaning within FreeBSD and Linux, and cause problems when you go to access them. I created <code>inline-detox</code> to clean up these files.</p>
<p>Version 2.0 stepped back from transliteration out of the box, instead focusing on ease of use. Version 3.0 further shifted this, by removing most of the transliteration from the tables. The primary motivations for this were user-provided feedback, and the fact that many modern Unix-like OSs use UTF-8 as their primary character set. Transliterating from UTF-8 to ASCII in this scenario is lossy and pointless.</p> <h2>AUTHORS</h2>
<p><code>inline-detox</code> was written by Doug Harple.</p>

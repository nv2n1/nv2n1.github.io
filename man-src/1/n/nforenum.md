---

title: "nforenum(1)"
name: "nforenum"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nforenum/"
description: "NFORenum – A tool for checking NFO code for errors, and for beautifying that code"
---

<p><code>NFORenum</code> – A tool for checking NFO code for errors, and for beautifying that code</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>nforenum</code></td> <td>[options] [file [file2 [file3 [...]]]]</td> </tr>
</table><h2>OPTIONS</h2>
<dl> 
<dt><code>--auto-correct</code> | <code>-a</code></dt> 
<dd>Perform some rudimentary automatic correction of incorrect pseudo sprites. This may be specified twice to enable the corrections that are more likely to be incorrect. See the README for detailed information on the auto-correcter.</dd> 
<dt><code>--comments</code>=<var>type</var> | <code>-c</code> <var>type</var></dt> 
<dd>&lt;type&gt; is one character, either /, ;, or #, and specifies the comment style that NFORenum will use. This will not change the header, because grfcodec requires that the header be commented in C++-style.</dd> 
<dt><code>--data</code>[=<var>dir</var>] | <code>-D</code>[<var>dir</var>]</dt> 
<dd>If &lt;dir&gt; is specified, look for the .nforenum directory in &lt;dir&gt;, and create it if not found. <p>If &lt;dir&gt; is not specified, report the location of the .nforenum directory. In either case, eliminate the 5-second wait used to ensure that those not running NFORenum from a command line can see the directory-created message.</p> <p>Default: Look for the .nforenum directory in the current directory, and then in the environment variable <code>HOME</code>, if defined. If not found attempt to create in <code>HOME</code>, then in .</p> </dd> 
<dt><code>--force</code> | <code>-f</code></dt> 
<dd>Forces processing of files that do not look like NFO files. The default is to treat such files as if they specified a too-high info version.</dd> 
<dt><code>--help</code> | <code>-h</code></dt> 
<dd>Display the help message.</dd> 
<dt><code>--lock</code></dt> 
<dd>Locks the current comment command state. Commands will continue to be parsed as normal (so NOPRESERVE will be honored, @@DIFF will be removed, &amp;c.) but their changes (such as turning on the diff-assister) will not be honored.</dd> 
<dt><code>--no-replace</code> | <code>--keep-old</code> | <code>-k</code></dt> 
<dd>Do not replace the old NFO file; write new file to file.new.nfo. Default: Use file[.nfo].new as temporary, rename it to file[.nfo] when done.</dd> 
<dt><code>--silent</code> | <code>-s</code></dt> 
<dd>Silence the progress output in interactive mode.</dd> 
<dt><code>--version</code> | <code>-v</code></dt> 
<dd>Display the version.</dd> 
<dt><code>--write-data</code></dt> 
<dd>Refresh all data files, unless they are newer.</dd>
</dl>
<p>The following options cause NFORenum to behave as if all files started with the associated command. The readme has full details on the comment commands. Options associated with comment commands that require additional information take that information as an argument. With the exception of <code>-L</code>/<code>--let</code>, the options to the command line versions are case insensitive. &quot;ON&quot; and &quot;OFF&quot; may be specified with &quot;+&quot; and &quot;-&quot;, respectively.</p>
<dl> 
<dt><code>--beautify</code> | <code>-b</code></dt> 
<dd>@@BEAUTIFY</dd> 
<dt><code>--diff</code> | <code>-d</code></dt> 
<dd>@@DIFF</dd> 
<dt><code>--let</code> | <code>-L</code></dt> 
<dd>@@LET</dd> 
<dt><code>--lint</code> | <code>-l</code></dt> 
<dd>@@LINT</dd> 
<dt><code>--preserve-messages</code> | <code>-p</code></dt> 
<dd>@@PRESERVEMESSAGES</dd> 
<dt><code>--real-sprites</code> | <code>-r</code></dt> 
<dd>@@REALSPRITES</dd> 
<dt><code>--use-old-nums</code> | <code>-o</code></dt> 
<dd>@@USEOLDSPRITENUMS</dd> 
<dt><code>--warning-disable</code> | <code>-w</code></dt> 
<dd>@@WARNING DISABLE</dd> 
<dt><code>--warning-enable</code> | <code>-W</code></dt> 
<dd>@@WARNING ENABLE</dd>
</dl><p><code>-w</code> and <code>-W</code> (and their long counterparts) also accept a comma-separated list of messages, all of which will be ENABLEd or DISABLEd.</p><h2>SEE ALSO</h2>
<p>The documentation in /usr/share/doc/nforenum/</p> <h2>AUTHOR</h2>
<p>nforenum was written by Dale McCoy, with portions by Dan Masek, Thijs Marinussen, Remko Bijker and Christoph Elsenhans.</p>
<p>This manual page was written by Remko Bijker.</p>

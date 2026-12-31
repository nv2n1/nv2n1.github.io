---

title: "gt5(1)"
name: "gt5"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt5/"
description: "gt5 – a diff-capable 'du-browser'"
---

<p>gt5 – a diff-capable 'du-browser'</p>
 <h2>SYNOPSIS</h2>
<pre><code>gt5 [ dir | file | dir file | file file2 ] [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>gt5</b> reads the output of <b>du</b>, compares it with a du-log saved by the last run, converts it into HTML and opens the resulting file with a <b>textbrowser</b>.</p>
<p>If files are given on the commandline they are expected to be (optionally <i>gzip</i>/<i>bzip2</i>-compressed) logfiles of <b>du -akx /some/dir</b>. It is up to you to take care that the given directories/files represent the same directory. <i>gt5</i> will show lots of new files if you don't. ;-)</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--cut-at float</dt> 
<dd>Files and directories that are below <i>float</i> percent of their parents are not shown. Default is <i>0.1</i>, gt5 will accept values between 0.01 and 30.  </dd> 
<dt>--debug</dt> 
<dd>Turn on debug. Generate HTML files and do not run browser.  </dd> 
<dt>--diff-dir directory</dt> 
<dd>Use <i>directory</i> instead of <i>~/.gt5-diffs/</i> to read/store du-logs. This switch is ignored if gt5 is only used with files.  </dd> 
<dt>--discard</dt> 
<dd>Do not save the current state, in other words: be able to diff against the old state again. This feature is disabled if gt5 is only used with files.  </dd> 
<dt>--help</dt> 
<dd>Display brief help.  </dd> 
<dt>--link-files</dt> 
<dd>Also insert links to files to access them from within gt5. This can be very handy if your browser is configured to handle the files MIME-type correctly. This feature is disabled if gt5 is only used with files.  </dd> 
<dt>--max-depth int</dt> 
<dd>Do not show anything below a depth of <i>int</i> directories. Default is <i>5</i> (also see <b>BUGS</b> below).  </dd> 
<dt>--max-lines int</dt> 
<dd>Only consider the <i>int</i> biggest files and directories within the output of <i>du</i>.  </dd> 
<dt>--no-diffs</dt> 
<dd>Use this if you are not interested in the history of the directories processed, for example in /tmp.  </dd> 
<dt>--save-as file</dt> 
<dd>DEPRECATED, use <b>du -akx</b> or <b>du -ak</b> (see <b>--with-mounts</b>), save the output to a file and run gt5 against one (ore two) of these files later.  </dd> 
<dt>--save-state</dt> 
<dd>Force saving current state, overwriting a previous <i>--discard</i>. (Some people seem to have gt5 aliased to <i>'gt5 --discard'</i>.)  </dd> 
<dt>--verbose</dt> 
<dd>Display messages.  </dd> 
<dt>--with-mounts</dt> 
<dd>By default gt5 calls <b>du</b> with <b>-akx</b> to ignore mounted filesystems. Use this to inspect mounted partitions too, i.e. call <b>du</b> with <b>-ak</b>  </dd>
</dl> <h2>HELPERS</h2>
<p>If <i>gawk</i> or a <i>textbrowser</i> are missing and you want to install them into <i>~/bin </i>(or <i>/usr/local/bin </i>if you have write access there), <i>gt5</i> comes with the following helpers:</p>

<dl> 
<dt>--get-gawk</dt> 
<dd>Download, compile and install a copy of <i>gawk</i>.  </dd> 
<dt>--get-links</dt> 
<dd>Download, compile and install a copy of <i>links</i>.  </dd> 
<dt>--get-links2</dt> 
<dd>Download, compile and install a copy of <i>links2</i>.  </dd> 
<dt>--get-elinks</dt> 
<dd>Download, compile and install a copy of <i>elinks</i>.  </dd>
</dl> <h2>TEXTBROWSERS</h2>
<p>It is recommended to use <i>links </i>with <i>gt5</i>. Other textbrowsers are also possible but there are several good reasons why links is given priority over the others:</p>

<dl> 
<dt>elinks:</dt> 
<dd>links is <i>much</i> faster on startup/exit  </dd> 
<dt>lynx:</dt> 
<dd>does not honor a documents <i>coloring</i>  </dd> 
<dt>netrik:</dt> 
<dd>no colors, <i>unfavourable cursor navigation</i>  </dd> 
<dt>retawq:</dt> 
<dd>no colors, <i>can't</i> handle &lt;a name&gt;-tags  </dd> 
<dt>w3m:</dt> 
<dd><i>Version 0.5.2 and later are known to work. Older versions experienced unfavourable</i> handling of &lt;a name&gt;-tag, <i>unfavourable cursor navigation</i> and no colors</dd>
</dl>
<p>Only <i>links</i>/<i>links2</i>, <i>elinks </i>and <i>lynx</i> are now considered usable (and also chosen in that order). See <b>ENVIRONMENT</b>/<b>GT5_BROWSER</b> below.</p>
 <h2>FILES</h2>
<p><i>~/.gt5.html</i></p>
<p>contains a copy of the last run</p><p><i>~/.gt5-diffs/</i></p><p>compressed du-logs are stored here</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>GT5_BROWSER</dt> 
<dd>force using a (specific) textbrowser  </dd> 
<dt>GT5_CHARSET</dt> 
<dd>force using a (specific) charset for HTML header instead of using <i>$LANG</i>  </dd> 
<dt>GT5_DEBUG_DIR</dt> 
<dd>Directory where to write gt5.debug* data if --debug option is set.  </dd>
</dl> <h2>BUGS</h2>
<p>Directories at depth <b>max-depth</b> are not browsable and so look like files.</p>
 <h2>AUTHOR</h2>
<p>Thomas Sattler &lt;gt5 at gmx dot net&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-du/">du</a></b>(1), <b><a href="/docs/linux/man/1-links/">links</a></b>(1), <b><a href="/docs/linux/man/1-elinks/">elinks</a></b>(1), <b><a href="/docs/linux/man/1-lynx/">lynx</a></b>(1)</p>

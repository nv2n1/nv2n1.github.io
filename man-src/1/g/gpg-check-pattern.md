---

title: "gpg-check-pattern(1)"
name: "gpg-check-pattern"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpg-check-pattern/"
description: "gpg-check-pattern – Check a passphrase on stdin against the patternfile"
---

<p><b>gpg-check-pattern</b> - Check a passphrase on stdin against the patternfile</p> <h2>SYNOPSIS</h2>
<pre><code>gpg-check-pattern [options] patternfile</code></pre><h2>DESCRIPTION</h2>
<p><b>gpg-check-pattern</b> checks a passphrase given on stdin against a specified pattern file.</p>
<p>The pattern file is line based with comment lines beginning on the <i>first</i> position with a <b>#</b>. Empty lines and lines with only white spaces are ignored. The actual pattern lines may either be verbatim string pattern and match as they are (trailing spaces are ignored) or extended regular expressions indicated by a <b>/</b> or <b>!/</b> in the first column and terminated by another <b>/</b> or end of line. If a regular expression starts with <b>!/</b> the match result is reversed. By default all comparisons are case insensitive.</p>
<p>Tag lines may be used to further control the operation of this tool. The currently defined tags are:</p>

<dl> 
<dt><b>[icase]</b></dt> 
<dd>Switch to case insensitive comparison for all further patterns. This is the default.  </dd> 
<dt><b>[case]</b></dt> 
<dd>Switch to case sensitive comparison for all further patterns.  </dd> 
<dt><b>[reject]</b></dt> 
<dd>Switch to reject mode. This is the default mode.  </dd> 
<dt><b>[accept]</b></dt> 
<dd>Switch to accept mode.</dd>
</dl>
<p>In the future more tags may be introduced and thus it is advisable not to start a plain pattern string with an open bracket. The tags must be given verbatim on the line with no spaces to the left or any non white space characters to the right.</p>
<p>In reject mode the program exits on the first match with an exit code of 1 (failure). If at the end of the pattern list the reject mode is still active the program exits with code 0 (success).</p>
<p>In accept mode blocks of patterns are used. A block starts at the next pattern after an &quot;accept&quot; tag and ends with the last pattern before the next &quot;accept&quot; or &quot;reject&quot; tag or at the end of the pattern list. If all patterns in a block match the program exits with an exit code of 0 (success). If any pattern in a block do not match the next pattern block is evaluated. If at the end of the pattern list the accept mode is still active the program exits with code 1 (failure).</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--verbose</b></dt> 
<dd>Enable extra informational output.  </dd> 
<dt><b>--check</b></dt> 
<dd>Run only a syntax check on the patternfile.  </dd> 
<dt><b>--null</b></dt> 
<dd>Input is expected to be null delimited.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gpg-agent/">gpg-agent</a></b>(1),</p>
<p>The full documentation for this tool is maintained as a Texinfo manual. If GnuPG and the info program are properly installed at your site, the command</p>
 <pre>info gnupg</pre> <p>should give you access to the complete manual including a menu structure and an index.</p>

---

title: "checkbashisms(1)"
name: "checkbashisms"
section: "1"
letter: "c"
url: "/docs/linux/man/1-checkbashisms/"
description: "checkbashisms – check for bashisms in /bin/sh scripts"
---

<p>checkbashisms – check for bashisms in /bin/sh scripts</p> <h2>SYNOPSIS</h2>
<pre><code>checkbashisms script ...
checkbashisms --help|--version</code></pre><h2>DESCRIPTION</h2>
<p><b>checkbashisms</b>, based on one of the checks from the <b>lintian</b> system, performs basic checks on <i>/bin/sh</i> shell scripts for the possible presence of bashisms. It takes the names of the shell scripts on the command line, and outputs warnings if possible bashisms are detected.</p>
<p>Note that the definition of a bashism in this context roughly equates to &quot;a shell feature that is not required to be supported by POSIX&quot;; this means that some issues flagged may be permitted under optional sections of POSIX, such as XSI or User Portability.</p>
<p>In cases where POSIX and Debian Policy disagree, <b>checkbashisms</b> by default allows extensions permitted by Policy but may also provide options for stricter checking.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Show a summary of options.</dd> 
<dt><b>--newline</b>, <b>-n</b></dt> 
<dd>Check for &quot;<b>echo -n</b>&quot; usage (non POSIX but required by Debian Policy 10.4.)</dd> 
<dt><b>--posix</b>, <b>-p</b></dt> 
<dd>Check for issues which are non POSIX but required to be supported by Debian Policy 10.4 (implies <b>-n</b>).</dd> 
<dt><b>--force</b>, <b>-f</b></dt> 
<dd>Force each script to be checked, even if it would normally not be (for instance, it has a bash or non POSIX shell shebang or appears to be a shell wrapper).</dd> 
<dt><b>--lint</b>, <b>-l</b></dt> 
<dd>Act like a linter, for integration into a text editor. Possible bashisms will be printed in stdout, like so:</dd>
<dd><i>{filename}:{lineno}:1: warning: possible bashism; {explanation}</i></dd></dl>
<dl> 
<dt><b>--extra</b>, <b>-x</b></dt> 
<dd>Highlight lines which, whilst they do not contain bashisms, may be useful in determining whether a particular issue is a false positive which may be ignored. For example, the use of &quot;<b>$BASH_ENV</b>&quot; may be preceded by checking whether &quot;<b>$BASH</b>&quot; is set.</dd> 
<dt><b>--early-fail</b>, <b>-e</b></dt> 
<dd>Exit right after a first error is seen.</dd> 
<dt><b>--version</b>, <b>-v</b></dt> 
<dd>Show version and copyright information.</dd>
</dl> <h2>EXIT VALUES</h2>
<p>The exit value will be 0 if no possible bashisms or other problems were detected. Otherwise it will be the sum of the following error values:</p>
<dl> 
<dt>1</dt> 
<dd>A possible bashism was detected.</dd> 
<dt>2</dt> 
<dd>A file was skipped for some reason, for example, because it was unreadable or not found. The warning message will give details.</dd> 
<dt>4</dt> 
<dd>No bashisms were detected in a bash script.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p> <h2>AUTHOR</h2>
<p><b>checkbashisms</b> was originally written as a shell script by Yann Dirson &lt;<i>dirson@debian.org</i>&gt; and rewritten in Perl with many more features by Julian Gilbey &lt;<i>jdg@debian.org</i>&gt;.</p>

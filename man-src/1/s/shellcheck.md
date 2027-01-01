---

title: "shellcheck(1)"
name: "shellcheck"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shellcheck/"
description: "shellcheck – Shell script analysis tool"
---

<p>shellcheck – Shell script analysis tool</p> <h2>SYNOPSIS</h2>
<pre><code>shellcheck [OPTIONS...] FILES...</code></pre><h2>DESCRIPTION</h2>
<p>ShellCheck is a static analysis and linting tool for sh/bash scripts. It's mainly focused on handling typical beginner and intermediate level syntax errors and pitfalls where the shell just gives a cryptic error message or strange behavior, but it also reports on a few more advanced issues where corner cases can cause delayed failures.</p>
<p>ShellCheck gives shell specific advice. Consider this line:</p>
<dl> 
 
<dd> <pre>(( area = 3.14*r*r ))
    </pre> </dd> 
<dt>•</dt> 
<dd>For scripts starting with #!/bin/sh (or when using -s sh), ShellCheck will warn that (( .. )) is not POSIX compliant (similar to checkbashisms).</dd> 
<dt>•</dt> 
<dd>For scripts starting with #!/bin/bash (or using -s bash), ShellCheck will warn that decimals are not supported.</dd> 
<dt>•</dt> 
<dd>For scripts starting with #!/bin/ksh (or using -s ksh), ShellCheck will not warn at all, as ksh supports decimals in arithmetic contexts.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--check-sourced</b></dt> 
<dd>Emit warnings in sourced files. Normally, shellcheck will only warn about issues in the specified files. With this option, any issues in sourced files will also be reported.</dd> 
<dt><b>-C</b>[<i>WHEN</i>], <b>--color</b>[=<i>WHEN</i>]</dt> 
<dd>For TTY output, enable colors <i>always</i>, <i>never</i> or <i>auto</i>. The default is <i>auto</i>. <b>--color</b> without an argument is equivalent to <b>--color=always</b>.</dd> 
<dt><b>-i</b> <i>CODE1</i>[,<i>CODE2</i>...], <b>--include=</b><i>CODE1</i>[,<i>CODE2</i>...]</dt> 
<dd>Explicitly include only the specified codes in the report. Subsequent <b>-i</b> options are cumulative, but all the codes can be specified at once, comma-separated as a single argument. Include options override any provided exclude options.</dd> 
<dt><b>-e</b> <i>CODE1</i>[,<i>CODE2</i>...], <b>--exclude=</b><i>CODE1</i>[,<i>CODE2</i>...]</dt> 
<dd>Explicitly exclude the specified codes from the report. Subsequent <b>-e</b> options are cumulative, but all the codes can be specified at once, comma-separated as a single argument.</dd> 
<dt><b>--extended-analysis=true/false</b></dt> 
<dd>Enable/disable Dataflow Analysis to identify more issues (default true). If ShellCheck uses too much CPU/RAM when checking scripts with several thousand lines of code, extended analysis can be disabled with this flag or a directive. This flag overrides directives and rc files.</dd> 
<dt><b>-f</b> <i>FORMAT</i>, <b>--format=</b><i>FORMAT</i></dt> 
<dd>Specify the output format of shellcheck, which prints its results in the standard output. Subsequent <b>-f</b> options are ignored, see <b>FORMATS</b> below for more information.</dd> 
<dt><b>--list-optional</b></dt> 
<dd>Output a list of known optional checks. These can be enabled with <b>-o</b> flags or <b>enable</b> directives.</dd> 
<dt><b>--norc</b></dt> 
<dd>Don't try to look for .shellcheckrc configuration files.</dd> 
<dt><b>--rcfile</b> <i>RCFILE</i></dt> 
<dd>Prefer the specified configuration file over searching for one in the default locations.</dd> 
<dt><b>-o</b> <i>NAME1</i>[,<i>NAME2</i>...], <b>--enable=</b><i>NAME1</i>[,<i>NAME2</i>...]</dt> 
<dd>Enable optional checks. The special name <i>all</i> enables all of them. Subsequent <b>-o</b> options accumulate. This is equivalent to specifying <b>enable</b> directives.</dd> 
<dt><b>-P</b> <i>SOURCEPATH</i>, <b>--source-path=</b><i>SOURCEPATH</i></dt> 
<dd>Specify paths to search for sourced files, separated by : on Unix and ; on Windows. This is equivalent to specifying search-path directives.</dd> 
<dt><b>-s</b> <i>shell</i>, <b>--shell=</b><i>shell</i></dt> 
<dd>Specify Bourne shell dialect. Valid values are <i>sh</i>, <i>bash</i>, <i>dash</i>, <i>ksh</i>, and <i>busybox</i>. The default is to deduce the shell from the file's shell directive, shebang, or .bash/.bats/.dash/.ksh extension, in that order. <i>sh</i> refers to POSIX sh (not the system's), and will warn of portability issues.</dd> 
<dt><b>-S</b> <i>SEVERITY</i>, <b>--severity=</b><i>severity</i></dt> 
<dd>Specify minimum severity of errors to consider. Valid values in order of severity are <i>error</i>, <i>warning</i>, <i>info</i> and <i>style</i>. The default is <i>style</i>.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version information and exit.</dd> 
<dt><b>-W</b> <i>NUM</i>, <b>--wiki-link-count=NUM</b></dt> 
<dd>For TTY output, show <i>NUM</i> wiki links to more information about mentioned warnings. Set to 0 to disable them entirely.</dd> 
<dt><b>-x</b>, <b>--external-sources</b></dt> 
<dd>Follow source statements even when the file is not specified as input. By default, shellcheck will only follow files specified on the command line (plus /dev/null). This option allows following any file the script may source.</dd>
</dl> <p>This option may also be enabled using external-sources=true in .shellcheckrc. This flag takes precedence.</p> <dl> 
<dt><b>FILES...</b></dt> 
<dd>One or more script files to check, or &quot;-&quot; for standard input.</dd>
</dl> <h2>FORMATS</h2>
<dl> 
<dt><b>tty</b></dt> 
<dd>Plain text, human readable output. This is the default.</dd> 
<dt><b>gcc</b></dt> 
<dd>GCC compatible output. Useful for editors that support compiling and showing syntax errors.</dd>
</dl> <p>For example, in Vim, :set makeprg=shellcheck\ -f\ gcc\ % will allow using :make to check the script, and :cnext to jump to the next error.</p>
<dl> 
 
<dd> <pre>&lt;file&gt;:&lt;line&gt;:&lt;column&gt;: &lt;type&gt;: &lt;message&gt;
    </pre> </dd>
</dl> <dl> 
<dt><b>checkstyle</b></dt> 
<dd>Checkstyle compatible XML output. Supported directly or through plugins by many IDEs and build monitoring systems.</dd>
<dd> <pre>&lt;?xml version='1.0' encoding='UTF-8'?&gt;
&lt;checkstyle version='4.3'&gt;
  &lt;file name='file'&gt;
    &lt;error
      line='line'
      column='column'
      severity='severity'
      message='message'
      source='ShellCheck.SC####' /&gt;
    ...
  &lt;/file&gt;
  ...
&lt;/checkstyle&gt;
    </pre> </dd></dl> <dl> 
<dt><b>diff</b></dt> 
<dd>Auto-fixes in unified diff format. Can be piped to git apply or patch -p1 to automatically apply fixes.</dd>
<dd> <pre>--- a/test.sh
+++ b/test.sh
@@ -2,6 +2,6 @@
 ## Example of a broken script.
 for f in $(ls *.m3u)
 do
-  grep -qi hq.*mp3 $f \
+  grep -qi hq.*mp3 &quot;$f&quot; \
     &amp;&amp; echo -e 'Playlist $f contains a HQ file in mp3 format'
 done
    </pre> </dd></dl> <dl> 
<dt><b>json1</b></dt> 
<dd>Json is a popular serialization format that is more suitable for web applications. ShellCheck's json is compact and contains only the bare minimum. Tabs are counted as 1 character.</dd>
<dd> <pre>{
  comments: [
    {
      &quot;file&quot;: &quot;filename&quot;,
      &quot;line&quot;: lineNumber,
      &quot;column&quot;: columnNumber,
      &quot;level&quot;: &quot;severitylevel&quot;,
      &quot;code&quot;: errorCode,
      &quot;message&quot;: &quot;warning message&quot;
    },
    ...
  ]
}
    </pre> </dd></dl> <dl> 
<dt><b>json</b></dt> 
<dd>This is a legacy version of the <b>json1</b> format. It's a raw array of comments, and all offsets have a tab stop of 8.</dd> 
<dt><b>quiet</b></dt> 
<dd>Suppress all normal output. Exit with zero if no issues are found, otherwise exit with one. Stops processing after the first issue.</dd>
</dl> <h2>DIRECTIVES</h2>
<p>ShellCheck directives can be specified as comments in the shell script. If they appear before the first command, they are considered file-wide. Otherwise, they apply to the immediately following command or block:</p>
<dl> 
 
<dd> <pre># shellcheck key=value key=value
command-or-structure
    </pre> </dd>
</dl>
<p>For example, to suppress SC2035 about using ./*.jpg:</p>
<dl> 
 
<dd> <pre># shellcheck disable=SC2035
echo &quot;Files: &quot; *.jpg
    </pre> </dd>
</dl>
<p>To tell ShellCheck where to look for an otherwise dynamically determined file:</p>
<dl> 
 
<dd> <pre># shellcheck source=./lib.sh
source &quot;$(find_install_dir)/lib.sh&quot;
    </pre> </dd>
</dl>
<p>Here a shell brace group is used to suppress a warning on multiple lines:</p>
<dl> 
 
<dd> <pre># shellcheck disable=SC2016
{
  echo 'Modifying $PATH'
  echo 'PATH=foo:$PATH' &gt;&gt; ~/.bashrc
}
    </pre> </dd>
</dl>
<p>Valid keys are:</p>
<dl> 
<dt><b>disable</b></dt> 
<dd>Disables a comma separated list of error codes for the following command. The command can be a simple command like echo foo, or a compound command like a function definition, subshell block or loop. A range can be be specified with a dash, e.g. disable=SC3000-SC4000 to exclude 3xxx. All warnings can be disabled with disable=all.</dd> 
<dt><b>enable</b></dt> 
<dd>Enable an optional check by name, as listed with <b>--list-optional</b>. Only file-wide enable directives are considered.</dd> 
<dt><b>extended-analysis</b></dt> 
<dd>Set to true/false to enable/disable dataflow analysis. Specifying # shellcheck extended-analysis=false in particularly large (2000+ line) auto-generated scripts will reduce ShellCheck's resource usage at the expense of certain checks. Extended analysis is enabled by default.</dd> 
<dt><b>external-sources</b></dt> 
<dd>Set to true in .shellcheckrc to always allow ShellCheck to open arbitrary files from 'source' statements (the way most tools do).</dd>
</dl> <p>This option defaults to false only due to ShellCheck's origin as a remote service for checking untrusted scripts. It can safely be enabled for normal development.</p> <dl> 
<dt><b>source</b></dt> 
<dd>Overrides the filename included by a source/. statement. This can be used to tell shellcheck where to look for a file whose name is determined at runtime, or to skip a source by telling it to use /dev/null.</dd> 
<dt><b>source-path</b></dt> 
<dd>Add a directory to the search path for source/. statements (by default, only ShellCheck's working directory is included). Absolute paths will also be rooted in these paths. The special path SCRIPTDIR can be used to specify the currently checked script's directory, as in source-path=SCRIPTDIR or source-path=SCRIPTDIR/../libs. Multiple paths accumulate, and -P takes precedence over them.</dd> 
<dt><b>shell</b></dt> 
<dd>Overrides the shell detected from the shebang. This is useful for files meant to be included (and thus lacking a shebang), or possibly as a more targeted alternative to 'disable=SC2039'.</dd>
</dl> <h2>RC FILES</h2>
<p>Unless --norc is used, ShellCheck will look for a file .shellcheckrc or shellcheckrc in the script's directory and each parent directory. If found, it will read key=value pairs from it and treat them as file-wide directives.</p>
<p>Here is an example .shellcheckrc:</p>
<dl> 
 
<dd> <pre># Look for 'source'd files relative to the checked script,
# and also look for absolute paths in /mnt/chroot
source-path=SCRIPTDIR
source-path=/mnt/chroot
# Since 0.9.0, values can be quoted with '' or &quot;&quot; to allow spaces
source-path=&quot;My Documents/scripts&quot;
# Allow opening any 'source'd file, even if not specified as input
external-sources=true
# Turn on warnings for unquoted variables with safe values
enable=quote-safe-variables
# Turn on warnings for unassigned uppercase variables
enable=check-unassigned-uppercase
# Allow [ ! -z foo ] instead of suggesting -n
disable=SC2236
    </pre> </dd>
</dl>
<p>If no .shellcheckrc is found in any of the parent directories, ShellCheck will look in ~/.shellcheckrc followed by the $XDG_CONFIG_HOME (usually ~/.config/shellcheckrc) on Unix, or %APPDATA%/shellcheckrc on Windows. Only the first file found will be used.</p>
<p>Note for Snap users: the Snap sandbox disallows access to hidden files. Use shellcheckrc without the dot instead.</p>
<p>Note for Docker users: ShellCheck will only be able to look for files that are mounted in the container, so ~/.shellcheckrc will not be read.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The environment variable SHELLCHECK_OPTS can be set with default flags:</p>
<dl> 
 
<dd> <pre>export SHELLCHECK_OPTS='--shell=bash --exclude=SC2016'
    </pre> </dd>
</dl>
<p>Its value will be split on spaces and prepended to the command line on each invocation.</p> <h2>RETURN VALUES</h2>
<p>ShellCheck uses the following exit codes:</p>
<dl> 
<dt>•</dt> 
<dd>0: All files successfully scanned with no issues.</dd> 
<dt>•</dt> 
<dd>1: All files successfully scanned with some issues.</dd> 
<dt>•</dt> 
<dd>2: Some files could not be processed (e.g. file not found).</dd> 
<dt>•</dt> 
<dd>3: ShellCheck was invoked with bad syntax (e.g. unknown flag).</dd> 
<dt>•</dt> 
<dd>4: ShellCheck was invoked with bad options (e.g. unknown formatter).</dd>
</dl> <h2>LOCALE</h2>
<p>This version of ShellCheck is only available in English. All files are leniently decoded as UTF-8, with a fallback of ISO-8859-1 for invalid sequences. LC_CTYPE is respected for output, and defaults to UTF-8 for locales where encoding is unspecified (such as the C locale).</p>
<p>Windows users seeing commitBuffer: invalid argument (invalid character) should set their terminal to use UTF-8 with chcp 65001.</p> <h2>KNOWN INCOMPATIBILITIES</h2>
<p>(If nothing in this section makes sense, you are unlikely to be affected by it)</p>
<p>To avoid confusing and misguided suggestions, ShellCheck requires function bodies to be either { brace groups; } or ( subshells ), and function names containing []*=! are only recognized after a function keyword.</p>
<p>The following unconventional function definitions are identical in Bash, but ShellCheck only recognizes the latter.</p>
<dl> 
 
<dd> <pre>[x!=y] () [[ $1 ]]
function [x!=y] () { [[ $1 ]]; }
    </pre> </dd>
</dl>
<p>Shells without the function keyword do not allow these characters in function names to begin with. Function names containing {} are not supported at all.</p>
<p>Further, if ShellCheck sees [x!=y] it will assume this is an invalid comparison. To invoke the above function, quote the command as in '[x!=y]', or to retain the same globbing behavior, use command [x!=y].</p>
<p>ShellCheck imposes additional restrictions on the [ command to help diagnose common invalid uses. While [ $x= 1 ] is defined in POSIX, ShellCheck will assume it was intended as the much more likely comparison [ &quot;$x&quot; = 1 ] and fail accordingly. For unconventional or dynamic uses of the [ command, use test or \[ instead.</p> <h2>REPORTING BUGS</h2>
<p>Bugs and issues can be reported on GitHub:</p>
<p>https://github.com/koalaman/shellcheck/issues</p> <h2>AUTHORS</h2>
<p>ShellCheck is developed and maintained by Vidar Holen, with assistance from a long list of wonderful contributors.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012-2025, Vidar Holen and contributors. Licensed under the GNU General Public License version 3 or later, see https://gnu.org/licenses/gpl.html</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-sh/">sh</a>(1), <a href="/docs/linux/man/1-bash/">bash</a>(1), <a href="/docs/linux/man/1-dash/">dash</a>(1), <a href="/docs/linux/man/1-ksh/">ksh</a>(1)</p>

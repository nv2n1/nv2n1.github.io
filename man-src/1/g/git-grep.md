---

title: "git-grep(1)"
name: "git-grep"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-grep/"
description: "git-grep – Print lines matching a pattern"
---

<p>git-grep – Print lines matching a pattern</p> <h2>SYNOPSIS</h2>
<pre><code>git grep [-a | --text] [-I] [--textconv] [-i | --ignore-case] [-w | --word-regexp]
           [-v | --invert-match] [-h|-H] [--full-name]
           [-E | --extended-regexp] [-G | --basic-regexp]
           [-P | --perl-regexp]
           [-F | --fixed-strings] [-n | --line-number] [--column]
           [-l | --files-with-matches] [-L | --files-without-match]
           [(-O | --open-files-in-pager) [&lt;pager&gt;]]
           [-z | --null]
           [ -o | --only-matching ] [-c | --count] [--all-match] [-q | --quiet]
           [--max-depth &lt;depth&gt;] [--[no-]recursive]
           [--color[=&lt;when&gt;] | --no-color]
           [--break] [--heading] [-p | --show-function]
           [-A &lt;post-context&gt;] [-B &lt;pre-context&gt;] [-C &lt;context&gt;]
           [-W | --function-context]
           [(-m | --max-count) &lt;num&gt;]
           [--threads &lt;num&gt;]
           [-f &lt;file&gt;] [-e] &lt;pattern&gt;
           [--and|--or|--not|(|)|-e &lt;pattern&gt;...]
           [--recurse-submodules] [--parent-basename &lt;basename&gt;]
           [ [--[no-]exclude-standard] [--cached | --untracked | --no-index] | &lt;tree&gt;...]
           [--] [&lt;pathspec&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Look for specified patterns in the tracked files in the work tree, blobs registered in the index file, or blobs in given tree objects. Patterns are lists of one or more search expressions separated by newline characters. An empty string as search expression matches all lines.</p> <h2>OPTIONS</h2>
<p><b>--cached</b></p>
<p>Instead of searching tracked files in the working tree, search blobs registered in the index file.</p>
<p><b>--untracked</b></p>
<p>In addition to searching in the tracked files in the working tree, search also in untracked files.</p>
<p><b>--no-index</b></p>
<p>Search files in the current directory that is not managed by Git, or by ignoring that the current directory is managed by Git. This is rather similar to running the regular <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1) utility with its <b>-r</b> option specified, but with some additional benefits, such as using pathspec patterns to limit paths; see the <b>pathspec</b> entry in <b><a href="/docs/linux/man/7-gitglossary/">gitglossary</a></b>(7) for more information.</p><p>This option cannot be used together with <b>--cached</b> or <b>--untracked</b>. See also <b>grep.fallbackToNoIndex</b> in <i>CONFIGURATION</i> below.</p> <p><b>--no-exclude-standard</b></p>
<p>Also search in ignored files by not honoring the <b>.gitignore</b> mechanism. Only useful with <b>--untracked</b>.</p>
<p><b>--exclude-standard</b></p>
<p>Do not pay attention to ignored files specified via the <b>.gitignore</b> mechanism. Only useful when searching files in the current directory with <b>--no-index</b>.</p>
<p><b>--recurse-submodules</b></p>
<p>Recursively search in each submodule that is active and checked out in the repository. When used in combination with the <i>&lt;tree&gt;</i> option the prefix of all submodule output will be the name of the parent project’s <i>&lt;tree&gt;</i> object. This option cannot be used together with <b>--untracked</b>, and it has no effect if <b>--no-index</b> is specified.</p>
<p><b>-a</b>, <b>--text</b></p>
<p>Process binary files as if they were text.</p>
<p><b>--textconv</b></p>
<p>Honor textconv filter settings.</p>
<p><b>--no-textconv</b></p>
<p>Do not honor textconv filter settings. This is the default.</p>
<p><b>-i</b>, <b>--ignore-case</b></p>
<p>Ignore case differences between the patterns and the files.</p>
<p><b>-I</b></p>
<p>Don’t match the pattern in binary files.</p>
<p><b>--max-depth</b> <i>&lt;depth&gt;</i></p>
<p>For each <i>&lt;pathspec&gt;</i> given on command line, descend at most <i>&lt;depth&gt;</i> levels of directories. A value of -1 means no limit. This option is ignored if <i>&lt;pathspec&gt;</i> contains active wildcards. In other words if &quot;a*&quot; matches a directory named &quot;a*&quot;, &quot;*&quot; is matched literally so <b>--max-depth</b> is still effective.</p>
<p><b>-r</b>, <b>--recursive</b></p>
<p>Same as <b>--max-depth=-1</b>; this is the default.</p>
<p><b>--no-recursive</b></p>
<p>Same as <b>--max-depth=0</b>.</p>
<p><b>-w</b>, <b>--word-regexp</b></p>
<p>Match the pattern only at word boundary (either begin at the beginning of a line, or preceded by a non-word character; end at the end of a line or followed by a non-word character).</p>
<p><b>-v</b>, <b>--invert-match</b></p>
<p>Select non-matching lines.</p>
<p><b>-h</b>, <b>-H</b></p>
<p>By default, the command shows the filename for each match. <b>-h</b> option is used to suppress this output. <b>-H</b> is there for completeness and does not do anything except it overrides <b>-h</b> given earlier on the command line.</p>
<p><b>--full-name</b></p>
<p>When run from a subdirectory, the command usually outputs paths relative to the current directory. This option forces paths to be output relative to the project top directory.</p>
<p><b>-E</b>, <b>--extended-regexp</b>, <b>-G</b>, <b>--basic-regexp</b></p>
<p>Use POSIX extended/basic regexp for patterns. Default is to use basic regexp.</p>
<p><b>-P</b>, <b>--perl-regexp</b></p>
<p>Use Perl-compatible regular expressions for patterns.</p><p>Support for these types of regular expressions is an optional compile-time dependency. If Git wasn’t compiled with support for them providing this option will cause it to die.</p> <p><b>-F</b>, <b>--fixed-strings</b></p>
<p>Use fixed strings for patterns (don’t interpret pattern as a regex).</p>
<p><b>-n</b>, <b>--line-number</b></p>
<p>Prefix the line number to matching lines.</p>
<p><b>--column</b></p>
<p>Prefix the 1-indexed byte-offset of the first match from the start of the matching line.</p>
<p><b>-l</b>, <b>--files-with-matches</b>, <b>--name-only</b>, <b>-L</b>, <b>--files-without-match</b></p>
<p>Instead of showing every matched line, show only the names of files that contain (or do not contain) matches. For better compatibility with <b>git</b> <b>diff</b>, <b>--name-only</b> is a synonym for <b>--files-with-matches</b>.</p>
<p><b>-O</b>[<i>&lt;pager&gt;</i>], <b>--open-files-in-pager</b>[<b>=</b><i>&lt;pager&gt;</i>]</p>
<p>Open the matching files in the pager (not the output of <b>grep</b>). If the pager happens to be &quot;less&quot; or &quot;vi&quot;, and the user specified only one pattern, the first file is positioned at the first match automatically. The <b>pager</b> argument is optional; if specified, it must be stuck to the option without a space. If <b>pager</b> is unspecified, the default pager will be used (see <b>core.pager</b> in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)).</p>
<p><b>-z</b>, <b>--null</b></p>
<p>Use \0 as the delimiter for pathnames in the output, and print them verbatim. Without this option, pathnames with &quot;unusual&quot; characters are quoted as explained for the configuration variable <b>core.quotePath</b> (see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)).</p>
<p><b>-o</b>, <b>--only-matching</b></p>
<p>Print only the matched (non-empty) parts of a matching line, with each such part on a separate output line.</p>
<p><b>-c</b>, <b>--count</b></p>
<p>Instead of showing every matched line, show the number of lines that match.</p>
<p><b>--color</b>[<b>=</b><i>&lt;when&gt;</i>]</p>
<p>Show colored matches. The value must be <b>always</b> (the default), <b>never</b>, or <b>auto</b>.</p>
<p><b>--no-color</b></p>
<p>Turn off match highlighting, even when the configuration file gives the default to color output. Same as <b>--color=never</b>.</p>
<p><b>--break</b></p>
<p>Print an empty line between matches from different files.</p>
<p><b>--heading</b></p>
<p>Show the filename above the matches in that file instead of at the start of each shown line.</p>
<p><b>-p</b>, <b>--show-function</b></p>
<p>Show the preceding line that contains the function name of the match, unless the matching line is a function name itself. The name is determined in the same way as <b>git</b> <b>diff</b> works out patch hunk headers (see <i>Defining a custom hunk-header</i> in <b><a href="/docs/linux/man/5-gitattributes/">gitattributes</a></b>(5)).</p>
<p><b>-</b><i>&lt;num&gt;</i>, <b>-C</b> <i>&lt;num&gt;</i>, <b>--context</b> <i>&lt;num&gt;</i></p>
<p>Show <i>&lt;num&gt;</i> leading and trailing lines, and place a line containing <b>--</b> between contiguous groups of matches.</p>
<p><b>-A</b> <i>&lt;num&gt;</i>, <b>--after-context</b> <i>&lt;num&gt;</i></p>
<p>Show <i>&lt;num&gt;</i> trailing lines, and place a line containing <b>--</b> between contiguous groups of matches.</p>
<p><b>-B</b> <i>&lt;num&gt;</i>, <b>--before-context</b> <i>&lt;num&gt;</i></p>
<p>Show <i>&lt;num&gt;</i> leading lines, and place a line containing <b>--</b> between contiguous groups of matches.</p>
<p><b>-W</b>, <b>--function-context</b></p>
<p>Show the surrounding text from the previous line containing a function name up to the one before the next function name, effectively showing the whole function in which the match was found. The function names are determined in the same way as <b>git</b> <b>diff</b> works out patch hunk headers (see <i>Defining a custom hunk-header</i> in <b><a href="/docs/linux/man/5-gitattributes/">gitattributes</a></b>(5)).</p>
<p><b>-m</b> <i>&lt;num&gt;</i>, <b>--max-count</b> <i>&lt;num&gt;</i></p>
<p>Limit the amount of matches per file. When using the <b>-v</b> or <b>--invert-match</b> option, the search stops after the specified number of non-matches. A value of -1 will return unlimited results (the default). A value of 0 will exit immediately with a non-zero status.</p>
<p><b>--threads</b> <i>&lt;num&gt;</i></p>
<p>Number of <b>grep</b> worker threads to use. See <b>NOTES</b> <b>ON</b> <b>THREADS</b> and <b>grep.threads</b> in <i>CONFIGURATION</i> for more information.</p>
<p><b>-f</b> <i>&lt;file&gt;</i></p>
<p>Read patterns from <i>&lt;file&gt;</i>, one per line.</p><p>Passing the pattern via <i>&lt;file&gt;</i> allows for providing a search pattern containing a \0.</p>
<p>Not all pattern types support patterns containing \0. Git will error out if a given pattern type can’t support such a pattern. The <b>--perl-regexp</b> pattern type when compiled against the PCRE v2 backend has the widest support for these types of patterns.</p>
<p>In versions of Git before 2.23.0 patterns containing \0 would be silently considered fixed. This was never documented, there were also odd and undocumented interactions between e.g. non-ASCII patterns containing \0 and <b>--ignore-case</b>.</p>
<p>In future versions we may learn to support patterns containing \0 for more search backends, until then we’ll die when the pattern type in question doesn’t support them.</p> <p><b>-e</b></p>
<p>The next parameter is the pattern. This option has to be used for patterns starting with <b>-</b> and should be used in scripts passing user input to grep. Multiple patterns are combined by <b>or</b>.</p>
<p><b>--and</b>, <b>--or</b>, <b>--not</b>, ( <b>...</b> )</p>
<p>Specify how multiple patterns are combined using Boolean expressions. <b>--or</b> is the default operator. <b>--and</b> has higher precedence than <b>--or</b>. <b>-e</b> has to be used for all patterns.</p>
<p><b>--all-match</b></p>
<p>When giving multiple pattern expressions combined with <b>--or</b>, this flag is specified to limit the match to files that have lines to match all of them.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Do not output matched lines; instead, exit with status 0 when there is a match and with non-zero status when there isn’t.</p>
<p><i>&lt;tree&gt;</i>...</p>
<p>Instead of searching tracked files in the working tree, search blobs in the given trees.</p>
<p><b>--</b></p>
<p>Signals the end of options; the rest of the parameters are <i>&lt;pathspec&gt;</i> limiters.</p>
<p><i>&lt;pathspec&gt;</i>...</p>
<p>If given, limit the search to paths matching at least one pattern. Both leading paths match and <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7) patterns are supported.</p><p>For more details about the <i>&lt;pathspec&gt;</i> syntax, see the <b>pathspec</b> entry in <b><a href="/docs/linux/man/7-gitglossary/">gitglossary</a></b>(7).</p> <h2>EXAMPLES</h2>
<p><b>git</b> <b>grep</b> 'time_t' <b>--</b> '*.[<b>ch</b>]'</p>
<p>Looks for <b>time_t</b> in all tracked .c and .h files in the working directory and its subdirectories.</p>
<p><b>git</b> <b>grep</b> <b>-e</b> '#define' <b>--and</b> <b>\</b>( <b>-e</b> <b>MAX_PATH</b> <b>-e</b> <b>PATH_MAX</b> <b>\</b>)</p>
<p>Looks for a line that has #define and either <b>MAX_PATH</b> or <b>PATH_MAX</b>.</p>
<p><b>git</b> <b>grep</b> <b>--all-match</b> <b>-e</b> <b>NODE</b> <b>-e</b> <b>Unexpected</b></p>
<p>Looks for a line that has <b>NODE</b> or <b>Unexpected</b> in files that have lines that match both.</p>
<p><b>git</b> <b>grep</b> <b>solution</b> <b>--</b> <b>:^Documentation</b></p>
<p>Looks for <b>solution</b>, excluding files in <b>Documentation</b>.</p> <h2>NOTES ON THREADS</h2>
<p>The <b>--threads</b> option (and the <b>grep.threads</b> configuration) will be ignored when <b>--open-files-in-pager</b> is used, forcing a single-threaded execution.</p>
<p>When grepping the object store (with <b>--cached</b> or giving tree objects), running with multiple threads might perform slower than single-threaded if <b>--textconv</b> is given and there are too many text conversions. Thus, if low performance is experienced in this case, it might be desirable to use <b>--threads=1</b>.</p> <h2>CONFIGURATION</h2>
<p>Everything below this line in this section is selectively included from the <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) documentation. The content is the same as what’s found there:</p>
<p><b>grep.lineNumber</b></p>
<p>If set to <b>true</b>, enable <b>-n</b> option by default.</p>
<p><b>grep.column</b></p>
<p>If set to <b>true</b>, enable the <b>--column</b> option by default.</p>
<p><b>grep.patternType</b></p>
<p>Set the default matching behavior. Using a value of <b>basic</b>, <b>extended</b>, <b>fixed</b>, or <b>perl</b> will enable the <b>--basic-regexp</b>, <b>--extended-regexp</b>, <b>--fixed-strings</b>, or <b>--perl-regexp</b> option accordingly, while the value <b>default</b> will use the <b>grep.extendedRegexp</b> option to choose between <b>basic</b> and <b>extended</b>.</p>
<p><b>grep.extendedRegexp</b></p>
<p>If set to <b>true</b>, enable <b>--extended-regexp</b> option by default. This option is ignored when the <b>grep.patternType</b> option is set to a value other than <b>default</b>.</p>
<p><b>grep.threads</b></p>
<p>Number of grep worker threads to use. If unset (or set to 0), Git will use as many threads as the number of logical cores available.</p>
<p><b>grep.fullName</b></p>
<p>If set to <b>true</b>, enable <b>--full-name</b> option by default.</p>
<p><b>grep.fallbackToNoIndex</b></p>
<p>If set to <b>true</b>, fall back to <b>git</b> <b>grep</b> <b>--no-index</b> if <b>git</b> <b>grep</b> is executed outside of a git repository. Defaults to <b>false</b>.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>

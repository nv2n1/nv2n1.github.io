---
title: "fish-for-bash-users(1)"
name: "fish-for-bash-users"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fish-for-bash-users/"
description: "This is to give you a quick overview if you come from bash (or to a lesser extent other shells like zsh or ksh) and want to know how fish differs. fish is intentionally not POSIX-compatible and as such some of the things you are used to work differently."
---

<p>This is to give you a quick overview if you come from bash (or to a lesser extent other shells like zsh or ksh) and want to know how fish differs. fish is intentionally not POSIX-compatible and as such some of the things you are used to work differently.</p>
<p>Many things are similar - they both fundamentally expand commandlines to execute commands, have pipes, redirections, variables, globs, use command output in various ways. This document is there to quickly show you the differences.</p> <h2>COMMAND SUBSTITUTIONS</h2>
<p>fish spells command substitutions as <b>$(command)</b> or <b>(command)</b>, but not <b>`command`</b>.</p>
<p>In addition, it only splits them on newlines instead of $IFS. If you want to split on something else, use string split, string split0 or string collect. If those are used as the last command in a command substitution the splits they create are carried over. So:</p> 
<pre>for i in (find . -print0 | string split0)
</pre>
<p>will correctly handle all possible filenames.</p> <h2>VARIABLES</h2>
<p>fish sets and erases variables with set instead of <b>VAR=VAL</b> and a variety of separate builtins like <b>declare</b> and <b>unset</b> and <b>export</b>. <b>set</b> takes options to determine the scope and exportedness of a variable:</p> 
<pre># Define $PAGER *g*lobal and e*x*ported,
# so this is like ``export PAGER=less``
set -gx PAGER less
# Define $alocalvariable only locally,
# like ``local alocalvariable=foo``
set -l alocalvariable foo
</pre>
<p>or to erase variables:</p> 
<pre>set -e PAGER
</pre>
<p><b>VAR=VAL</b> statements are available as environment overrides:</p> 
<pre>PAGER=cat git log
</pre>
<p>fish does not perform word splitting. Once a variable has been set to a value, that value stays as it is, so double-quoting variable expansions isn't the necessity it is in bash. [1]</p>
<p>For instance, here's bash</p> 
<pre>&gt; foo=&quot;bar baz&quot;
&gt; printf '&quot;%s&quot;\n' $foo
# will print two lines, because we didn't double-quote
# this is word splitting
&quot;bar&quot;
&quot;baz&quot;
</pre>
<p>And here is fish:</p> 
<pre>&gt; set foo &quot;bar baz&quot;
&gt; printf '&quot;%s&quot;\n' $foo
# foo was set as one element,
# so it will be passed as one element, so this is one line
&quot;bar baz&quot;
</pre>
<p>All variables are &quot;arrays&quot; (we use the term &quot;lists&quot;), and expanding a variable expands to all its elements, with each element as its own argument (like bash's <b>&quot;${var[@]}&quot;</b>:</p> 
<pre>&gt; set var &quot;foo bar&quot; banana
&gt; printf %s\n $var
foo bar
banana
</pre>
<p>Specific elements of a list can be selected:</p> 
<pre>echo $list[5..7]
</pre>
<p>The arguments to <b>set</b> are ordinary, so you can also set a variable to the output of a command:</p> 
<pre># Set lines to all the lines in file, one element per line
set lines (cat file)
</pre>
<p>or a mixture of literal values and output:</p> 
<pre>&gt; set numbers 1 2 3 (seq 5 8) 9
&gt; printf '%s\n' $numbers
1
2
3
5
6
7
8
9
</pre>
<p>A <b>=</b> is unnecessary and unhelpful with <b>set</b> - <b>set foo = bar</b> will set the variable &quot;foo&quot; to two values: &quot;=&quot; and &quot;bar&quot;. <b>set foo=bar</b> will print an error.</p>
<p>See Shell variables for more.</p>
<dl> 
<dt>[1]</dt> 
<dd>zsh also does not perform word splitting by default (the SH_WORD_SPLIT option controls this)</dd>
</dl> <h2>VARIABLE DEFAULTS (${MY_VARIABLE:-&quot;DEFAULT VALUE&quot;})</h2>
<p>fish doesn't have <b>${my_variable:-fallback}</b> for providing default values to unset variables. Instead, you can set default values by checking whether the variable has been set yet:</p> 
<pre># Ensure XDG_CONFIG_HOME is set or use a default value
set -q XDG_CONFIG_HOME || set XDG_CONFIG_HOME $HOME/.config
# now use XDG_CONFIG_HOME as normal
</pre>
<h2>WILDCARDS (GLOBS)</h2>
<p>fish only supports the <b>*</b> and <b>**</b> glob (and the deprecated <b>?</b> glob) as syntax. If a glob doesn't match it fails the command (like with bash's <b>failglob</b>) unless the command is <b>for</b>, <b>set</b> or <b>count</b> or the glob is used with an environment override (<b>VAR=* command</b>), in which case it expands to nothing (like with bash's <b>nullglob</b> option).</p>
<p>Globbing doesn't happen on expanded variables, so:</p> 
<pre>set foo &quot;*&quot;
echo $foo
</pre>
<p>will not match any files.</p>
<p>There are no options to control globbing so it always behaves like that.</p>
<p>The <b>**</b> glob will match in subdirectories as well. In other shells this often needs to be turned on with an option, like <b>setopt globstar</b> in bash.</p>
<p>Unlike bash, fish will also follow symlinks, and will sort the results in a natural sort, with included numbers compared as numbers. That means it will sort e.g. music tracks correctly even if they have numbers like <b>1</b> instead of <b>01</b>.</p>
<p>See Wildcards for more.</p> <h2>QUOTING</h2>
<p>fish has two quoting styles: <b>&quot;&quot;</b> and <b>''</b>. Variables are expanded in double-quotes, nothing is expanded in single-quotes.</p>
<p>There is no <b>$''</b>, instead the sequences that would transform are transformed <i>when unquoted</i>:</p> 
<pre>&gt; echo a\nb
a
b
</pre>
<p>See Quotes for more.</p> <h2>STRING MANIPULATION</h2>
<p>fish does not have <b>${foo%bar}</b>, <b>${foo#bar}</b> and <b>${foo/bar/baz}</b>. Instead string manipulation is done by the string builtin.</p>
<p>For example, to replace &quot;bar&quot; with &quot;baz&quot;:</p> 
<pre>&gt; string replace bar baz &quot;bar luhrmann&quot;
baz luhrmann
</pre>
<p>It can also split strings:</p> 
<pre>&gt; string split &quot;,&quot; &quot;foo,bar&quot;
foo
bar
</pre>
<p>Match regular expressions as a replacement for <b>grep</b>:</p> 
<pre>&gt; echo bababa | string match -r 'aba$'
aba
</pre>
<p>Pad strings to a given width, with arbitrary characters:</p> 
<pre>&gt; string pad -c x -w 20 &quot;foo&quot;
xxxxxxxxxxxxxxxxxfoo
</pre>
<p>Make strings lower/uppercase:</p> 
<pre>&gt; string lower Foo
foo
&gt; string upper Foo
FOO
</pre>
<p>repeat strings, trim strings, escape strings or print a string's length or width (in terminal cells).</p> <h2>SPECIAL VARIABLES</h2>
<p>Some bash variables and their closest fish equivalent:</p> <ul> <li><b>$*</b>, <b>$@</b>, <b>$1</b> and so on: <b>$argv</b></li> <li><b>$?</b>: <b>$status</b></li> <li><b>$$</b>: <b>$fish_pid</b></li> <li><b>$#</b>: No variable, instead use <b>count $argv</b></li> <li><b>$!</b>: <b>$last_pid</b></li> <li><b>$0</b>: <b>status filename</b></li> <li><b>$-</b>: Mostly <b>status is-interactive</b> and <b>status is-login</b></li>
</ul><h2>PROCESS SUBSTITUTION</h2>
<p>Instead of <b>&lt;(command)</b> fish uses <b>(command | psub)</b>. There is no equivalent to <b>&gt;(command)</b>.</p>
<p>Note that both of these are bashisms, and most things can easily be expressed without. E.g. instead of:</p> 
<pre>source (command | psub)
</pre>
<p>Use:</p> 
<pre>command | source
</pre>
<p>as fish's source can read from stdin.</p> <h2>HEREDOCS</h2>
<p>fish does not have <b>&lt;&lt;EOF</b> &quot;heredocs&quot;. Instead of</p> 
<pre>cat &lt;&lt;EOF
some string
some more string
EOF
</pre>
<p>use:</p> 
<pre>printf %s\n &quot;some string&quot; &quot;some more string&quot;
</pre>
<p>or:</p> 
<pre>echo &quot;some string
some more string&quot;
# or if you want the quotes on separate lines:
echo &quot;\
some string
some more string\
&quot;
</pre>
<p>Quotes are followed across newlines.</p>
<p>What &quot;heredocs&quot; do is:</p> <dl> 
<dt>1.</dt> 
<dd>Read/interpret the string, with special rules, up to the terminator. [2]</dd> 
<dt>2.</dt> 
<dd>Write the resulting string to a temporary file.</dd> 
<dt>3.</dt> 
<dd>Start the command the heredoc is attached to with that file as stdin.</dd>
</dl><p>This means it is essentially the same as just reading from a pipe, so:</p> 
<pre>echo &quot;foo&quot; | cat
</pre>
<p>is mostly the same as</p> 
<pre>cat &lt;&lt;EOF
foo
EOF
</pre>
<p>Like with heredocs, the command has to be prepared to read from stdin. Sometimes this requires special options to be used, often giving a filename of <b>-</b> turns it on.</p>
<p>For example:</p> 
<pre>echo &quot;xterm
rxvt-unicode&quot; | pacman --remove -
# is the same as (the `-` makes pacman read arguments from stdin)
pacman --remove xterm rxvt-unicode
</pre>
<p>and could be written in other shells as</p> 
<pre># This &quot;-&quot; is still necessary - the heredoc is *also* passed over stdin!
pacman --remove - &lt;&lt; EOF
xterm
rxvt-unicode
EOF
</pre>
<p>So heredocs really are minor syntactical sugar that introduces a lot of special rules, which is why fish doesn't have them. Pipes are a core concept, and are simpler and compose nicer.</p>
<p>You can also pipe multiple things to a command, like so:</p> 
<pre>{ cat packages1; echo fish; } | pacman --sync -
</pre>
<dl> 
<dt>[2]</dt> 
<dd>For example, the &quot;EOF&quot; is just a convention, the terminator can be an arbitrary string, something like &quot;THISISTHEEND&quot; also works. And using <b>&lt;&lt;-</b> trims leading <i>tab</i> characters (but not other whitespace), so you can indent the lines, but only with tabs. Substitutions (variables, commands) are done on the heredoc by default, but not if the terminator is quoted: <b>cat &lt;&lt; &quot;EOF&quot;</b>.</dd>
</dl> <h2>TEST (TEST, [, [[)</h2>
<p>fish has a POSIX-compatible <b>test</b> or <b>[</b> builtin. There is no <b>[[</b> and <b>test</b> does not accept <b>==</b> as a synonym for <b>=</b>. It can compare floating point numbers, however.</p>
<p><b>set -q</b> can be used to determine if a variable exists or has a certain number of elements (<b>set -q foo[2]</b>).</p> <h2>ARITHMETIC EXPANSION</h2>
<p>fish does not have <b>$((i+1))</b> arithmetic expansion, computation is handled by math:</p> 
<pre>math $i + 1
</pre>
<p>Unlike bash's arithmetic, it can handle floating point numbers:</p> 
<pre>&gt; math 5 / 2
2.5
</pre>
<p>And also has some functions, like for trigonometry:</p> 
<pre>&gt; math cos 2 x pi
1
</pre>
<p>You can pass arguments to <b>math</b> separately like above or in quotes. Because fish uses <b>()</b> parentheses for command substitutions, quoting is needed if you want to use them in your expression:</p> 
<pre>&gt; math '(5 + 2) * 4'
</pre>
<p>Both <b>*</b> and <b>x</b> are valid ways to spell multiplication, but <b>*</b> needs to be quoted because it looks like a glob.</p> <h2>PROMPTS</h2>
<p>fish does not use the <b>$PS1</b>, <b>$PS2</b> and so on variables. Instead the prompt is the output of the fish_prompt function, plus the fish_mode_prompt function if vi mode is enabled. The output of the fish_right_prompt function is used for the right-sided prompt.</p>
<p>As an example, here's a relatively simple bash prompt:</p> 
<pre># &lt;$HOSTNAME&gt; &lt;$PWD in blue&gt; &lt;Prompt Sign in Yellow&gt; &lt;Rest in default light white&gt;
PS1='\h\[\e[1;34m\]\w\[\e[m\] \[\e[1;32m\]\$\[\e[m\] '
</pre>
<p>and a rough fish equivalent:</p> 
<pre>function fish_prompt
    set -l prompt_symbol '$'
    fish_is_root_user; and set prompt_symbol '#'
    echo -s (prompt_hostname) \
    (set_color blue) (prompt_pwd) \
    (set_color yellow) $prompt_symbol (set_color --reset)
end
</pre>
<p>This shows a few differences:</p> <ul> <li>fish provides set_color to color text. It can use the 16 named colors and also RGB sequences (so you could also use <b>set_color 5555FF</b>)</li> <li>Instead of introducing specific escapes like <b>\h</b> for the hostname, the prompt is a function. To achieve the effect of <b>\h</b>, fish provides helper functions like prompt_hostname, which prints a shortened version of the hostname.</li> <li>fish offers other helper functions for adding things to the prompt, like fish_vcs_prompt for adding a display for common version control systems (git, mercurial, svn), and prompt_pwd for showing a shortened <b>$PWD</b> (the user's home directory becomes <b>~</b> and any path component is shortened).</li>
</ul><p>The default prompt is reasonably full-featured and its code can be read via <b>type fish_prompt</b>.</p>
<p>fish does not have <b>$PS2</b> for continuation lines, instead it leaves the lines indented to show that the commandline isn't complete yet.</p> <h2>BLOCKS AND LOOPS</h2>
<p>fish's blocking constructs look a little different. They all start with a word, end in <b>end</b> and don't have a second starting word:</p> 
<pre>for i in 1 2 3; do
   echo $i
done
# becomes
for i in 1 2 3
   echo $i
end
while true; do
   echo Weeee
done
# becomes
while true
   echo Weeeeeee
end
{
   echo Hello
}
# becomes
begin
   echo Hello
end
if true; then
   echo Yes I am true
else
   echo &quot;How is true not true?&quot;
fi
# becomes
if true
   echo Yes I am true
else
   echo &quot;How is true not true?&quot;
end
foo() {
   echo foo
}
# becomes
function foo
    echo foo
end
# (bash allows the word &quot;function&quot;,
#  but this is an extension)
</pre>
<p>fish does not have an <b>until</b>. Use <b>while not</b> or <b>while !</b>.</p> <h2>SUBSHELLS</h2>
<p>Bash has a feature called &quot;subshells&quot;, where it will start another shell process for certain things. That shell will then be independent and e.g. any changes it makes to variables won't be visible in the main shell.</p>
<p>This includes things like:</p> 
<pre># A list of commands in `()` parentheses
(foo; bar) | baz
# Both sides of a pipe
foo | while read -r bar; do
    # This will not be visible outside of the loop.
    VAR=VAL
    # This background process will not be, either
    baz &amp;
done
</pre>
<p>fish does not currently have subshells. You will have to find a different solution. The isolation can usually be achieved by scoping variables (with <b>set -l</b>), but if you really do need to run your code in a new shell environment you can use <b>fish -c 'your code here'</b> to do so explicitly.</p>
<p><b>()</b> subshells are often confused with <b>{}</b> grouping, which does <i>not</i> use a subshell. When you just need to group, you can use <b>begin; end</b> in fish:</p> 
<pre>(foo; bar) | baz
# when it should really have been:
{ foo; bar; } | baz
# becomes
begin; foo; bar; end | baz
</pre>
<p>The pipe will be run in the same process, so <b>while read</b> loops can set variables outside:</p> 
<pre>foo | while read bar
    set -g VAR VAL
    baz &amp;
end
echo $VAR # will print VAL
jobs # will show &quot;baz&quot;
</pre>
<p>Subshells are also frequently confused with command substitutions, which bash writes as <b>`command`</b> or <b>$(command)</b> and fish writes as <b>$(command)</b> or <b>(command)</b>. Bash also <i>uses</i> subshells to implement them.</p> <h2>BUILTINS AND OTHER COMMANDS</h2>
<p>By now it has become apparent that fish puts much more of a focus on its builtins and external commands rather than its syntax. So here are some helpful builtins and their rough equivalent in bash:</p> <ul> <li>string - this replaces most of the string transformation (<b>${i%foo}</b> et al) and can also be used instead of <b>grep</b> and <b>sed</b> and such.</li> <li>math - this replaces <b>$((i + 1))</b> arithmetic and can also do floats and some simple functions (sine and friends).</li> <li>argparse - this can handle a script's option parsing, for which bash would probably use <b>getopt</b> (zsh provides <b>zparseopts</b>).</li> <li>count can be used to count things and therefore replaces <b>$#</b> and can be used instead of <b>wc</b>.</li> <li>status provides information about the shell status, e.g. if it's interactive or what the current linenumber is. This replaces <b>$-</b> and <b>$BASH_LINENO</b> and other variables.</li> <li><b><a href="/docs/linux/man/1-seq/">seq</a>(1)</b> can be used as a replacement for <b>{1..10}</b> range expansion. If your OS doesn't ship a <b>seq</b> fish includes a replacement function.</li>
</ul><h2>OTHER FACILITIES</h2>
<p>Bash has <b>set -x</b> or <b>set -o xtrace</b> to print all commands that are being executed. In fish, this would be enabled by setting <b>fish_trace</b>.</p>
<p>Or, if your intention is to <i>profile</i> how long each line of a script takes, you can use <b>fish --profile</b> - see the page for the fish command.</p> <h2>Author</h2>
<p>fish-shell developers</p> <h2>Copyright</h2>
<p>fish-shell developers</p>

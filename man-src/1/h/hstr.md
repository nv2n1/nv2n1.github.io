---

title: "hstr(1)"
name: "hstr"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hstr/"
description: "hstr – easily view, navigate, sort and use your command history with shell history suggest box."
---

<p><b>hstr</b> - easily view, navigate, sort and use your command history with shell history suggest box.</p> <h2>SYNOPSIS</h2>
<pre><code>hstr [option] [arg1] [arg2]...</code></pre><h2>DESCRIPTION</h2>
<p><b>hstr</b> uses shell history to provide suggest box like functionality for commands used in the past. By default it parses .bash-history file that is filtered as you type a command substring. Commands are not just filtered, but also ordered by a ranking algorithm that considers number of occurrences, length and timestamp. Favorite and frequently used commands can be bookmarked. In addition <b>hstr</b> allows removal of commands from history - for instance with a typo or with a sensitive content.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h --help</b></dt> 
<dd>Show help</dd> 
<dt><b>-n --non-interactive</b></dt> 
<dd>Print filtered history on standard output and exit</dd> 
<dt><b>-k --kill-last-command</b></dt> 
<dd>Delete the last command from history and exit</dd> 
<dt><b>-i --insert-in-terminal=[command]</b></dt> 
<dd>Insert custom command to terminal prompt and exit</dd> 
<dt><b>-f --favorites</b></dt> 
<dd>Show favorites view immediately</dd> 
<dt><b>-s --show-configuration</b></dt> 
<dd>Show configuration to be added to the config file of the shell (~/.bashrc or ~/.zshrc)</dd> 
<dt><b>-B --show-bash-configuration</b></dt> 
<dd>Show Bash configuration to be added to ~/.bashrc</dd> 
<dt><b>-Z --show-zsh-configuration</b></dt> 
<dd>Show Zsh configuration to be added to ~/.zshrc</dd> 
<dt><b>-b --show-blacklist</b></dt> 
<dd>Show blacklist of commands to be filtered out before history processing</dd> 
<dt><b>-V --version</b></dt> 
<dd>Show version information</dd>
</dl> <h2>KEYS</h2>
<dl> 
<dt><b>pattern</b></dt> 
<dd>Type to filter shell history.</dd> 
<dt><b>Ctrl-e</b></dt> 
<dd>Toggle regular expression and substring search.</dd> 
<dt><b>Ctrl-t</b></dt> 
<dd>Toggle case sensitive search.</dd> 
<dt><b>Ctrl-/</b>, <b>Ctrl-7</b></dt> 
<dd>Rotate view of history as provided by bash, ranked history ordered by the number of occurrences/length/timestamp and favorites.</dd> 
<dt><b>Ctrl-f</b></dt> 
<dd>Add currently selected command to favorites.</dd> 
<dt><b>Ctrl-l</b></dt> 
<dd>Toggle search pattern case.</dd> 
<dt><b>Ctrl-r</b>, <b>UP</b> arrow, <b>DOWN</b> arrow, <b>Ctrl-n</b>, <b>Ctrl-p</b>, <b>Ctrl-j</b>, <b>Ctrl-k</b></dt> 
<dd>Navigate in the history list.</dd> 
<dt><b>TAB</b>, <b>RIGHT</b> arrow</dt> 
<dd>Choose currently selected item for completion and let user to edit it on the command prompt.</dd> 
<dt><b>LEFT</b> arrow</dt> 
<dd>Choose currently selected item for completion and let user to edit it in editor (fix command).</dd> 
<dt><b>ENTER</b></dt> 
<dd>Choose currently selected item for completion and execute it.</dd> 
<dt><b>DEL</b></dt> 
<dd>Remove currently selected item from the shell history.</dd> 
<dt><b>BACKSPACE</b>, <b>Ctrl-h</b></dt> 
<dd>Delete last pattern character.</dd> 
<dt><b>Ctrl-u</b>, <b>Ctrl-w</b></dt> 
<dd>Delete pattern and search again.</dd> 
<dt><b>Ctrl-x</b></dt> 
<dd>Write changes to shell history and exit.</dd> 
<dt><b>Ctrl-g</b></dt> 
<dd>Exit with empty prompt.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>hstr</b> defines the following environment variables:</p>
<dl> 
<dt><b>HSTR_CONFIG</b></dt> 
<dd>Configuration options: <p><i>hicolor</i> <br/> Get more colors with this option (default is monochromatic).</p> <p><i>monochromatic</i> <br/> Ensure black and white view.</p> <p><i>prompt-bottom</i> <br/> Show prompt at the bottom of the screen (default is prompt at the top).</p> <p><i>help-on-opposite-side</i> <br/> Show help label on the opposite site (default is next to the prompt).</p> <p><i>hide-basic-help</i> <br/> Hide the basic help label.</p> <p><i>hide-help</i> <br/> Hide basic and history help labels. Implicitly sets hide-basic-help.</p> <p><i>no-confirm</i> <br/> Do not ask for confirmation on a history entry delete (default is with confirmation).</p> <p><i>regexp-matching</i> <br/> Filter command history using regular expressions.</p> <p><i>substring-matching</i> <br/> Filter command history using substring.</p> <p><i>keywords-matching</i> <br/> Filter command history using keywords - item matches if contains all keywords in pattern in any order (keywords match is default).</p> <p><i>case-sensitive</i> <br/> Make history filtering case sensitive (it's case insensitive by default).</p> <p><i>raw-history-view</i> <br/> Show normal history as a default view (metric-based view is shown otherwise).</p> <p><i>favorites-view</i> <br/> Show favorites as a default view (metric-based view is shown otherwise).</p> <p><i>static-favorites</i> <br/> Do not put recently used favorite to the head of favorites (favorites are reordered by default).</p> <p><i>skip-favorites-comments</i> <br/> Skip comments (lines beginning with #) when loading ~/.hstr_favorites (all lines are loaded by default).</p> <p><i>duplicates</i> <br/> Show duplicates in rawhistory (duplicates are discarded by default).</p> <p><i>verbose-kill</i> <br/> Print the last command command deleted from history (nothing is printed by default).</p> <p><i>blacklist</i> <br/> Load list of commands to skip when processing history from ~/.hstr_blacklist (built-in blacklist used otherwise).</p> <p><i>keep-page</i> <br/> Don't clear page with command selection on exit (page is cleared by default).</p> <p><i>big-keys-skip</i> <br/> Skip big history entries i.e. very long lines (default).</p> <p><i>big-keys-floor</i> <br/> Use different sorting slot for big keys when building metrics-based view (big keys are skipped by default).</p> <p><i>big-keys-exit</i> <br/> Exit (fail) on presence of a big key in history (big keys are skipped by default).</p> <p><i>warning</i> <br/> Show warning.</p> <p><i>debug</i> <br/> Show debug information.</p> <p>Example: <br/> <b>export HSTR_CONFIG=hicolor,regexp-matching,raw-history-view</b></p>  </dd> 
<dt><b>HSTR_PROMPT</b></dt> 
<dd>Change prompt string which is <b>user@host$</b> by default. <p>Example: <br/> <b>export HSTR_PROMPT=&quot;$ &quot;</b></p>  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>~/.hstr_favorites</b></dt> 
<dd>Bookmarked favorite commands.</dd> 
<dt><b>~/.hstr_blacklist</b></dt> 
<dd>Commands to be hidden.  </dd>
</dl> <h2>BASH CONFIGURATION</h2>
<p>Add the following lines to ~/bashrc if TIOCSTI is not supported by your OS:</p>
<pre>alias hh=hstr                    # hh to be alias for hstr
export HSTR_CONFIG=hicolor       # get more colors
shopt -s histappend              # append new history items to .bash_history
export HISTCONTROL=ignorespace   # leading space hides commands from history
export HISTFILESIZE=10000        # increase history file size (default is 500)
export HISTSIZE=${HISTFILESIZE}  # increase history size (default is 500)
# ensure synchronization between bash memory and history file
export PROMPT_COMMAND=&quot;history -a; history -n; ${PROMPT_COMMAND}&quot;
function hstrnotiocsti {
    { HSTR_OUT=&quot;$( { &lt;/dev/tty hstr ${READLINE_LINE}; } 2&gt;&amp;1 1&gt;&amp;3 3&gt;&amp;- )&quot;; } 3&gt;&amp;1;
    READLINE_LINE=&quot;$(hstr ${READLINE_LINE})&quot;
    READLINE_POINT=${#READLINE_LINE}
}
# if this is interactive shell, then bind hstr to Ctrl-r (for Vi mode check doc)
if [[ $- =~ .*i.* ]]; then bind -x '&quot;\C-r&quot;: &quot;hstrnotiocsti&quot;'; fi
export HSTR_TIOCSTI=n

</pre>
<p>Optionally add the following lines to ~/.bashrc if TIOCSTI is supported by your OS:</p>
<pre>alias hh=hstr                    # make hh alias of hstr
export HSTR_CONFIG=hicolor       # get more colors
shopt -s histappend              # append new history items to .bash_history
export HISTCONTROL=ignorespace   # leading space hides commands from history
export HISTFILESIZE=10000        # increase history file size (default is 500)
export HISTSIZE=${HISTFILESIZE}  # increase history size (default is 500)
# ensure synchronization between bash memory and history file
export PROMPT_COMMAND=&quot;history -a; history -n; ${PROMPT_COMMAND}&quot;
# if this is interactive shell, then bind hstr to Ctrl-r (for Vi mode check doc)
if [[ $- =~ .*i.* ]]; then bind '&quot;\C-r&quot;: &quot;\C-a hstr -- \C-j&quot;'; fi

</pre> <h2>ZSH CONFIGURATION</h2>
<p>Add the following lines to ~/zshrc if TIOCSTI is not supported by your OS:</p>
<pre>alias hh=hstr                    # hh to be alias for hstr
setopt histignorespace           # skip cmds w/ leading space from history
export HSTR_CONFIG=hicolor       # get more colors
hstr_no_tiocsti() {
    zle -I
    { HSTR_OUT=&quot;$( { &lt;/dev/tty hstr ${BUFFER}; } 2&gt;&amp;1 1&gt;&amp;3 3&gt;&amp;- )&quot;; } 3&gt;&amp;1;
    BUFFER=&quot;${HSTR_OUT}&quot;
    CURSOR=${#BUFFER}
    zle redisplay
}
zle -N hstr_no_tiocsti
bindkey '\C-r' hstr_no_tiocsti
export HSTR_TIOCSTI=n

</pre>
<p>Optionally add the following lines to ~/.zshrc if TIOCSTI is supported by your OS:</p>
<pre>export HSTR_CONFIG=hicolor            # get more colors
setopt histignorespace                # skip cmds w/ leading space from history
bindkey -s &quot;\C-r&quot; &quot;\C-a hstr -- \C-j&quot; # bind hstr to Ctrl-r (for Vi mode check doc)

</pre> <h2>EXAMPLES</h2>
<dl> 
<dt><b>hstr git</b></dt> 
<dd>Start <b>hstr</b> and show only history items containing 'git'.</dd> 
<dt><b>hstr cpp add git</b></dt> 
<dd>Start <b>hstr</b> and show only history items containing 'cpp', 'add' and 'git'.</dd> 
<dt><b>hstr --non-interactive git</b></dt> 
<dd>Print history items containing 'git' to standard output and exit.</dd> 
<dt><b>hstr --show-configuration &gt;&gt; ~/.bashrc</b></dt> 
<dd>Append default <b>hstr</b> configuration to your Bash profile.</dd> 
<dt><b>hstr --show-configuration &gt;&gt; ~/.zhrc</b></dt> 
<dd>Append default <b>hstr</b> configuration to your Zsh profile.</dd> 
<dt><b>hstr --show-blacklist</b></dt> 
<dd>Show blacklist configured for history processing.</dd> 
<dt><b>hstr --insert-in-terminal=&quot;git add . &amp;&amp; git diff --cached&quot;</b></dt> 
<dd>Insert command in terminal prompt and exit.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Martin Dvorak &lt;martin.dvorak@mindforger.com&gt;</p> <h2>BUGS</h2>
<p>Report bugs to https://github.com/dvorka/hstr/issues</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-history/">history</a></b>(1), <b><a href="/docs/linux/man/1-bash/">bash</a></b>(1), <b><a href="/docs/linux/man/1-zsh/">zsh</a></b>(1)</p>

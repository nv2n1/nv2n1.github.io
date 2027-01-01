---

title: "fasd(1)"
name: "fasd"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fasd/"
description: "fasd – quick access to files and directories"
---

<p>fasd – quick access to files and directories</p> <h2>SYNOPSIS</h2>
<p>fasd [options] [query ...]</p><p>[f|a|s|d|z] [options] [query ...]</p><p>fasd [-A|-D] [paths ...]</p><h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>-s         list paths with ranks
-l         list paths without ranks
-i         interactive mode
-e &lt;cmd&gt;   set command to execute on the result file
-b &lt;name&gt;  only use &lt;name&gt; backend
-B &lt;name&gt;  add additional backend &lt;name&gt;
-a         match files and directories
-d         match directories only
-f         match files only
-r         match by rank only
-t         match by recent access only
-R         reverse listing order
-h         show a brief help message
-[0-9]     select the nth entry
    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p>Fasd keeps track of files and directories you access in your shell and gives you quick access to them. You can use fasd to reference files or directories by just a few key identifying characters. You can use fasd to boost your command line productivity by defining your own aliases to launch programs on files or directories. Fasd, by default, provides some basic aliases, including a shell function &quot;z&quot; that resembles the functionality of &quot;z&quot; and &quot;autojump.&quot;</p>
<p>The name &quot;fasd&quot; comes from the default suggested aliases f(files), a(files/directories), s(show/search/select), d(directories).</p>
<p>Fasd ranks files and directories by &quot;frecency,&quot; that is, by both &quot;frequency&quot; and &quot;recency.&quot; The term &quot;frecency&quot; was first coined by Mozilla and used in Firefox.</p> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>z bundle
f -e vim nginx conf
f -i rc$
vi `f nginx conf`
cp update.html `d www`
open `sf pdf`
    </pre> </dd>
</dl> <h2>SHELL INITIALIZATION</h2>
<p>To get fasd working in a shell, some initialization code must be run. Put lines below in your POSIX compatible shell rc.</p>
<dl> 
 
<dd> <pre>eval &quot;$(fasd --init auto)&quot;
    </pre> </dd>
</dl>
<p>This will setup a command hook that executes on every command and advanced tab completion for zsh and bash.</p>
<p>If you want more control over what gets into your shell environment, you can pass customized set of arguments to fasd --init.</p>
<dl> 
 
<dd> <pre>zsh-hook             # define _fasd_preexec and add it to zsh preexec array
zsh-ccomp            # zsh command mode completion definitions
zsh-ccomp-install    # setup command mode completion for zsh
zsh-wcomp            # zsh word mode completion definitions
zsh-wcomp-install    # setup word mode completion for zsh
bash-hook            # add hook code to bash $PROMPT_COMMAND
bash-ccomp           # bash command mode completion definitions
bash-ccomp-install   # setup command mode completion for bash
posix-alias          # define aliases that applies to all posix shells
posix-hook           # setup $PS1 hook for shells that's posix compatible
tcsh-alias           # define aliases for tcsh
tcsh-hook            # setup tcsh precmd alias
    </pre> </dd>
</dl>
<p>Example for a minimal zsh setup (no tab completion):</p>
<dl> 
 
<dd> <pre>eval &quot;$(fasd --init posix-alias zsh-hook)&quot;
    </pre> </dd>
</dl>
<p>Note that this method will slightly increase your shell start-up time, since calling binaries has overhead. You can cache fasd init code if you want minimal overhead. Example code for bash (to be put into .bashrc):</p>
<dl> 
 
<dd> <pre>fasd_cache=&quot;$HOME/.fasd-init-bash&quot;
if [ &quot;$(command -v fasd)&quot; -nt &quot;$fasd_cache&quot; -o ! -s &quot;$fasd_cache&quot; ]; then
  fasd --init posix-alias bash-hook bash-ccomp bash-ccomp-install &gt;| &quot;$fasd_cache&quot;
fi
source &quot;$fasd_cache&quot;
unset fasd_cache
    </pre> </dd>
</dl>
<p>Optionally, if you can also source fasd if you want fasd to be a shell function instead of an executable.</p>
<p>You can tweak initialization code. For instance, if you want to use &quot;c&quot; instead of &quot;z&quot; to do directory jumping, you can use the alias below:</p>
<dl> 
 
<dd> <pre>alias c='fasd_cd -d'
# `-d' option present for bash completion
# function fasd_cd is defined in posix-alias
    </pre> </dd>
</dl> <h2>MATCHING</h2>
<p>Fasd has three matching modes: default, case-insensitive, and fuzzy.</p>
<p>For a given set of queries (the set of command-line arguments passed to fasd), a path is a match if and only if:</p>
<dl> 
<dt>1.</dt> 
<dd>Queries match the path in order.</dd> 
<dt>2.</dt> 
<dd>The last query matches the last segment of the path.</dd>
</dl>
<p>If no match is found, fasd will try the same process ignoring case. If still no match is found, fasd will allow extra characters to be placed between query characters for fuzzy matching.</p>
<p>Tips:</p>
<dl> 
<dt>•</dt> 
<dd>If you want your last query not to match the last segment of the path, append `/' as the last query.</dd> 
<dt>•</dt> 
<dd>If you want your last query to match the end of the filename, append `$' to the last query.</dd>
</dl> <h2>COMPATIBILITY</h2>
<p>Fasd's basic functionalities are POSIX compliant, meaning that you should be able to use fasd in all POSIX compliant shells. Your shell need to support command substitution in $PS1 in order for fasd to automatically track your commands and files. This feature is not specified by the POSIX standard, but it's nonetheless present in many POSIX compliant shells. In shells without prompt command or prompt command substitution (tcsh for instance), you can add entries manually with &quot;fasd -A&quot;. You are very welcomed to contribute shell initialization code for not yet supported shells.</p> <h2>TAB COMPLETION</h2>
<p>Fasd offers two completion modes, command mode completion and word mode completion. Command mode completion works in bash and zsh. Word mode completion only works in zsh.</p>
<p>Command mode completion is just like completion for any other commands. It is triggered when you hit tab on a fasd command or its aliases. Under this mode your queries can be separated by a space. Tip: if you find that the completion result overwrites your queries, type an extra space before you hit tab.</p>
<p>Word mode completion can be triggered on <i>any</i> command. Word completion is triggered by any command line argument that starts with &quot;,&quot; (all), &quot;f,&quot; (files), or &quot;d,&quot; (directories), or that ends with &quot;,,&quot; (all), &quot;,,f&quot; (files), or &quot;,,d&quot; (directories). Examples:</p>
<dl> 
 
<dd> <pre>$ vim ,rc,lo&lt;Tab&gt;
$ vim /etc/rc.local
$ mv index.html d,www&lt;Tab&gt;
$ mv index.html /var/www/
<i></i></pre> </dd>
</dl>
<p>There are also three zle widgets: &quot;fasd-complete&quot;, &quot;fasd-complete-f&quot;, &quot;fasd-complete-d&quot;. You can bind them to keybindings you like:</p>
<dl> 
 
<dd> <pre>bindkey '^X^A' fasd-complete    # C-x C-a to do fasd-complete (fils and directories)
bindkey '^X^F' fasd-complete-f  # C-x C-f to do fasd-complete-f (only files)
bindkey '^X^D' fasd-complete-d  # C-x C-d to do fasd-complete-d (only directories)
<i></i></pre> </dd>
</dl> <h2>BACKENDS</h2>
<p>Fasd can take advantage of different sources of recent / frequent files. Most desktop environments (like Gtk) and some editors (like Vim) keep a list of accessed files. Fasd can use them as additional backends if the data can be converted into fasd's native format. As of now, fasd supports Gtk's recently-used.xbel<i> and</i> <i>Vim's viminfo</i> backends. You can define your own backend by declaring a function by that name in your .fasdrc<i>.</i> <i>You set default backend with _FASD_BACKENDS</i> variable in our .fasdrc<i>.</i></p> <h2>TWEAKS</h2>
<p>Upon every execution, fasd will source &quot;/etc/fasdrc&quot; and &quot;$HOME/.fasdrc&quot; if they are present. Below are some variables you can set:</p>
<dl> 
 
<dd> <pre>$_FASD_DATA
Path to the fasd data file, default &quot;$HOME/.fasd&quot;.
$_FASD_BLACKLIST
List of blacklisted strings. Commands matching them will not be processed.
Default is &quot;--help&quot;.
$_FASD_SHIFT
List of all commands that needs to be shifted, defaults to &quot;sudo busybox&quot;.
$_FASD_IGNORE
List of all commands that will be ignored, defaults to &quot;fasd ls echo&quot;.
$_FASD_TRACK_PWD
Fasd defaults to track your &quot;$PWD&quot;. Set this to 0 to disable this behavior.
$_FASD_AWK
Which awk to use. fasd can detect and use a compatible awk.
$_FASD_SINK
File to log all STDERR to, defaults to &quot;/dev/null&quot;.
$_FASD_MAX
Max total score / weight, defaults to 2000.
$_FASD_SHELL
Which shell to execute. Some shells will run faster than others. fasd
runs faster with dash and ksh variants.
$_FASD_BACKENDS
Default backends.
$_FASD_RO
If set to any non-empty string, fasd will not add or delete entries from
database. You can set and export this variable from command line.
$_FASD_FUZZY
Level of &quot;fuzziness&quot; when doing fuzzy matching. More precisely, the number of
characters that can be skipped to generate a match. Set to empty or 0 to
disable fuzzy matching. Default value is 2.
$_FASD_VIMINFO
Path to .viminfo file for viminfo backend, defaults to &quot;$HOME/.viminfo&quot;
$_FASD_RECENTLY_USED_XBEL
Path to XDG recently-used.xbel file for recently-used backend, defaults to
&quot;$HOME/.local/share/recently-used.xbel&quot;
<i></i></pre> </dd>
</dl> <h2>DEBUGGING</h2>
<p>Fasd is hosted on GitHub: https://github.com/clvv/fasd</p>
<p>If fasd does not work as expected, please file a bug report on GitHub describing the unexpected behavior along with your OS version, shell version, awk version, sed version, and a log file.</p>
<p>You can set _FASD_SINK<i> in your .fasdrc</i> to obtain a log.</p>
<dl> 
 
<dd> <pre>_FASD_SINK=&quot;$HOME/.fasd.log&quot;
<i></i></pre> </dd>
</dl> <h2>COPYING</h2>
<p>Fasd is originally written based on code from z (https://github.com/rupa/z) by rupa deadwyler under the WTFPL license. Most if not all of the code has been rewritten. Fasd is licensed under the &quot;MIT/X11&quot; license.</p> <h2>AUTHORS</h2>
<p>Wei Dai &lt;x@wei23.net&gt;.</p>

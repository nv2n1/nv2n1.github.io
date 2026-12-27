---
title: "fish-interactive(1)"
name: "fish-interactive"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fish-interactive/"
description: "fish prides itself on being really nice to use interactively. That's down to a few features we'll explain in the next few sections."
---

<p>fish prides itself on being really nice to use interactively. That's down to a few features we'll explain in the next few sections.</p>
<p>fish is used by giving commands in the fish language, see The fish Language for information on that.</p> <h2>HELP</h2>
<p>fish has an extensive help system. Use the help command to obtain help on a specific subject or command. For instance, writing <b>help syntax</b> displays the syntax section of this documentation.</p>
<p>fish also has man pages for its commands, and translates the help pages to man pages. For example, <b>man set</b> will show the documentation for <b>set</b> as a man page.</p>
<p>Help on a specific builtin can also be obtained with the <b>-h</b> parameter. For instance, to obtain help on the fg builtin, either type <b>fg -h</b> or <b>help fg</b>.</p>
<p>The main page can be viewed via <b>help index</b> (or just <b>help</b>) or <b>man fish-doc</b>. The tutorial can be viewed with <b>help tutorial</b> or <b>man fish-tutorial</b>.</p> <h2>AUTOSUGGESTIONS</h2>
<p>fish suggests commands as you type, based on command history, completions, and valid file paths. As you type commands, you will see a suggestion offered after the cursor, in a muted gray color (which can be changed with the <b>fish_color_autosuggestion</b> variable).</p>
<p>To accept the autosuggestion (replacing the command line contents), press <b>right</b> (<b>→</b>) or <b>ctrl</b>-<b>f</b>. To accept the first suggested word, press <b>alt</b>-<b>right</b> (<b>→</b>) or <b>alt</b>-<b>f</b>. If the autosuggestion is not what you want, ignore it: it won't execute unless you accept it.</p>
<p>Autosuggestions are a powerful way to quickly summon frequently entered commands, by typing the first few characters. They are also an efficient technique for navigating through directory hierarchies.</p>
<p>If you don't like autosuggestions, you can disable them by setting <b>$fish_autosuggestion_enabled</b> to 0:</p> 
<pre>set -g fish_autosuggestion_enabled 0
</pre>
<h2>TAB COMPLETION</h2>
<p>Tab completion is a time saving feature of any modern shell. When you type <b>tab</b>, fish tries to guess the rest of the word under the cursor. If it finds exactly one possibility, it inserts it. If it finds more, it inserts the longest unambiguous part and then opens a menu (the &quot;pager&quot;) that you can navigate to find what you're looking for.</p>
<p>The pager can be navigated with the arrow keys, <b>pageup</b> / <b>pagedown</b>, <b>tab</b> or <b>shift</b>-<b>tab</b>. Pressing <b>ctrl</b>-<b>s</b> (the <b>pager-toggle-search</b> binding - <b>/</b> in vi mode) opens up a search menu that you can use to filter the list.</p>
<p>fish provides some general purpose completions, like for commands, variable names, usernames or files.</p>
<p>It also provides a large number of program specific scripted completions. Most of these completions are simple options like the <b>-l</b> option for <b>ls</b>, but a lot are more advanced. For example:</p> <ul> <li><b>man</b> and <b>whatis</b> show the installed manual pages as completions.</li> <li><b>make</b> uses targets in the Makefile in the current directory as completions.</li> <li><b>mount</b> uses mount points specified in fstab as completions.</li> <li><b>apt</b>, <b>rpm</b> and <b>yum</b> show installed or installable packages</li>
</ul><p>You can also write your own completions or install some you got from someone else. For that, see Writing your own completions.</p>
<p>Completion scripts are loaded on demand, like functions are. The difference is the <b>$fish_complete_path</b> list is used instead of <b>$fish_function_path</b>. Typically you can drop new completions in <b>~/.config/fish/completions/&lt;name-of-command&gt;.fish</b> and fish will find them automatically.</p> <h2>SYNTAX HIGHLIGHTING</h2>
<p>fish interprets the command line as it is typed and uses syntax highlighting to provide feedback. The most important feedback is the detection of potential errors. By default, errors are marked red.</p>
<p>Detected errors include:</p> <ul> <li>Non-existing commands.</li> <li>Reading from or appending to a non-existing file.</li> <li>Incorrect use of output redirects</li> <li>Mismatched parenthesis</li>
</ul><p>To customize the syntax highlighting, you can set the environment variables listed in the Variables for changing highlighting colors section.</p>
<p>fish also provides pre-made color themes you can pick with fish_config. Running just <b>fish_config</b> opens a browser interface, or you can use <b>fish_config theme</b> from fish:</p> 
<pre># disable nearly all coloring
fish_config theme choose none
# restore fish's default theme
fish_config theme choose default
</pre>
<p>Or, to see all themes, right in your terminal:</p> 
<pre>fish_config theme show
</pre>
<p>To update the theme of all shell sessions without restarting them, first have those sessions define an event handler by adding the following to your config.fish and restarting them:</p> 
<pre>function apply-my-theme --on-variable=my_theme
    fish_config theme choose $my_theme
end
</pre>
<p>Then, set the corresponding universal variable from any session:</p> 
<pre>&gt; set -U my_theme lava
&gt; set -U my_theme snow-day
</pre>
<h3>Syntax highlighting variables</h3>
<p>The colors used by fish for syntax highlighting can be configured by changing the values of various variables. The value of these variables can be one of the colors accepted by the set_color command. Options accepted by <b>set_color</b> like <b>--foreground=</b>, <b>--background=</b>, <b>--bold</b>, <b>--dim</b>, <b>--italics</b>, <b>--reverse</b>, <b>--strikethrough</b>, <b>--underline</b> and <b>--underline-color=</b> are also accepted.</p>
<p>Example: to make errors highlighted and red, use:</p> 
<pre>set fish_color_error red --bold
</pre>
<p>The following variables are available to change the highlighting colors in fish:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Variable</td> <td>Meaning</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_color_normal 168u</td> <td>default color</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_color_command 168u</td> <td>commands like echo</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_color_builtin 168u</td> <td>builtin commands like cd and set - this falls back on the command color if unset</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_color_function 168u</td> <td>user-defined functions - this falls back on the command color if unset</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_color_keyword 168u</td> <td>keywords like if - this falls back on the command color if unset</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_color_quote 168u</td> <td>quoted text like <b>&quot;abc&quot;</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_color_redirection 168u</td> <td>IO redirections like &gt;/dev/null</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_color_end 168u</td> <td>process separators like <b>;</b> and <b>&amp;</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_color_error 168u</td> <td>syntax errors</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_color_param 168u</td> <td>ordinary command parameters</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_color_valid_path 168u</td> <td>parameters and redirection targets that are filenames (if the file exists)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_color_option 168u</td> <td>options starting with &quot;-&quot;, up to the first &quot;--&quot; parameter</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_color_comment 168u</td> <td>comments like '# important'</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_color_selection 168u</td> <td>selected text in vi visual mode</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_color_operator 168u</td> <td>parameter expansion operators like <b>*</b> and <b>~</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_color_escape 168u</td> <td>character escapes like <b>\n</b> and <b>\x70</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_color_autosuggestion 168u</td> <td>autosuggestions (the proposed rest of a command)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_color_cwd 168u</td> <td>the current working directory in the default prompt</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_color_cwd_root 168u</td> <td>the current working directory in the default prompt for the root user</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_color_user 168u</td> <td>the username in the default prompt</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_color_host 168u</td> <td>the hostname in the default prompt</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_color_host_remote 168u</td> <td>the hostname in the default prompt for remote sessions (like ssh)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_color_status 168u</td> <td>the last command's nonzero exit code in the default prompt</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_color_cancel 168u</td> <td>the '^C' indicator on a canceled command</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_color_search_match 168u</td> <td>history search matches and selected pager items (background only)</td> </tr> <tr> <td style="border-right-style: solid;">0.0 fish_color_history_current 168u</td> <td>the current position in the history for commands like <b>dirh</b> and <b>cdh</b></td> </tr>
</table>
<p>If a variable isn't set or is empty after subtracting any <b>--theme=THEME</b> options, fish usually tries <b>$fish_color_normal</b>, except for:</p> <ul> <li><b>$fish_color_builtin</b> and <b>$fish_color_function</b>, where they try <b>$fish_color_command</b> first.</li> <li><b>$fish_color_keyword</b>, where it tries <b>$fish_color_command</b> first.</li> <li><b>$fish_color_option</b>, where it tries <b>$fish_color_param</b> first.</li> <li>For <b>$fish_color_valid_path</b>, if that doesn't have a color, but only modifiers, it adds those to the color that would otherwise be used, like <b>$fish_color_param</b>. But if valid paths have a color, it uses that and adds in modifiers from the other color.</li>
</ul><h3>Pager color variables</h3>
<p>fish will sometimes present a list of choices in a table, called the pager.</p>
<p>Example: to set the background of each pager row, use:</p> 
<pre>set fish_pager_color_background --background=white
</pre>
<p>To have black text on alternating white and gray backgrounds:</p> 
<pre>set fish_pager_color_prefix black
set fish_pager_color_completion black
set fish_pager_color_description black
set fish_pager_color_background --background=white
set fish_pager_color_secondary_background --background=brwhite
</pre>
<p>Variables affecting the pager colors:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Variable</td> <td>Meaning</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_pager_color_progress 168u</td> <td>the progress bar at the bottom left corner</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_pager_color_background 168u</td> <td>the background color of a line</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_pager_color_prefix 168u</td> <td>the prefix string, i.e. the string that is to be completed</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_pager_color_completion 168u</td> <td>the completion itself, i.e. the proposed rest of the string</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_pager_color_description 168u</td> <td>the completion description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_pager_color_selected_background 168u</td> <td>background of the selected completion</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_pager_color_selected_prefix 168u</td> <td>prefix of the selected completion</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_pager_color_selected_completion 168u</td> <td>suffix of the selected completion</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_pager_color_selected_description 168u</td> <td>description of the selected completion</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_pager_color_secondary_background 168u</td> <td>background of every second unselected completion</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_pager_color_secondary_prefix 168u</td> <td>prefix of every second unselected completion</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0.0 fish_pager_color_secondary_completion 168u</td> <td>suffix of every second unselected completion</td> </tr> <tr> <td style="border-right-style: solid;">0.0 fish_pager_color_secondary_description 168u</td> <td>description of every second unselected completion</td> </tr>
</table>
<p>When the secondary or selected variables aren't set or are empty, the normal variables are used, except for <b>$fish_pager_color_selected_background</b>, where the background of <b>$fish_color_search_match</b> is tried first.</p> <h2>ABBREVIATIONS</h2>
<p>To avoid needless typing, a frequently-run command like <b>git checkout</b> can be abbreviated to <b>gco</b> using the abbr command.</p> 
<pre>abbr -a gco git checkout
</pre>
<p>After entering <b>gco</b> and pressing <b>space</b> or <b>enter</b>, a <b>gco</b> in command position will turn into <b>git checkout</b> in the command line. If you want to use a literal <b>gco</b> sometimes, use <b>ctrl</b>-<b>space</b> [1].</p>
<p>Abbreviations are a lot more powerful than just replacing literal strings. For example you can make going up a number of directories easier with this:</p> 
<pre>function multicd
    echo cd (string repeat -n (math (string length -- $argv[1]) - 1) ../)
end
abbr --add dotdot --regex '^\.\.+$' --function multicd
</pre>
<p>Now, <b>..</b> transforms to <b>cd ../</b>, while <b>...</b> turns into <b>cd ../../</b> and <b>....</b> expands to <b>cd ../../../</b>.</p>
<p>The advantage over aliases is that you can see the actual command before using it, add to it or change it, and the actual command will be stored in history.</p>
<dl> 
<dt>[1]</dt> 
<dd>Any binding that executes the <b>expand-abbr</b> or <b>execute</b> bind function will expand abbreviations. By default <b>ctrl</b>-<b>space</b> is bound to just inserting a space.</dd>
</dl> <h2>PROGRAMMABLE PROMPT</h2>
<p>When it is fish's turn to ask for input (like after it started or the command ended), it will show a prompt. Often this looks something like:</p> 
<pre>you@hostname ~&gt;
</pre>
<p>This prompt is determined by running the fish_prompt and fish_right_prompt functions.</p>
<p>The output of the former is displayed on the left and the latter's output on the right side of the terminal. For vi mode, the output of fish_mode_prompt will be prepended on the left.</p>
<p>If <b>fish_transient_prompt</b> is set to 1, fish will redraw the prompt with a <b>--final-rendering</b> argument before running a commandline, allowing you to change it before pushing it to the scrollback.</p>
<p>fish ships with a few prompts which you can see with fish_config. If you run just <b>fish_config</b> it will open a web interface [2] where you'll be shown the prompts and can pick which one you want. <b>fish_config prompt show</b> will show you the prompts right in your terminal.</p>
<p>For example <b>fish_config prompt choose disco</b> will temporarily select the &quot;disco&quot; prompt. If you like it and decide to keep it, run <b>fish_config prompt save</b>.</p>
<p>You can also change these functions yourself by running <b>funced fish_prompt</b> and <b>funcsave fish_prompt</b> once you are happy with the result (or <b>fish_right_prompt</b> if you want to change that).</p>
<dl> 
<dt>[2]</dt> 
<dd>The web interface runs purely locally on your computer and requires python to be installed.</dd>
</dl> <h2>CONFIGURABLE GREETING</h2>
<p>When it is started interactively, fish tries to run the fish_greeting function. The default fish_greeting prints a simple message. You can change its text by changing the <b>$fish_greeting</b> variable, for instance using a universal variable:</p> 
<pre>set -U fish_greeting
</pre>
<p>or you can set it globally in config.fish:</p> 
<pre>set -g fish_greeting 'Hey, stranger!'
</pre>
<p>or you can script it by changing the function:</p> 
<pre>function fish_greeting
    random choice &quot;Hello!&quot; &quot;Hi&quot; &quot;G'day&quot; &quot;Howdy&quot;
end
</pre>
<p>save this in config.fish or a function file. You can also use funced and funcsave to edit it easily.</p> <h2>PROGRAMMABLE TITLE</h2>
<p>Most terminals allow setting the text displayed in the titlebar of the terminal window. fish does this by running the fish_title function. It is executed before and after a command and the output is used as a titlebar message.</p>
<p>The status current-command builtin will always return the name of the job to be put into the foreground (or <b>fish</b> if control is returning to the shell) when the fish_title function is called. The first argument will contain the most recently executed foreground command as a string.</p>
<p>The default title shows the hostname if connected via ssh, the currently running command (unless it is fish) and the current working directory. All of this is shortened to not make the tab too wide.</p>
<p>Examples:</p>
<p>To show the last command and working directory in the title:</p> 
<pre>function fish_title
    # `prompt_pwd` shortens the title. This helps prevent tabs from becoming very wide.
    echo $argv[1] (prompt_pwd)
    pwd
end
</pre>
<h2>COMMAND LINE EDITOR</h2>
<p>The fish editor features copy and paste, a searchable history and many editor functions that can be bound to special keyboard shortcuts.</p>
<p>Like bash and other shells, fish includes two sets of keyboard shortcuts (or key bindings): one inspired by the Emacs text editor, and one by the vi text editor. The default editing mode is Emacs. You can switch to vi mode by running fish_vi_key_bindings and switch back with fish_default_key_bindings. You can also make your own key bindings by creating a function and setting the <b>fish_key_bindings</b> variable to its name. For example:</p> 
<pre>function fish_hybrid_key_bindings --description \
&quot;Vi-style bindings that inherit emacs-style bindings in all modes&quot;
    for mode in default insert visual
        fish_default_key_bindings -M $mode
    end
    fish_vi_key_bindings --no-erase
end
set -g fish_key_bindings fish_hybrid_key_bindings
</pre>
<p>While the key bindings included with fish include many of the shortcuts popular from the respective text editors, they are not a complete implementation. They include a shortcut to open the current command line in your preferred editor (<b>alt</b>-<b>e</b> by default) if you need the full power of your editor.</p> <h3>Shared bindings</h3>
<p>Some bindings are common across Emacs and vi mode, because they aren't text editing bindings, or because what vi/Vim does for a particular key doesn't make sense for a shell.</p> <ul> <li><b>tab</b> completes the current token. <b>shift</b>-<b>tab</b> completes the current token and starts the pager's search mode. <b>tab</b> is the same as <b>ctrl</b>-<b>i</b>.</li> <li><b>left</b> (<b>←</b>) and <b>right</b> (<b>→</b>) move the cursor left or right by one character. If the cursor is already at the end of the line, and an autosuggestion is available, <b>right</b> (<b>→</b>) accepts the autosuggestion.</li> <li><b>enter</b> executes the current commandline or inserts a newline if it's not complete yet (e.g. a <b>)</b> or <b>end</b> is missing).</li> <li><b>alt</b>-<b>enter</b> inserts a newline at the cursor position. This is useful to add a line to a commandline that's already complete.</li> <li><b>alt</b>-<b>left</b> (<b>←</b>) and <b>alt</b>-<b>right</b> (<b>→</b>) move the cursor left or right by one word. If the command line is empty, they move forward/backward in the directory history. If the cursor is already at the end of the line, and an autosuggestion is available, <b>alt</b>-<b>right</b> (<b>→</b>) (or <b>alt</b>-<b>f</b>) accepts the first word in the suggestion.</li> <li><b>ctrl</b>-<b>left</b> (<b>←</b>) and <b>ctrl</b>-<b>right</b> (<b>→</b>) move the cursor left or right by one token. These accept one token of the autosuggestion - the part they'd move over.</li> <li><b>shift</b>-<b>left</b> (<b>←</b>) and <b>shift</b>-<b>right</b> (<b>→</b>) move the cursor one word left or right, without stopping on punctuation. These accept one big word of the autosuggestion.</li> <li><b>up</b> (<b>↑</b>) and <b>down</b> (<b>↓</b>) (or <b>ctrl</b>-<b>p</b> and <b>ctrl</b>-<b>n</b> for emacs aficionados) search the command history for the previous/next command containing the string that was specified on the commandline before the search was started. If the commandline was empty when the search started, all commands match. See the history section for more information on history searching.</li> <li><b>alt</b>-<b>up</b> (<b>↑</b>) and <b>alt</b>-<b>down</b> (<b>↓</b>) search the command history for the previous/next token containing the token under the cursor before the search was started. If the commandline was not on a token when the search started, all tokens match. See the history section for more information on history searching.</li> <li><b>ctrl</b>-<b>c</b> interrupts/kills whatever is running (SIGINT).</li> <li><b>ctrl</b>-<b>d</b> deletes one character to the right of the cursor. If the command line is empty, <b>ctrl</b>-<b>d</b> will exit fish.</li> <li><b>ctrl</b>-<b>u</b> removes contents from the beginning of line to the cursor (moving it to the killring).</li> <li><b>ctrl</b>-<b>l</b> pushes any text above the prompt to the terminal's scrollback, then clears and repaints the screen.</li> <li><b>ctrl</b>-<b>w</b> removes the previous path component (everything up to the previous &quot;/&quot;, &quot;:&quot; or &quot;@&quot;) (moving it to the Copy and paste (Kill Ring)).</li> <li><b>ctrl</b>-<b>x</b> copies the current buffer to the system's clipboard, <b>ctrl</b>-<b>v</b> inserts the clipboard contents. (see fish_clipboard_copy and fish_clipboard_paste)</li> <li><b>alt</b>-<b>d</b> moves the next word to the Copy and paste (Kill Ring).</li> <li><b>ctrl</b>-<b>delete</b> moves the next word (or next argument on macOS) to the Copy and paste (Kill Ring).</li> <li><b>alt</b>-<b>d</b> lists the directory history if the command line is empty.</li> <li><b>alt</b>-<b>delete</b> moves the next argument (or word on macOS) to the Copy and paste (Kill Ring).</li> <li><b>shift</b>-<b>delete</b> removes the current history item or autosuggestion from the command history.</li> <li><b>alt</b>-<b>h</b> (or <b>f1</b>) shows the manual page for the current command, if one exists.</li> <li><b>alt</b>-<b>l</b> lists the contents of the current directory, unless the cursor is over a directory argument, in which case the contents of that directory will be listed.</li>
</ul><ul> <li><b>alt</b>-<b>o</b> opens the file at the cursor in a pager. If the cursor is in command position and the command is a script, it will instead open that script in your editor. The editor is chosen from the first available of the <b>$VISUAL</b> or <b>$EDITOR</b> variables.</li> <li><b>alt</b>-<b>p</b> adds the string <b>&amp;| less;</b> to the end of the job under the cursor. The result is that the output of the command will be paged. If you set the <b>PAGER</b> variable, its value is used instead of <b>less</b>.</li> <li><b>alt</b>-<b>w</b> prints a short description of the command under the cursor.</li> <li><b>alt</b>-<b>e</b> edits the current command line in an external editor. The editor is chosen from the first available of the <b>$VISUAL</b> or <b>$EDITOR</b> variables.</li> <li><b>alt</b>-<b>v</b> Same as <b>alt</b>-<b>e</b>.</li> <li><b>alt</b>-<b>s</b> Prepends <b>sudo</b> to the current commandline. If the commandline is empty, prepend <b>sudo</b> to the last commandline. If <b>sudo</b> is not installed, various similar commands are tried: <b>doas</b>, <b>please</b>, and <b>run0</b>.</li> <li><b>ctrl</b>-<b>space</b> Inserts a space without expanding an abbreviation. For vi mode, this only applies to insert-mode.</li>
</ul><h3>Emacs mode commands</h3>
<p>To enable emacs mode, use fish_default_key_bindings. This is also the default.</p> <ul> <li><b>home</b> or <b>ctrl</b>-<b>a</b> moves the cursor to the beginning of the line.</li> <li><b>end</b> or <b>ctrl</b>-<b>e</b> moves to the end of line. If the cursor is already at the end of the line, and an autosuggestion is available, <b>end</b> or <b>ctrl</b>-<b>e</b> accepts the autosuggestion.</li> <li><b>ctrl</b>-<b>b</b>, <b>ctrl</b>-<b>f</b> move the cursor one character left or right or accept the autosuggestion just like the <b>left</b> (<b>←</b>) and <b>right</b> (<b>→</b>) shared bindings (which are available as well).</li> <li><b>alt</b>-<b>b</b>, <b>alt</b>-<b>f</b> move the cursor one word left or right, or accept one word of the autosuggestion. If the command line is empty, moves forward/backward in the directory history instead.</li> <li><b>ctrl</b>-<b>n</b>, <b>ctrl</b>-<b>p</b> move the cursor up/down or through history, like the up and down arrow shared bindings.</li> <li><b>delete</b> or <b>backspace</b> or <b>ctrl</b>-<b>h</b> removes one character forwards or backwards respectively.</li> <li><b>alt</b>-<b>backspace</b> removes one word backwards and <b>ctrl</b>-<b>backspace</b> removes one argument backwards.</li> <li><b>alt</b>-<b>&lt;</b> moves to the beginning of the commandline, <b>alt</b>-<b>&gt;</b> moves to the end.</li> <li><b>ctrl</b>-<b>k</b> deletes from the cursor to the end of line (moving it to the Copy and paste (Kill Ring)).</li> <li><b>escape</b> and <b>ctrl</b>-<b>g</b> cancel the current operation. Immediately after an unambiguous completion this undoes it.</li> <li><b>alt</b>-<b>c</b> capitalizes the current word.</li> <li><b>alt</b>-<b>u</b> makes the current word uppercase.</li> <li><b>ctrl</b>-<b>t</b> transposes the last two characters.</li> <li><b>alt</b>-<b>t</b> transposes the last two words.</li> <li><b>ctrl</b>-<b>z</b>, <b>ctrl</b>-<b>_</b> (<b>ctrl</b>-<b>/</b> on some terminals) undo the most recent edit of the line.</li> <li><b>alt</b>-<b>/</b> or <b>ctrl</b>-<b>shift</b>-<b>z</b> reverts the most recent undo.</li> <li><b>ctrl</b>-<b>r</b> opens the history in a pager. This will show history entries matching the search, a few at a time. Pressing <b>ctrl</b>-<b>r</b> again will search older entries, pressing <b>ctrl</b>-<b>s</b> (that otherwise toggles pager search) will go to newer entries. The search bar will always be selected.</li>
</ul><p>You can change these key bindings using the bind builtin.</p> <h3>Vi mode commands</h3>
<p>Vi mode allows for the use of vi-like commands at the prompt. Initially, insert mode is active. <b>escape</b> enters command mode. The commands available in command, insert and visual mode are described below. Vi mode shares some bindings with Emacs mode.</p>
<p>To enable vi mode, use fish_vi_key_bindings. It is also possible to add all Emacs mode bindings to vi mode by using something like:</p> 
<pre>function fish_user_key_bindings
    # Execute this once per mode that emacs bindings should be used in
    fish_default_key_bindings -M insert
    # Then execute the vi-bindings so they take precedence when there's a conflict.
    # Without --no-erase fish_vi_key_bindings will default to
    # resetting all bindings.
    # The argument specifies the initial mode (insert, &quot;default&quot; or visual).
    fish_vi_key_bindings --no-erase insert
end
</pre>
<p>When in vi mode, the fish_mode_prompt function will display a mode indicator to the left of the prompt. To disable this feature, override it with an empty function. To display the mode elsewhere (like in your right prompt), use the output of the <b>fish_default_mode_prompt</b> function.</p>
<p>When a binding switches the mode, it will repaint the mode-prompt if it exists, and the rest of the prompt only if it doesn't. So if you want a mode-indicator in your <b>fish_prompt</b>, you need to erase <b>fish_mode_prompt</b> e.g. by adding an empty file at <b>~/.config/fish/functions/fish_mode_prompt.fish</b>. (Bindings that change the mode are supposed to call the <i>repaint-mode</i> bind function, see bind)</p>
<p>The <b>fish_vi_cursor</b> function will be used to change the cursor's shape depending on the mode in supported terminals. The following snippet can be used to manually configure cursors after enabling vi mode:</p> 
<pre># Emulates vim's cursor shape behavior
# Set the normal and visual mode cursors to a block
set fish_cursor_default block
# Set the insert mode cursor to a line
set fish_cursor_insert line
# Set the replace mode cursors to an underscore
set fish_cursor_replace_one underscore
set fish_cursor_replace underscore
# Set the external cursor to a line. The external cursor appears when a command is started.
# The cursor shape takes the value of fish_cursor_default when fish_cursor_external is not specified.
set fish_cursor_external line
# The following variable can be used to configure cursor shape in
# visual mode, but due to fish_cursor_default, is redundant here
set fish_cursor_visual block
</pre>
<p>Additionally, <b>blink</b> can be added after each of the cursor shape parameters to set a blinking cursor in the specified shape.</p>
<p>fish knows the shapes &quot;block&quot;, &quot;line&quot; and &quot;underscore&quot;, other values will be ignored.</p>
<p>If the cursor shape does not appear to be changing after setting the above variables, it's likely your terminal emulator does not support the capabilities necessary to do this.</p> <h3>Command mode</h3>
<p>Command mode is also known as normal mode.</p> <ul> <li><b>h</b> moves the cursor left.</li> <li><b>l</b> moves the cursor right.</li> <li><b>k</b> and <b>j</b> search the command history for the previous/next command containing the string that was specified on the commandline before the search was started. If the commandline was empty when the search started, all commands match. See the history section for more information on history searching. In multi-line commands, they move the cursor up and down respectively.</li> <li><b>i</b> enters insert mode at the current cursor position.</li> <li><b>I</b> enters insert mode at the beginning of the line.</li> <li><b>v</b> enters visual mode at the current cursor position.</li> <li><b>a</b> enters insert mode after the current cursor position.</li> <li><b>A</b> enters insert mode at the end of the line.</li> <li><b>o</b> inserts a new line under the current one and enters insert mode</li> <li><b>O</b> (capital-&quot;o&quot;) inserts a new line above the current one and enters insert mode</li> <li><b>0</b> (zero) moves the cursor to beginning of line (remaining in command mode).</li> <li><b>d,d</b> deletes the current line and moves it to the Copy and paste (Kill Ring).</li> <li><b>D</b> deletes text after the current cursor position and moves it to the Copy and paste (Kill Ring).</li> <li><b>p</b> pastes text from the Copy and paste (Kill Ring).</li> <li><b>u</b> undoes the most recent edit of the command line.</li> <li><b>ctrl</b>-<b>r</b> redoes the most recent edit.</li> <li><b>[</b> and <b>]</b> search the command history for the previous/next token containing the token under the cursor before the search was started. See the history section for more information on history searching.</li> <li><b>/</b> opens the history in a pager. This will show history entries matching the search, a few at a time. Pressing it again will search older entries, pressing <b>ctrl</b>-<b>s</b> (that otherwise toggles pager search) will go to newer entries. The search bar will always be selected.</li> <li><b>backspace</b> moves the cursor left.</li> <li><b>g,g</b> / <b>G</b> moves the cursor to the beginning/end of the commandline, respectively.</li> <li><b>~</b> toggles the case (upper/lower) of the character and moves to the next character.</li> <li><b>g,u</b> lowercases to the end of the word.</li> <li><b>g,U</b> uppercases to the end of the word.</li> <li><b>:,q</b> exits fish.</li>
</ul><h3>Insert mode</h3> <ul> <li><b>escape</b> enters command mode.</li> <li><b>backspace</b> removes one character to the left.</li> <li><b>ctrl</b>-<b>n</b> accepts the autosuggestion.</li>
</ul><h3>Visual mode</h3> <ul> <li><b>left</b> <b>(``←`</b>) and <b>right`(``→`</b>) extend the selection backward/forward by one character.</li> <li><b>h</b> moves the cursor left.</li> <li><b>l</b> moves the cursor right.</li> <li><b>k</b> moves the cursor up.</li> <li><b>j</b> moves the cursor down.</li> <li><b>b</b> and <b>w</b> extend the selection backward/forward by one word.</li> <li><b>d</b> and <b>x</b> move the selection to the Copy and paste (Kill Ring) and enter command mode.</li> <li><b>escape</b> and <b>ctrl</b>-<b>c</b> enter command mode.</li> <li><b>c</b> and <b>s</b> remove the selection and switch to insert mode.</li> <li><b>X</b> moves the entire line to the Copy and paste (Kill Ring), and enters command mode.</li> <li><b>y</b> copies the selection to the Copy and paste (Kill Ring), and enters command mode.</li> <li><b>~</b> toggles the case (upper/lower) on the selection, and enters command mode.</li> <li><b>g,u</b> lowercases the selection, and enters command mode.</li> <li><b>g,U</b> uppercases the selection, and enters command mode.</li> <li><b>&quot;,*,y</b> copies the selection to the clipboard, and enters command mode.</li>
</ul><h3>Custom bindings</h3>
<p>In addition to the standard bindings listed here, you can also define your own with bind:</p> 
<pre># Prints ``^C`` and a new prompt
bind ctrl-c cancel-commandline
</pre>
<p>Put <b>bind</b> statements into config.fish or a function called <b>fish_user_key_bindings</b>.</p>
<p>If you change your mind on a binding and want to go back to fish's default, you can erase it again:</p> 
<pre>bind --erase ctrl-c
</pre>
<p>fish remembers its preset bindings and so it will take effect again. This saves you from having to remember what it was before and add it again yourself.</p>
<p>If you use vi bindings, note that <b>bind</b> will by default bind keys in command mode. To bind something in insert mode:</p> 
<pre>bind --mode insert ctrl-c 'commandline -r &quot;&quot;'
</pre>
<h3>Key sequences</h3>
<p>To find out the name of a key, you can use fish_key_reader.</p> 
<pre>&gt; fish_key_reader # Press Alt + right-arrow
Press a key:
bind alt-right 'do something'
</pre>
<p>Note that the historical way the terminal encodes keys and sends them to the application (fish, in this case) makes a lot of combinations indistinguishable or unbindable. In the usual encoding, <b>ctrl</b>-<b>i</b> <i>is the same</i> as the tab key, and shift cannot be detected when ctrl is also pressed.</p>
<p>There are more powerful encoding schemes, and fish tries to tell the terminal to turn them on, but there are still many terminals that do not support them. When <b>fish_key_reader</b> prints the same sequence for two different keys, then that is because your terminal sends the same sequence for them, and there isn't anything fish can do about it. It is our hope that these schemes will become more widespread, making input more flexible.</p>
<p>In the historical scheme, <b>escape</b> is the same thing as <b>alt</b> in a terminal. To distinguish between pressing <b>escape</b> and then another key, and pressing <b>alt</b> and that key (or an escape sequence the key sends), fish waits for a certain time after seeing an escape character. This is configurable via the <b>fish_escape_delay_ms</b> variable.</p>
<p>If you want to be able to press <b>escape</b> and then a character and have it count as <b>alt</b>+that character, set it to a higher value, e.g.:</p> 
<pre>set -g fish_escape_delay_ms 100
</pre>
<p>Similarly, to disambiguate <i>other</i> keypresses where you've bound a subsequence and a longer sequence, fish has <b>fish_sequence_key_delay_ms</b>:</p> 
<pre># This binds the sequence j,k to switch to normal mode in vi mode.
# If you kept it like that, every time you press &quot;j&quot;,
# fish would wait for a &quot;k&quot; or other key to disambiguate
bind -M insert -m default j,k cancel repaint-mode
# After setting this, fish only waits 200ms for the &quot;k&quot;,
# or decides to treat the &quot;j&quot; as a separate sequence, inserting it.
set -g fish_sequence_key_delay_ms 200
</pre>
<h3>Copy and paste (Kill Ring)</h3>
<p>fish uses an Emacs-style kill ring for copy and paste functionality. For example, use <b>ctrl</b>-<b>k</b> (<i>kill-line</i>) to cut from the current cursor position to the end of the line. The string that is cut (a.k.a. killed in emacs-ese) is inserted into a list of kills, called the kill ring. To paste the latest value from the kill ring (emacs calls this &quot;yanking&quot;) use <b>ctrl</b>-<b>y</b> (the <b>yank</b> input function). After pasting, use <b>alt</b>-<b>y</b> (<b>yank-pop</b>) to rotate to the previous kill.</p>
<p>Copy and paste from outside are also supported, both via the <b>ctrl</b>-<b>x</b> / <b>ctrl</b>-<b>v</b> bindings (the <b>fish_clipboard_copy</b> and <b>fish_clipboard_paste</b> functions [3]) and via the terminal's paste function, for which fish enables &quot;Bracketed Paste Mode&quot;, so it can tell a paste from manually entered text. In addition, when pasting inside single quotes, pasted single quotes and backslashes are automatically escaped so that the result can be used as a single token by closing the quote after. Kill ring entries are stored in <b>fish_killring</b> variable.</p>
<p>The commands <b>begin-selection</b> and <b>end-selection</b> (unbound by default; used for selection in vi visual mode) control text selection together with cursor movement commands that extend the current selection. The variable <b>fish_cursor_selection_mode</b> can be used to configure if that selection should include the character under the cursor (<b>inclusive</b>) or not (<b>exclusive</b>). The default is <b>exclusive</b>, which works well with any cursor shape. For vi mode, and particularly for the <b>block</b> or <b>underscore</b> cursor shapes you may prefer <b>inclusive</b>.</p>
<dl> 
<dt>[3]</dt> 
<dd>These rely on external tools. Currently xsel, xclip, wl-copy/wl-paste and pbcopy/pbpaste are supported.</dd>
</dl> <h3>Multiline editing</h3>
<p>The fish commandline editor can be used to work on commands that are several lines long. There are three ways to make a command span more than a single line:</p> <ul> <li>Pressing the <b>enter</b> key while a block of commands is unclosed, such as when one or more block commands such as <b>for</b>, <b>begin</b> or <b>if</b> do not have a corresponding end command.</li> <li>Pressing <b>alt</b>-<b>enter</b> instead of pressing the <b>enter</b> key.</li> <li>By inserting a backslash (<b>\</b>) character before pressing the <b>enter</b> key, escaping the newline.</li>
</ul><p>The fish commandline editor works exactly the same in single line mode and in multiline mode. To move between lines use the left and right arrow keys and other such keyboard shortcuts.</p> <h3>Searchable command history</h3>
<p>After a command has been executed, it is remembered in the history list. Any duplicate history items are automatically removed. By pressing the up and down keys, you can search forwards and backwards in the history. If the current command line is not empty when starting a history search, only the commands containing the string entered into the command line are shown.</p>
<p>By pressing <b>alt</b>-<b>up</b> (<b>↑</b>) and <b>alt</b>-<b>down</b> (<b>↓</b>), a history search is also performed, but instead of searching for a complete commandline, each commandline is broken into separate elements like it would be before execution, and the history is searched for an element matching that under the cursor.</p>
<p>For more complicated searches, you can press <b>ctrl</b>-<b>r</b> to open a pager that allows you to search the history. It shows a limited number of entries in one page, press <b>ctrl</b>-<b>r</b> [4] again to move to the next page and <b>ctrl</b>-<b>s</b> [5] to move to the previous page. You can change the text to refine your search.</p>
<p>History searches are case-insensitive unless the search string contains an uppercase character. You can stop a search to edit your search string by pressing <b>escape</b> or <b>pagedown</b>.</p>
<p>Prefixing the commandline with a space will prevent the entire line from being stored in the history. It will still be available for recall until the next command is executed, but will not be stored on disk. This is to allow you to fix misspellings and such.</p>
<p>The command history is stored in the file <b>~/.local/share/fish/fish_history</b> (or <b>$XDG_DATA_HOME/fish/fish_history</b> if that variable is set) by default. However, you can set the <b>fish_history</b> environment variable to change the name of the history session (resulting in a <b>&lt;session&gt;_history</b> file); both before starting the shell and while the shell is running.</p>
<p>See the history command for other manipulations.</p>
<p>Examples:</p>
<p>To search for previous entries containing the word 'make', type <b>make</b> in the console and press the up key.</p>
<p>If the commandline reads <b>cd m</b>, place the cursor over the <b>m</b> character and press <b>alt</b>-<b>up</b> (<b>↑</b>) to search for previously typed words containing 'm'.</p>
<dl> 
<dt>[4]</dt> 
<dd>Or another binding that triggers the <b>history-pager</b> input function. See bind for a list.</dd> 
<dt>[5]</dt> 
<dd>Or another binding that triggers the <b>pager-toggle-search</b> input function.</dd>
</dl> <h2>PRIVATE MODE</h2>
<p>fish has a private mode, in which command history will not be written to the history file on disk. To enable it, either set <b>$fish_private_mode</b> to a non-empty value, or launch with <b>fish --private</b> (or <b>fish -P</b> for short).</p>
<p>If you launch fish with <b>-P</b>, it both hides old history and prevents writing history to disk. This is useful to avoid leaking personal information (e.g. for screencasts) or when dealing with sensitive information.</p>
<p>You can query the variable <b>fish_private_mode</b> (<b>if test -n &quot;$fish_private_mode&quot; ...</b>) if you would like to respect the user's wish for privacy and alter the behavior of your own fish scripts.</p> <h2>NAVIGATING DIRECTORIES</h2>
<p>Navigating directories is usually done with the cd command, but fish offers some advanced features as well.</p>
<p>The current working directory can be displayed with the pwd command, or the <b>$PWD</b> special variable. Usually your prompt already does this.</p> <h3>Directory history</h3>
<p>fish automatically keeps a trail of the recent visited directories with cd by storing this history in the <b>dirprev</b> and <b>dirnext</b> variables.</p>
<p>Several commands are provided to interact with this directory history:</p> <ul> <li>dirh prints the history</li> <li>cdh displays a prompt to quickly navigate the history</li> <li>prevd moves backward through the history. It is bound to <b>alt</b>-<b>left</b> (<b>←</b>)</li> <li>nextd moves forward through the history. It is bound to <b>alt</b>-<b>right</b> (<b>→</b>)</li>
</ul><h3>Directory stack</h3>
<p>Another set of commands, usually also available in other shells like bash, deal with the directory stack. Stack handling is not automatic and needs explicit calls of the following commands:</p> <ul> <li>dirs prints the stack</li> <li>pushd adds a directory on top of the stack and makes it the current working directory</li> <li>popd removes the directory on top of the stack and changes the current working directory</li>
</ul><h2>Author</h2>
<p>fish-shell developers</p> <h2>Copyright</h2>
<p>fish-shell developers</p>

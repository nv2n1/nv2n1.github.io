---
title: "fish-faq(1)"
name: "fish-faq"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fish-faq/"
description: "fish-faq"
---

<h2>WHAT IS THE EQUIVALENT TO THIS THING FROM BASH (OR OTHER SHELLS)?</h2>
<p>See fish for bash users</p> <h2>HOW DO I SET OR CLEAR AN ENVIRONMENT VARIABLE?</h2>
<p>Use the set command:</p> 
<pre>set -x key value # typically set -gx key value
set -e key
</pre>
<p>Since fish 3.1 you can set an environment variable for one command using the <b>key=value some command</b> syntax, like in other shells. The two lines below behave identically - unlike other shells, fish will output <b>value</b> both times:</p> 
<pre>key=value echo $key
begin; set -lx key value; echo $key; end
</pre>
<p>Note that &quot;exported&quot; is not a scope, but an additional bit of state. A variable can be global and exported or local and exported or even universal and exported. Typically it makes sense to make an exported variable global.</p> <h2>HOW DO I CHECK WHETHER A VARIABLE IS DEFINED?</h2>
<p>Use <b>set -q var</b>. For example, <b>if set -q var; echo variable defined; end</b>. To check multiple variables you can combine with <b>and</b> and <b>or</b> like so:</p> 
<pre>if set -q var1; or set -q var2
    echo either variable defined
end
</pre>
<p>Keep in mind that a defined variable could also be empty, either by having no elements (if set like <b>set var</b>) or only empty elements (if set like <b>set var &quot;&quot;</b>). Read on for how to deal with those.</p> <h2>HOW DO I CHECK WHETHER A VARIABLE IS NOT EMPTY?</h2>
<p>Use <b>string length -q -- $var</b>. For example, <b>if string length -q -- $var; echo not empty; end</b>. Note that <b>string length</b> will interpret a list of multiple variables as a disjunction (meaning any/or):</p> 
<pre>if string length -q -- $var1 $var2 $var3
    echo at least one of these variables is not empty
end
</pre>
<p>Alternatively, use <b>test -n &quot;$var&quot;</b>, but remember that <b>the variable must be double-quoted</b>. For example, <b>if test -n &quot;$var&quot;; echo not empty; end</b>. The <b>test</b> command provides its own and (-a) and or (-o):</p> 
<pre>if test -n &quot;$var1&quot; -o -n &quot;$var2&quot; -o -n &quot;$var3&quot;
    echo at least one of these variables is not empty
end
</pre>
<p>If you want to know if a variable has <i>no elements</i>, use <b>set -q var[1]</b>.</p> <h2>WHY DOESN'T SET -UX (EXPORTED UNIVERSAL VARIABLES) SEEM TO WORK?</h2>
<p>A global variable of the same name already exists.</p>
<p>Environment variables such as <b>EDITOR</b> or <b>TZ</b> can be set universally using <b>set -Ux</b>. However, if there is an environment variable already set before fish starts (such as by login scripts or system administrators), it is imported into fish as a global variable. The variable scopes are searched from the &quot;inside out&quot;, which means that local variables are checked first, followed by global variables, and finally universal variables.</p>
<p>This means that the global value takes precedence over the universal value.</p>
<p>To avoid this problem, consider changing the setting which fish inherits. If this is not possible, add a statement to your configuration file (usually <b>~/.config/fish/config.fish</b>):</p> 
<pre>set -gx EDITOR vim
</pre>
<h2>HOW DO I RUN A COMMAND EVERY LOGIN? WHAT'S FISH'S EQUIVALENT TO .BASHRC OR .PROFILE?</h2>
<p>Edit the file <b>~/.config/fish/config.fish</b> [1], creating it if it does not exist (Note the leading period).</p>
<p>Unlike .bashrc and .profile, this file is always read, even in non-interactive or login shells.</p>
<p>To do something only in interactive shells, check <b>status is-interactive</b> like:</p> 
<pre>if status is-interactive
    # use the coolbeans theme
    fish_config theme choose coolbeans
end
</pre>
<dl> 
<dt>[1]</dt> 
<dd>The &quot;~/.config&quot; part of this can be set via $XDG_CONFIG_HOME, that's just the default.</dd>
</dl> <h2>HOW DO I SET MY PROMPT?</h2>
<p>The prompt is the output of the <b>fish_prompt</b> function. Put it in <b>~/.config/fish/functions/fish_prompt.fish</b>. For example, a simple prompt is:</p> 
<pre>function fish_prompt
    set_color $fish_color_cwd
    echo -n (prompt_pwd)
    set_color --reset
    echo -n ' &gt; '
end
</pre>
<p>You can also use the Web configuration tool, fish_config, to preview and choose from a gallery of sample prompts.</p>
<p>Or you can use fish_config from the commandline:</p> 
<pre>&gt; fish_config prompt show
# displays all the prompts fish ships with
&gt; fish_config prompt choose disco
# loads the disco prompt in the current shell
&gt; fish_config prompt save
# makes the change permanent
</pre>
<p>If you want to modify your existing prompt, you can use funced and funcsave like:</p> 
<pre>&gt;_ funced fish_prompt
# This opens up your editor (set in $EDITOR).
# Modify the function,
# save the file and repeat to your liking.
# Once you are happy with it:
&gt;_ funcsave fish_prompt
</pre>
<p>This also applies to fish_right_prompt and fish_mode_prompt.</p> <h2>WHY DOES MY PROMPT SHOW A [I]?</h2>
<p>That's the fish_mode_prompt. It is displayed by default when you've activated vi mode using <b>fish_vi_key_bindings</b>.</p>
<p>If you haven't activated vi mode on purpose, you might have installed a third-party theme or plugin that does it.</p>
<p>If you want to change or disable this display, modify the <b>fish_mode_prompt</b> function, for instance via funced.</p> <h2>HOW DO I CUSTOMIZE MY SYNTAX HIGHLIGHTING COLORS?</h2>
<p>Use the web configuration tool started by fish_config, or alter the fish_color family of environment variables, or use the fish_config theme subcommand, like:</p> 
<pre>&gt; fish_config theme show
# to demonstrate all the colorschemes
&gt; fish_config theme choose coolbeans
# to load the &quot;coolbeans&quot; theme
</pre>
<h2>HOW DO I CHANGE THE GREETING MESSAGE?</h2>
<p>Change the value of the variable <b>fish_greeting</b> or create a fish_greeting function. For example, to remove the greeting use:</p> 
<pre>set -U fish_greeting
</pre>
<p>Or if you prefer not to use a universal variable, use:</p> 
<pre>set -g fish_greeting
</pre>
<p>in config.fish.</p> <h2>HOW DO I RUN A COMMAND FROM HISTORY?</h2>
<p>Type some part of the command, and then hit the <b>up</b> (<b>↑</b>) or <b>down</b> (<b>↓</b>) arrow keys to navigate through history matches, or press <b>ctrl</b>-<b>r</b> to open the history in a searchable pager. In this pager you can press <b>ctrl</b>-<b>r</b> or <b>ctrl</b>-<b>s</b> to move to older or younger history respectively.</p>
<p>Additional default key bindings include <b>ctrl</b>-<b>p</b> (up) and <b>ctrl</b>-<b>n</b> (down). See Searchable command history for more information.</p> <h2>WHY DOESN'T HISTORY SUBSTITUTION (&quot;!$&quot; ETC.) WORK?</h2>
<p>Because history substitution is an awkward interface that was invented before interactive line editing was even possible. Instead of adding this pseudo-syntax, fish opts for nice history searching and recall features. Switching requires a small change of habits: if you want to modify an old line/word, first recall it, then edit.</p>
<p>As a special case, most of the time history substitution is used as <b>sudo !!</b>. In that case press <b>alt</b>-<b>s</b>, and it will recall your last commandline with <b>sudo</b> prefixed (or toggle a <b>sudo</b> prefix on the current commandline if there is anything).</p>
<p>In general, fish's history recall works like this:</p> <ul> <li>Like other shells, the Up arrow, <b>up</b> recalls whole lines, starting from the last executed line. So instead of typing <b>!!</b>, you would hit the up-arrow.</li> <li>If the line you want is far back in the history, type any part of the line and then press Up one or more times. This will filter the recalled lines to ones that include this text, and you will get to the line you want much faster. This replaces &quot;!vi&quot;, &quot;!?bar.c&quot; and the like. If you want to see more context, you can press <b>ctrl-r</b> to open the history in the pager.</li> <li><b>alt-up</b> recalls individual arguments, starting from the last argument in the last executed line. This can be used instead of &quot;!$&quot;.</li>
</ul><p>See documentation for more details about line editing in fish.</p>
<p>That being said, you can use Abbreviations to implement history substitution. Here's <b>!!</b> only:</p> 
<pre>function last_history_item; echo $history[1]; end
abbr -a !! --position anywhere --function last_history_item
</pre>
<p>Run this and <b>!!</b> will be replaced with the last history entry, anywhere on the commandline. Put it into config.fish to keep it.</p> <h2>HOW DO I RUN A SUBCOMMAND? THE BACKTICK DOESN'T WORK!</h2>
<p><b>fish</b> uses parentheses for subcommands. For example:</p> 
<pre>for i in (ls)
    echo $i
end
</pre>
<p>It also supports the familiar <b>$()</b> syntax, even in quotes. Backticks are not supported because they are discouraged even in POSIX shells. They nest poorly and are hard to tell from single quotes (<b>''</b>).</p> <h2>MY COMMAND (PKG-CONFIG) GIVES ITS OUTPUT AS A SINGLE LONG STRING?</h2>
<p>Unlike other shells, fish splits command substitutions only on newlines, not spaces or tabs or the characters in $IFS.</p>
<p>That means if you run</p> 
<pre>count (printf '%s ' a b c)
</pre>
<p>It will print <b>1</b>, because the &quot;a b c &quot; is used in one piece. But if you do</p> 
<pre>count (printf '%s\n' a b c)
</pre>
<p>it will print <b>3</b>, because it gave <b>count</b> the arguments &quot;a&quot;, &quot;b&quot; and &quot;c&quot; separately.</p>
<p>In the overwhelming majority of cases, splitting on spaces is unwanted, so this is an improvement. This is why you hear about problems with filenames with spaces, after all.</p>
<p>However sometimes, especially with <b>pkg-config</b> and related tools, splitting on spaces is needed.</p>
<p>In these cases use <b>string split -n &quot; &quot;</b> like:</p> 
<pre>g++ example_01.cpp (pkg-config --cflags --libs gtk+-2.0 | string split -n &quot; &quot;)
</pre>
<p>The <b>-n</b> is so empty elements are removed like POSIX shells would do.</p> <h2>HOW DO I GET THE EXIT STATUS OF A COMMAND?</h2>
<p>Use the <b>$status</b> variable. This replaces the <b>$?</b> variable used in other shells.</p> 
<pre>somecommand
if test $status -eq 7
    echo &quot;That's my lucky number!&quot;
end
</pre>
<p>If you are only interested in success or failure, you can run the command directly as the if-condition:</p> 
<pre>if somecommand
    echo &quot;Command succeeded&quot;
else
    echo &quot;Command failed&quot;
end
</pre>
<p>Or if you just want to do one command in case the first succeeded or failed, use <b>and</b> or <b>or</b>:</p> 
<pre>somecommand
or someothercommand
</pre>
<p>See the Conditions and the documentation for test and if for more information.</p> <h2>MY COMMAND PRINTS NO MATCHES FOR WILDCARD BUT WORKS IN BASH</h2>
<p>In short: quote or escape the wildcard:</p> 
<pre>scp user@ip:/dir/&quot;string-*&quot;
</pre>
<p>When fish sees an unquoted <b>*</b>, it performs wildcard expansion. That means it tries to match filenames to the given string.</p>
<p>If the wildcard doesn't match any files, fish prints an error instead of running the command:</p> 
<pre>&gt; echo *this*does*not*exist
fish: No matches for wildcard '*this*does*not*exist'. See `help expand`.
echo *this*does*not*exist
     ^
</pre>
<p>Now, bash also tries to match files in this case, but when it doesn't find a match, it passes along the literal wildcard string instead.</p>
<p>That means that commands like the above</p> 
<pre>scp user@ip:/dir/string-*
</pre>
<p>or</p> 
<pre>apt install postgres-*
</pre>
<p>appear to work, because most of the time the string doesn't match and so it passes along the <b>string-*</b>, which is then interpreted by the receiving program.</p>
<p>But it also means that these commands can stop working at any moment once a matching file is encountered (because it has been created or the command is executed in a different working directory), and to deal with that bash needs workarounds like</p> 
<pre>for f in ./*.mpg; do
      # We need to test if the file really exists because
      # the wildcard might have failed to match.
      test -f &quot;$f&quot; || continue
      mympgviewer &quot;$f&quot;
done
</pre>
<p>(from &lt;http://mywiki.wooledge.org/BashFAQ/004&gt;)</p>
<p>For these reasons, fish does not do this, and instead expects asterisks to be quoted or escaped if they aren't supposed to be expanded.</p>
<p>This is similar to bash's &quot;failglob&quot; option.</p> <h2>WHY WON'T SSH/SCP/RSYNC CONNECT PROPERLY WHEN FISH IS MY LOGIN SHELL?</h2>
<p>This problem may show up as messages like &quot;<b>Received message too long</b>&quot;, &quot;<b>open terminal</b> <b>failed: not a terminal</b>&quot;, &quot;<b>Bad packet length</b>&quot;, or &quot;<b>Connection refused</b>&quot; with strange output in <b>ssh_exchange_identification</b> messages in the debug log.</p>
<p>This usually happens because fish reads the user configuration file (<b>~/.config/fish/config.fish</b>) <i>always</i>, whether it's in an interactive or login or non-interactive or non-login shell.</p>
<p>This simplifies matters, but it also means when config.fish generates output, it will do that even in non-interactive shells like the one ssh/scp/rsync start when they connect.</p>
<p>Anything in config.fish that produces output should be guarded with <b>status is-interactive</b> (or <b>status is-login</b> if you prefer):</p> 
<pre>if status is-interactive
  ...
end
</pre>
<p>The same applies for example when you start <b>tmux</b> in config.fish without guards, which will cause a message like <b>sessions should be nested with care, unset $TMUX to force</b>.</p> <h2>I'M GETTING WEIRD GRAPHICAL GLITCHES (A STAIRCASE EFFECT, GHOST CHARACTERS, CURSOR IN THE WRONG POSITION,...)?</h2>
<p>In a terminal, the application running inside it and the terminal itself need to agree on the width of characters in order to handle cursor movement.</p>
<p>This is more important to fish than other shells because features like syntax highlighting and autosuggestions are implemented by moving the cursor.</p>
<p>Sometimes, there is disagreement on the width. There are numerous causes and fixes for this:</p> <ul> <li>It is possible the character is too new for your system to know - in this case you need to refrain from using it.</li> <li>fish or your terminal might not know about the character or handle it wrong - in this case fish or your terminal needs to be fixed, or you need to update to a fixed version.</li> <li>The character has an &quot;ambiguous&quot; width and fish thinks that means a width of X while your terminal thinks it's Y. In this case you either need to change your terminal's configuration or set $fish_ambiguous_width to the correct value.</li> <li>The character is an emoji and your system only supports Unicode 8. In this case set $fish_emoji_width to 1.</li>
</ul><p>This also means that a few things are unsupportable:</p> <ul> <li>Non-monospace fonts - there is <i>no way</i> for fish to figure out what width a specific character has as it has no influence on the terminal's font rendering.</li> <li>Different widths for multiple ambiguous width characters - there is no way for fish to know which width you assign to each character.</li>
</ul><h2>FISH DOES NOT WORK IN A SPECIFIC TERMINAL</h2>
<p>The terminal might not meet all of fish's requirements. Please report this to your terminal's and to fish's issue tracker.</p> <h2>UNINSTALLING FISH</h2>
<p>If you want to uninstall fish, first make sure fish is not set as your shell. Run <b>chsh -s /bin/bash</b> if you are not sure.</p>
<p>If you installed it with a package manager, use that package manager's uninstall function. If you built fish yourself, assuming you installed it to /usr/local, do this:</p> 
<pre>rm -Rf /usr/local/etc/fish /usr/local/share/fish ~/.config/fish
rm /usr/local/share/man/man1/fish*.1
cd /usr/local/bin
rm -f fish fish_indent
</pre>
<h2>Author</h2>
<p>fish-shell developers</p> <h2>Copyright</h2>
<p>fish-shell developers</p>

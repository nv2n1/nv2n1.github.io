---
title: "fish-prompt-tutorial(1)"
name: "fish-prompt-tutorial"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fish-prompt-tutorial/"
description: "fish-prompt-tutorial"
---

<p><b>Warning:</b></p> <p>This document uses formatting to show what a prompt would look like. If you are viewing this in the man page, you probably want to switch to looking at the html version instead. Run <b>help custom-prompt</b> to view it in a web browser.</p><p>fish ships a number of prompts that you can view with the fish_config command, and many users have shared their prompts online.</p>
<p>However, you can also write your own, or adjust an existing prompt. This is a good way to get used to fish's scripting language.</p>
<p>Unlike other shells, fish's prompt is built by running a function - fish_prompt. Or, more specifically, three functions:</p> <ul> <li>fish_prompt, which is the main prompt function</li> <li>fish_right_prompt, which is shown on the right side of the terminal.</li> <li>fish_mode_prompt, which is shown if vi mode is used.</li>
</ul><p>These functions are run, and whatever they print is displayed as the prompt (minus one trailing newline).</p>
<p>If the <b>SHELL_PROMPT_PREFIX</b> or <b>SHELL_PROMPT_SUFFIX</b> environment variables are set, they are automatically prepended and appended to the left prompt.</p>
<p>Here, we will just be writing a simple fish_prompt.</p> <h2>OUR FIRST PROMPT</h2>
<p>Let's look at a very simple example:</p> 
<pre>function fish_prompt
    echo $PWD '&gt;'
end
</pre>
<p>This prints the current working directory (<b>PWD</b>) and a <b>&gt;</b> symbol to show where the prompt ends. The <b>&gt;</b> is quoted because otherwise it would signify a redirection.</p>
<p>Because we've used echo, it adds spaces between the two so it ends up looking like (assuming <b>_</b> is your cursor):</p> 
<pre>/home/tutorial &gt;_
</pre>
<h2>FORMATTING</h2>
<p><b>echo</b> adds spaces between its arguments. If you don't want those, you can use string join like this:</p> 
<pre>function fish_prompt
    string join '' -- $PWD '&gt;'
end
</pre>
<p>The <b>--</b> indicates to <b>string</b> that no options can come after it, in case we extend this with something that can start with a <b>-</b>.</p>
<p>There are other ways to remove the space, including <b>echo -s</b> and printf.</p> <h2>ADDING COLOR</h2>
<p>This prompt is functional, but a bit boring. We could add some color.</p>
<p>Fortunately, fish offers the set_color command, so you can do:</p> 
<pre>echo (set_color red)foo
</pre>
<p><b>set_color</b> can also handle RGB colors like <b>set_color 23b455</b>, and other formatting options including bold and italics.</p>
<p>So, taking our previous prompt and adding some color:</p> 
<pre>function fish_prompt
    string join '' -- (set_color green) $PWD (set_color --reset) '&gt;'
end
</pre>
<p>&quot;--reset&quot; tells the terminal to go back to its default formatting options.</p>
<p><b>set_color</b> works by producing an escape sequence, which is a special piece of text that terminals interpret as instructions - for example, to change color. So <b>set_color red</b> produces the same effect as:</p> 
<pre>echo \e\[31m
</pre>
<p>Although you can write your own escape sequences by hand, it's much easier to use <b>set_color</b>.</p> <h2>SHORTENING THE WORKING DIRECTORY</h2>
<p>This is fine, but our <b>PWD</b> can be a bit long, and we are typically only interested in the last few directories. We can shorten this with the prompt_pwd helper that will give us a shortened working directory:</p> 
<pre>function fish_prompt
    string join '' -- (set_color green) (prompt_pwd) (set_color --reset) '&gt;'
end
</pre>
<p><b>prompt_pwd</b> takes options to control how much to shorten. For instance, if we want to display the last two directories, we'd use <b>prompt_pwd --full-length-dirs 2</b>:</p> 
<pre>function fish_prompt
    string join '' -- (set_color green) (prompt_pwd --full-length-dirs 2) (set_color --reset) '&gt;'
end
</pre>
<p>With a current directory of &quot;/home/tutorial/Music/Lena Raine/Oneknowing&quot;, this would print</p> 
<pre>~/M/Lena Raine/Oneknowing&gt;_
</pre>
<h2>STATUS</h2>
<p>One important bit of information that every command returns is the status. This is a whole number from 0 to 255, and usually it is used as an error code - 0 if the command returned successfully, or a number from 1 to 255 if not.</p>
<p>It's useful to display this in your prompt, but showing it when it's 0 seems kind of wasteful.</p>
<p>First of all, since every command (except for set) changes the status, you need to store it for later use as the first thing in your prompt. Use a local variable so it will be confined to your prompt function:</p> 
<pre>set -l last_status $status
</pre>
<p>And after that, you can set a string if it is not zero:</p> 
<pre># Prompt status only if it's not 0
set -l stat
if test $last_status -ne 0
    set stat (set_color red)&quot;[$last_status]&quot;(set_color --reset)
end
</pre>
<p>And to print it, we add it to our <b>string join</b>:</p> 
<pre>string join '' -- (set_color green) (prompt_pwd) (set_color --reset) $stat '&gt;'
</pre>
<p>If <b>$last_status</b> was 0, <b>$stat</b> is empty, and so it will simply disappear.</p>
<p>So our entire prompt is now:</p> 
<pre>function fish_prompt
    set -l last_status $status
    # Prompt status only if it's not 0
    set -l stat
    if test $last_status -ne 0
        set stat (set_color red)&quot;[$last_status]&quot;(set_color --reset)
    end
    string join '' -- (set_color green) (prompt_pwd) (set_color --reset) $stat '&gt;'
end
</pre>
<p>And it looks like:</p> 
<pre>~/M/L/Oneknowing&gt;false
~/M/L/Oneknowing[1]&gt;_
</pre>
<p>after we run <b>false</b> (which returns 1).</p> <h2>TRANSIENT PROMPT</h2>
<p>To enable transient prompt functionality, set the <b>fish_transient_prompt</b> variable to 1:</p> 
<pre>set -g fish_transient_prompt 1
</pre>
<p>With this set, fish re-runs prompt functions with a <b>--final-rendering</b> argument before running a commandline. So you can use it to declutter your old prompts. For example if you want to see only the current directory name when you scroll up:</p> 
<pre>function fish_prompt
    set -l last_status $status
    set -l stat
    set -l pwd
    # Check if it's a transient or final prompt
    if contains -- --final-rendering $argv
        set pwd (path basename $PWD)
    else
        set pwd (prompt_pwd)
        # Prompt status only if it's not 0
        if test $last_status -ne 0
            set stat (set_color red)&quot;[$last_status]&quot;(set_color --reset)
        end
    end
    string join '' -- (set_color green) $pwd (set_color --reset) $stat '&gt;'
end
</pre>
<p>Now running two commands in the same directory could result in this screen:</p> 
<pre>Oneknowing&gt;false
~/M/L/Oneknowing[1]&gt;_
</pre>
<h2>SAVE THE PROMPT</h2>
<p>Once you are happy with your prompt, you can save it with <b>funcsave fish_prompt</b> (see funcsave - save the definition of a function to the user's autoload directory) or write it to ~/.config/fish/functions/fish_prompt.fish yourself.</p>
<p>If you want to edit it again, open that file or use <b>funced fish_prompt</b> (see funced - edit a function interactively).</p> <h2>WHERE TO GO FROM HERE?</h2>
<p>We have now built a simple but working and usable prompt, but of course more can be done.</p> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>fish offers more helper functions:</b></dt> 

</dl> <ul> <li><b>prompt_login</b> to describe the user/hostname/container or <b>prompt_hostname</b> to describe just the host</li> <li><b>fish_is_root_user</b> to help with changing the symbol for root.</li> <li><b>fish_vcs_prompt</b> to show version control information (or <b>fish_git_prompt</b> / <b>fish_hg_prompt</b> / <b>fish_svn_prompt</b> to limit it to specific systems)</li>
</ul>
<ul> <li>You can add a right prompt by changing fish_right_prompt or a vi mode prompt by changing fish_mode_prompt.</li> <li></li>
</ul> <dl> 
<dt><b>Some prompts have interesting or advanced features</b></dt> 

</dl> <ul> <li>Add the time when the prompt was printed</li> <li>Show various integrations like python's venv</li> <li>Color the parts differently.</li>
</ul>
<p>You can look at fish's sample prompts for inspiration. Open up fish_config, find one you like and pick it. For example:</p> 
<pre>fish_config prompt show # &lt;- shows all the sample prompts
fish_config prompt choose disco # &lt;- this picks the &quot;disco&quot; prompt for this session
funced fish_prompt # &lt;- opens fish_prompt in your editor, and reloads it once the editor exits
</pre>
<h2>Author</h2>
<p>fish-shell developers</p> <h2>Copyright</h2>
<p>fish-shell developers</p>

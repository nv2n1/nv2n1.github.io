---
title: "fish-completions(1)"
name: "fish-completions"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fish-completions/"
description: "To specify a completion, use the complete command. complete takes as a parameter the name of the command to specify a completion for. For example, to add a completion for the program myprog (or myprog.exe on Cygwin/MSYS2), start the completion command with complete -c myprog ..."
---

<p>To specify a completion, use the <b>complete</b> command. <b>complete</b> takes as a parameter the name of the command to specify a completion for. For example, to add a completion for the program <b>myprog</b> (or <b>myprog.exe</b> on Cygwin/MSYS2), start the completion command with <b>complete -c myprog ...</b></p>
<p>For a complete description of the various switches accepted by the <b>complete</b> command, see the documentation for the complete builtin, or write <b>complete --help</b> inside the <b>fish</b> shell.</p>
<p>To provide a list of possible completions for myprog, use the <b>-a</b> switch. If <b>myprog</b> accepts the arguments start and stop, this can be specified as <b>complete -c myprog -a 'start stop'</b>. The argument to the <b>-a</b> switch is always a single string. At completion time, it will be tokenized on spaces and tabs, and variable expansion, command substitution and other forms of parameter expansion will take place:</p> 
<pre># If myprog can list the valid outputs with the list-outputs subcommand:
complete -c myprog -l output -a '(myprog list-outputs)'
</pre>
<p><b>fish</b> has a special syntax to support specifying switches accepted by a command. The switches <b>-s</b>, <b>-l</b> and <b>-o</b> are used to specify a short switch (single character, such as <b>-l</b>), a gnu style long switch (such as <b>--color</b>) and an old-style long switch (with one <b>-</b>, like <b>-shuffle</b>), respectively. If the command 'myprog' has an option that can be written as <b>-o</b> or <b>--output</b>, that is:</p> 
<pre>complete -c myprog -s o -l output
</pre>
<p>If this option takes an optional argument, you would also add <b>--argument</b> or <b>-a</b>, and give that the possible arguments:</p> 
<pre>complete -c myprog -s o -l output -a &quot;yes no&quot;
</pre>
<p>This offers the arguments &quot;yes&quot; and &quot;no&quot; for:</p> 
<pre>&gt; myprog -o&lt;TAB&gt;
&gt; myprog --output=&lt;TAB&gt;
</pre>
<p>By default, option arguments are <i>optional</i>, so the candidates are only offered directly attached like that, so they aren't given in this case:</p> 
<pre>&gt; myprog -o &lt;TAB&gt;
</pre>
<p>Usually options <i>require</i> a parameter, so you would give <b>--require-parameter</b> / <b>-r</b>:</p> 
<pre>complete -c myprog -s o -l output -ra &quot;yes no&quot;
</pre>
<p>which offers yes/no in these cases:</p> 
<pre>&gt; myprog -o&lt;TAB&gt;
&gt; myprog --output=&lt;TAB&gt;
&gt; myprog -o &lt;TAB&gt;
&gt; myprog --output &lt;TAB&gt;
</pre>
<p>fish will also offer files by default, in addition to the arguments you specified. You would either inhibit file completion for a single option:</p> 
<pre>complete -c myprog -s o -l output --no-files -ra &quot;yes no&quot;
</pre>
<p>or with a specific condition:</p> 
<pre>complete -c myprog -f --condition '__fish_seen_subcommand_from somesubcommand'
</pre>
<p>or you can disable file completions globally for the command:</p> 
<pre>complete -c myprog -f
</pre>
<p>If you have disabled them globally, you can enable them just for a specific condition or option with the <b>--force-files</b> / <b>-F</b> option:</p> 
<pre># Disable files by default
complete -c myprog -f
# but reenable them for --config-file
complete -c myprog -l config-file --force-files -r
</pre>
<p>As a more comprehensive example, here's a commented excerpt of the completions for systemd's <b>timedatectl</b>:</p> 
<pre># All subcommands that timedatectl knows - this is useful for later.
set -l commands status set-time set-timezone list-timezones set-local-rtc set-ntp
# Disable file completions for the entire command
# because it does not take files anywhere
# Note that this can be undone by using &quot;-F&quot;.
#
# File completions also need to be disabled
# if you want to have more control over what files are offered
# (e.g. just directories, or just files ending in &quot;.mp3&quot;).
complete -c timedatectl -f
# This line offers the subcommands
# -&quot;status&quot;,
# -&quot;set-timezone&quot;,
# -&quot;set-time&quot;
# -&quot;list-timezones&quot;
# if no subcommand has been given so far.
#
# The `-n`/`--condition` option takes script as a string, which it executes.
# If it returns true, the completion is offered.
# Here the condition is the `__fish_seen_subcommand_from` helper function.
# It returns true if any of the given commands is used on the commandline,
# as determined by a simple heuristic.
# For more complex uses, you can write your own function.
# See e.g. the git completions for an example.
#
complete -c timedatectl -n &quot;not __fish_seen_subcommand_from $commands&quot; \
    -a &quot;status set-time set-timezone list-timezones&quot;
# If the &quot;set-timezone&quot; subcommand is used,
# offer the output of `timedatectl list-timezones` as completions.
# Each line of output is used as a separate candidate,
# and anything after a tab is taken as the description.
# It's often useful to transform command output with `string` into that form.
complete -c timedatectl -n &quot;__fish_seen_subcommand_from set-timezone&quot; \
    -a &quot;(timedatectl list-timezones)&quot;
# Completion candidates can also be described via `-d`,
# which is useful if the description is constant.
# Try to keep these short, because that means the user gets to see more at once.
complete -c timedatectl -n &quot;not __fish_seen_subcommand_from $commands&quot; \
    -a &quot;set-local-rtc&quot; -d &quot;Maintain RTC in local time&quot;
# We can also limit options to certain subcommands by using conditions.
complete -c timedatectl -n &quot;__fish_seen_subcommand_from set-local-rtc&quot; \
    -l adjust-system-clock -d 'Synchronize system clock from the RTC'
# These are simple options that can be used everywhere.
complete -c timedatectl -s h -l help -d 'Print a short help text and exit'
complete -c timedatectl -l version -d 'Print a short version string and exit'
complete -c timedatectl -l no-pager -d 'Do not pipe output into a pager'
</pre>
<p>For examples of how to write your own completions, study <b>share/completions</b> in the fish-shell source tree.</p> <h2>USEFUL FUNCTIONS FOR WRITING COMPLETIONS</h2>
<p><b>fish</b> ships with several functions that may be useful when writing command-specific completions. Most of these function names begin with the string <b>__fish_</b>. Such functions are internal to <b>fish</b> and their name and interface may change in future fish versions. A few of these functions are described here.</p>
<p>Functions beginning with the string <b>__fish_print_</b> print a newline separated list of strings. For example, <b>__fish_print_filesystems</b> prints a list of all known file systems. Functions beginning with <b>__fish_complete_</b> print out a newline separated list of completions with descriptions. The description is separated from the completion by a tab character.</p> <ul> <li><b>__fish_complete_directories STRING DESCRIPTION</b> performs path completion on STRING, allowing only directories, and giving them the description DESCRIPTION.</li> <li><b>__fish_complete_path STRING DESCRIPTION</b> performs path completion on STRING, giving them the description DESCRIPTION.</li> <li><b>__fish_complete_groups</b> prints a list of all user groups with the groups members as description.</li> <li><b>__fish_complete_pids</b> prints a list of all processes IDs with the command name as description.</li> <li><b>__fish_complete_suffix SUFFIX</b> performs file completion but sorts files ending in SUFFIX first. This is useful in conjunction with <b>complete --keep-order</b>.</li> <li><b>__fish_complete_users</b> prints a list of all users with their full name as description.</li> <li><b>__fish_print_filesystems</b> prints a list of all known file systems. Currently, this is a static list, and not dependent on what file systems the host operating system actually understands.</li> <li><b>__fish_print_hostnames</b> prints a list of all known hostnames. This function searches the fstab for nfs servers, ssh for known hosts and checks the <b>/etc/hosts</b> file.</li> <li><b>__fish_print_interfaces</b> prints a list of all known network interfaces.</li>
</ul><h2>WHERE TO PUT COMPLETIONS</h2>
<p>Completions can be defined on the commandline or in a configuration file, but they can also be automatically loaded. fish automatically searches through any directories in the list variable <b>$fish_complete_path</b>, and any completions defined are automatically loaded when needed. A completion file must have a filename consisting of the name of the command to complete and the suffix <b>.fish</b>.</p>
<p>By default, fish searches the following for completions, using the first available file that it finds:</p> <ul> <li>A directory for end-users to keep their own completions, usually <b>~/.config/fish/completions</b> (controlled by the <b>XDG_CONFIG_HOME</b> environment variable);</li> <li>A directory for systems administrators to install completions for all users on the system, usually <b>/etc/fish/completions</b>;</li> <li>A user-specified directory for third-party vendor completions, usually <b>~/.local/share/fish/vendor_completions.d</b> (controlled by the <b>XDG_DATA_HOME</b> environment variable);</li> <li>A directory for third-party software vendors to ship their own completions for their software, usually <b>/usr/share/fish/vendor_completions.d</b>;</li> <li>The completions shipped with fish, which are stored in the fish program and can be seen with <b>status list-files</b>; and</li> <li>Completions automatically generated from the operating system's manual, usually stored in <b>~/.cache/fish/generated_completions</b> (controlled by <b>XDG_CACHE_HOME</b> environment variable).</li>
</ul><p>These paths are controlled by parameters set at build, install, or run time, and may vary from the defaults listed above.</p>
<p>This wide search may be confusing. If you are unsure, your completions probably belong in <b>~/.config/fish/completions</b>.</p>
<p>If you have written new completions for a common Unix command, please consider sharing your work by submitting it via the instructions in Further help and development.</p>
<p>If you are developing another program and would like to ship completions with your program, install them to the &quot;vendor&quot; completions directory. As this path may vary from system to system, the <b>pkgconfig</b> framework should be used to discover this path with the output of <b>pkg-config --variable completionsdir fish</b>.</p> <h2>Author</h2>
<p>fish-shell developers</p> <h2>Copyright</h2>
<p>fish-shell developers</p>

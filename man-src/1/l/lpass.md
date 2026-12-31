---

title: "lpass(1)"
name: "lpass"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lpass/"
description: "lpass – command line interface for LastPass"
---

<p>lpass – command line interface for LastPass</p> <h2>SYNOPSIS</h2>
<pre><code>lpass [ --version, -v | --help, -h ]
lpass &lt;subcommand&gt; [&lt;args&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><i>lpass</i> is a simple command line interface to LastPass. It is comprised of several subcommands:</p>
 <pre>lpass <b>login</b> [--trust] [--plaintext-key [--force, -f]] [--color=auto|never|always] USERNAME
lpass <b>logout</b> [--force, -f] [--color=auto|never|always]
lpass <b>passwd</b>
lpass <b>show</b> [--sync=auto|now|no] [--clip, -c] [--quiet, -q] [--expand-multi, -x] [--json, -j] [--all|--username|--password|--url|--notes|--field=FIELD|--id|--name|--attach=ATTACHID] [--basic-regexp, -G|--fixed-strings, -F] [--color=auto|never|always] {NAME|UNIQUEID}*
lpass <b>ls</b> [--sync=auto|now|no] [--long, -l] [-m] [-u] [--color=auto|never|always] [GROUP]
lpass <b>mv</b> [--sync=auto|now|no] [--color=auto|never|always] {UNIQUENAME|UNIQUEID} GROUP
lpass <b>add</b> [--sync=auto|now|no] [--non-interactive] {--name|--username, -u|--password, -p|--url|--notes|--field=FIELD|--note-type=NOTETYPE} [--color=auto|never|always] {NAME|UNIQUEID}
lpass <b>edit</b> [--sync=auto|now|no] [--non-interactive] {--name|--username, -u|--password, -p|--url|--notes|--field=FIELD} [--color=auto|never|always] {NAME|UNIQUEID}
lpass <b>generate</b> [--sync=auto|now|no] [--clip, -c] [--username=USERNAME] [--url=URL] [--no-symbols] [--color=auto|never|always] {NAME|UNIQUEID} LENGTH
lpass <b>duplicate</b> [--sync=auto|now|no] [--color=auto|never|always] {UNIQUENAME|UNIQUEID}
lpass <b>rm</b> [--sync=auto|now|no] [--color=auto|never|always] {UNIQUENAME|UNIQUEID}
lpass <b>status</b> [--quiet, -q] [--color=auto|never|always]
lpass <b>sync</b> [--background, -b] [--color=auto|never|always]
lpass <b>import</b> [--sync=auto|now|no] [--keep-dupes] [FILENAME]
lpass <b>export</b> [--sync=auto|now|no] [--color=auto|never|always] [--fields=FIELDLIST]
lpass <b>share</b> <b>userls</b> SHARE
lpass <b>share</b> <b>useradd</b> [--read-only=[true|false]] [--hidden=[true|false]] [--admin=[true|false]] SHARE USERNAME
lpass <b>share</b> <b>usermod</b> [--read-only=[true|false]] [--hidden=[true|false]] [--admin=[true|false]] SHARE USERNAME
lpass <b>share</b> <b>userdel</b> SHARE USERNAME
lpass <b>share</b> <b>create</b> SHARE
lpass <b>share</b> <b>rm</b> SHARE
lpass <b>share</b> <b>limit</b> [--deny|--allow] [--add|--rm|--clear] SHARE USERNAME [sites]</pre> <h3>Synchronization</h3>
<p>The <i>--sync</i> options control when the current operation involves a synchronization with the server. If <i>now</i> is set, and the command makes a change, the change is synchronized before the command exits. If <i>now</i> is set, and the command displays a value, the local cache is synchronized before the value is shown. If <i>now</i> is set, and the command is otherwise successful, but synchronization fails, the command will return an error. If <i>auto</i> is set, and the command makes a change, the change is synchronized to the server in the background. If <i>auto</i> is set, and the command displays a value, the local cache is synchronized before the value is shown only if the local cache is more than 5 seconds (or <i>LPASS_AUTO_SYNC_TIME</i> seconds, if set) old. If <i>no</i> is set, the command will not interact with the server, unless there is a current upload queue being processed. Any local changes that are not synchronized with the server will exist in a queue of timestamped requests which will be synchronized on the next occurring synchronization.</p>
<p>The <i>sync</i> command forces a synchronization of the local cache with the LastPass servers, and does not exit until the local cache is synchronized or until an error occurs. Alternatively, if <i>--background</i> is specified, the synchronization occurs in a daemonized process.</p> <h3>Agent</h3>
<p>An agent process will be spawned in the background on a first successful command, and all subsequent commands will use the agent for decryption, instead of asking a user for a password. The agent will quit after one hour, unless the <i>LPASS_AGENT_TIMEOUT</i> environment variable is set to an alternative number of seconds in which to quit, or 0 to never quit. If the environment variable <i>LPASS_AGENT_DISABLE</i> is set to 1, the agent will not be used.</p> <h3>Password Entry</h3>
<p>The <b>pinentry</b> program, part of <b><a href="/docs/linux/man/1-gpg2/">gpg2</a></b>(1), may be used for inputting passwords if it is installed. A custom path to the <b>pinentry</b> program can be provided by the <i>LPASS_PINENTRY</i> environment variable.</p>
<p>If <b>pinentry</b> program is unavailable, or if the <i>LPASS_DISABLE_PINENTRY</i> environment variable is set to 1, passwords will be read from standard input and a prompt will be displayed on standard error.</p>
<p>The program used for inputting passwords may also be configured by setting the <i>LPASS_ASKPASS</i> environment variable. <i>LPASS_ASKPASS</i> is expected to be a binary that produces a prompt using its first command-line argument, and outputs the entered password to standard out. ssh-askpass implements this protocol, as does the following shell script:</p>
 <pre>#!/bin/bash
echo -n &quot;$*: &quot; &gt;/dev/stderr
stty -echo
read answer
stty echo
echo $answer</pre> <h3>Entry Specification</h3>
<p>Commands that take a <i>UNIQUENAME</i> will fail if the provided name is used multiple times, and return an error. Commands may alternatively take a <i>UNIQUEID</i>, which will be the integer <i>ID</i> provided by LastPass for identifying entries uniquely. Commands that take either a <i>NAME</i> or a <i>UNIQUEID</i> will create a new entry if a <i>NAME</i> is specified and otherwise overwrite an existing entry if <i>UNIQUEID</i> is specified.</p> <h3>Logging In</h3>
<p>The <i>login</i> subcommand will initialize a local cache and configuration folder, then attempt to authenticate itself with the LastPass servers, using the provided command line credentials or by interactively prompting (in the case of multifactor or an unprovided password). The <i>--trust</i> option will cause subsequent logins to not require multifactor authentication. If the <i>--plaintext-key</i> option is specified, the decryption key will be saved to the hard disk in plaintext. Please note that use of this option is discouraged except in limited situations, as it greatly decreases the security of data.</p>
<p>The <i>logout</i> subcommand will remove the local cache and stored encryption keys. It will prompt the user to confirm, unless <i>--force</i> is specified.</p>
<p>The <i>passwd</i> subcommand may be used to change your LastPass password: it will prompt for the old and new password and then re-encrypt all records with the newly derived key.</p> <h3>Viewing</h3>
<p>The <i>show</i> subcommand will display a password or selected field.</p>
<p>By default, the site you specify with the <i>show</i> subcommand must <b>exactly</b> match the name of the site. If the <i>--fixed-strings</i> or <i>-F</i> option is set, then the <i>show</i> subcommand will find a site containing that <b>exact</b> substring; if the <i>--basic-regexp</i> or <i>-G</i> option is set, then the <i>show</i> subcommand will find a site matching a case-insensitive regular expression.</p>
<p>By default if your <i>show</i> subcommand matches more than one site, then the <i>show</i> subcommand will generate a warning and display the names of matching sites but no other information. The <i>--expand-multi</i> or <i>-x</i> option will instead show the requested information from all of the matching sites.</p>
<p>The <i>ls</i> subcommand will list names in groups in a tree structure. If the <i>--long</i> or <i>-l</i> option is set, then also list the last modification time. The <i>-u</i> option may be passed to show the last use (last touch) time instead, if available. Both times are in GMT.</p>
<p>Passing <i>--json</i> to <i>show</i> will generate json output instead of human-readable text.</p>
<p>In addition to using the built-in formats, both <i>show</i> and <i>ls</i> subcommands support printf-style format strings by using the <i>--format</i> option with the following placeholders:</p>

<p>•%ai: account id</p>

<p>•%an: account name</p>

<p>•%aN: account name including path</p>

<p>•%au: account user</p>

<p>•%ap: account password</p>

<p>•%am: account modification time</p>

<p>•%aU: account last touch time</p>

<p>•%as: account share name</p>

<p>•%ag: account group name</p>

<p>•%al: account URL</p>

<p>•%fn: field name (for <i>show</i>)</p>

<p>•%fv: field value (for <i>show</i>)</p>
<p>A slash can be added between the <i>%</i> and the placeholder to indicate that a slash should be appended, only if the printed value is expanded to a non-empty string. For example, this command will properly show the full path to an account: lpass ls --format=&quot;%/as%/ag%an&quot;.</p> <h3>Modifying</h3>
<p>The <i>edit</i> subcommand will edit the selected field. If <i>--non-interactive</i> is not set, the selected field will be edited using <i>EDITOR</i>; otherwise the command will accept data until EOF or, unless the notes field is being edited, the first new line. Please note that when editing interactively, the contents of the field may be saved on disk in tmp files or in editor swap files, depending on your system configuration.</p>
<p>The <i>generate</i> subcommand will create a randomly generated password for the chosen key name, and optionally add a url and username while inserting the generated password.</p>
<p>The <i>rm</i> command will remove the specified entry, and the <i>duplicate</i> command will create a duplicate entry of the one specified, but with a different <i>ID</i>.</p> <h3>Backup</h3>
<p>The <i>export</i> subcommand will dump all account information including passwords to stdout (unencrypted) in CSV format. The optional <i>--fields=FIELDLIST</i> argument may contain a comma-separated subset of the following fields:</p>
 <pre>id, url, username, password, extra, name, fav, id, grouping, group,
fullname, last_touch, last_modified_gmt, attachpresent</pre> <p>The <i>import</i> subcommand does the reverse: accounts from an unencrypted CSV file are uploaded to the server.</p>
<p>It is recommended that such backups be encrypted at rest, for example by piping to and from gpg.</p> <h3>Shared Folder Commands</h3>
<p>The <i>share</i> command and its accompanying subcommands can be used to manipulate shared folders, if available to the (enterprise or premium) user. The <i>userls</i>, <i>useradd</i>, <i>usermod</i>, and <i>userdel</i> subcommands may be used to query and modify membership of the shared folder, while the <i>create</i> and <i>rm</i> share subcommands may be used to add new, or delete existing shared folders. The normal <i>generate</i> and <i>edit</i> commands may be used to edit accounts within the shared folder.</p>
<p>The <i>share limit</i> command may be used to manipulate account access lists on the share for a specific user. Running with no arguments will display the current access levels for a user. The <i>--add</i>, <i>--rm</i>, and <i>--clear</i> options may be used to add to, remove from, or reset the list. Passing <i>--allow</i> or <i>--deny</i> will make the list a whitelist or blacklist, respectively.</p> <h3>Clipboard</h3>
<p>Commands that take a <i>-c</i> or <i>--clip</i> option will copy the output to the clipboard, using <b><a href="/docs/linux/man/1-xclip/">xclip</a></b>(1) or <b>xsel</b>(1) on X11-based systems, <b>pbcopy</b>(1) on OSX, or <b>putclip</b> on Cygwin. The command to be used can be overridden by specifying the LPASS_CLIPBOARD_COMMAND environment variable.</p> <h3>Color Output</h3>
<p>The <i>--color</i> option controls colored output to the terminal. By default, commands will use <i>--color=auto</i>, in which color output is used unless the output is not a tty (for example, when passed to a pipe or file). If <i>always</i> is used, colors are produced regardless of the output detection. If <i>never</i> is used, no color escape sequences are emitted.</p> <h3>Configuration</h3>
<p><i>lpass</i> stores configuration in the following locations, in descending order of precedence:</p>

<p>•The directory <i>$LPASS_HOME</i>, if set</p>

<p>•<i>$XDG_CONFIG_HOME/lpass</i>, <i>$XDG_DATA_HOME/lpass</i>, and <i>$XDG_RUNTIME_DIR/lpass</i> (or equivalent defaults), if at least <i>$XDG_RUNTIME_DIR</i> is set</p>

<p>•<i>$HOME/.lpass</i></p>
<p>All configuration may be specified via environment variables. Alternatively, a set of environment variable overrides may be specified in <i>$LPASS_HOME/env</i> in the form of:</p>
 <pre>VARIABLE1=VALUE1
VARIABLE2=VALUE2
...</pre> <h3>Aliases</h3>
<p>Default options can be specified for any command by creating command aliases. Command aliases are stored in the configuration directory (see previous section) with files named <i>alias.</i><i></i><b>command</b>. For example, to force the <i>ls</i> subcommand to never use color, make an <i>alias.ls</i> file with the appropriate option:</p>
 <pre>echo 'ls --color=never' &gt; ~/.config/lpass/alias.ls</pre> <p>Similarly, new subcommands can be created based on built-in subcommands with options. Thus,</p>
 <pre>echo 'show --password -c' &gt; ~/.config/lpass/alias.passclip</pre> <p>would create a <i>passclip</i> subcommand that copies your password onto the clipboard.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables may be used for configuration as described in the section above:</p>

<p>•<i>LPASS_HOME</i></p>

<p>•<i>LPASS_AUTO_SYNC_TIME</i></p>

<p>•<i>LPASS_AGENT_TIMEOUT</i></p>

<p>•<i>LPASS_AGENT_DISABLE</i></p>

<p>•<i>LPASS_PINENTRY</i></p>

<p>•<i>LPASS_DISABLE_PINENTRY</i></p>

<p>•<i>LPASS_ASKPASS</i></p>

<p>•<i>LPASS_CLIPBOARD_COMMAND</i></p> <h2>EXAMPLES</h2>
<p>In the following examples, &quot;$&quot; indicates a shell prompt while &quot;#&quot; indicates a comment.</p>
 <pre># login, generate and retrieve a new password
$ lpass login user@example.com
$ lpass generate work/email 20
G&lt;/Czo4*c;A+g;KIHkO-
$ lpass ls work
work
    email [id: 140613939481239829]
$ lpass show -p email
G&lt;/Czo4*c;A+g;KIHkO-
# Copy password to clipboard
$ lpass show -cp email
# Add a new secure note
$ lpass add --note-type=ssn info/my-ssn
# (editor shows a template file; fill in and save)
Name: info/my-ssn
NoteType: Social Security
Name: My Name Goes Here
Number: 123-45-6789
Notes:    # Add notes below this line
Any notes I want to save go here.
~
~
$ lpass show my-ssn
info/my-ssn [id: 0]
Number: 123-45-6789
Name: My Name Goes Here
NoteType: Social Security
Notes:
Any notes I want to save go here.
# Display a secure note attachment
$ lpass show my-secure-note
info/my-secure-note [id: 1426405543365295118]
URL: http://sn
att-1426405543365295118-94690: travel-flight.pdf
$ lpass show my-secure-note --attach att-1426405543365295118-94690
&quot;travel-flight.pdf&quot; is a binary file, print it anyway (or save)?  [y/n/S] s
Wrote 122864 bytes to &quot;travel-flight.pdf&quot;
# Display secure note attachment to standard output
$ lpass show my-secure-note --attach att-1426405543365295118-94690 --quiet
[... binary data on stdout ...]
# Add an account non-interactively by creating the proper template
printf &quot;Username: wizard97\nPassword: vJwhFfBBtn8hj4&quot; | \
    lpass add Facebook --non-interactive</pre>

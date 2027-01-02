---
title: "please.ini(5)"
name: "please-ini"
section: "5"
letter: "p"
url: "/docs/linux/man/5-please-ini/"
description: "please.ini – configuration file for access"
---

<p>please.ini – configuration file for access</p> <h2>DESCRIPTION</h2>
<p>The <b>please.ini</b> file contains one or more <b>[sections]</b> that hold ACL for users of the <b>please</b> and <b>pleaseedit</b> programs.</p>
<p>please.ini is an ini file, sections can be named with a short description of what the section provides. You may then find this helpful when listing rights with <b>please</b> <b>-l</b>.</p>
<p>Rules are read and applied in the order they are presented in the configuration file. For example, if the user matches a permit rule to run a command in an early section, but in a later section matches criteria for a deny and no further matches, then the user will not be permitted to run that command. The last match wins.</p>
<p>The properties permitted are described below and should appear at most once per section. If a property is used more than once in a section, the last one will be used.</p> <h2>SECTION OPTIONS</h2>
<dl> 
<dt><b>[section-name]</b></dt> 
<dd>section name, shown in list mode</dd> 
<dt><b>include=[file]</b></dt> 
<dd>read ini file, and continue to next section</dd> 
<dt><b>includedir=[directory]</b></dt> 
<dd>read .ini files in directory, and continue to next section, if the directory does not exist config parse will fail</dd>
</dl>
<p>Sections with a name starting <b>default</b> will retain match actions including implicit <b>permit</b>, therefore setting <b>permit=false</b> in the default block and <b>permit=true</b> elsewhere is advised.</p> <h2>MATCHES</h2>
<dl> 
<dt><b>name=[regex]</b></dt> 
<dd>mandatory, the user or <b>group</b> (see below) to match against</dd> 
<dt><b>target=[regex]</b></dt> 
<dd>user to execute or list as, defaults to <b>root</b></dd> 
<dt><b>target_group=[regex]</b></dt> 
<dd>requires that the user runs with <b>--group</b> to run or edit with the match</dd> 
<dt><b>rule=[regex]</b></dt> 
<dd>the regular expression that the command or edit path matches against, defaults to ^$</dd> 
<dt><b>notbefore=[YYYYmmdd|YYYYmmddHHMMSS]</b></dt> 
<dd>will add HHMMSS as 00:00:00 to the date if not given, defaults to never</dd> 
<dt><b>notafter=[YYYYmmdd|YYYYmmddHHMMSS]</b></dt> 
<dd>will add 23:59:59 to the date if not given, defaults to never</dd> 
<dt><b>datematch=[Day dd Mon HH:MM:SS UTC YYYY]</b></dt> 
<dd>regex to match a date string with</dd> 
<dt><b>type=[edit/run/list]</b></dt> 
<dd>this section’s mode behaviour, defaults to <b>run</b>, edit = <b>pleaseedit</b> entry, list = user access rights listing</dd> 
<dt><b>group=[true|false]</b></dt> 
<dd>defaults to false, when true, the <b>name</b> (above) refers to a group rather than a user</dd> 
<dt><b>hostname=[regex]</b></dt> 
<dd>permitted hostnames where this may apply. A hostname defined as <b>any</b> or <b>localhost</b> will always match. Defaults to localhost</dd> 
<dt><b>dir=[regex]</b></dt> 
<dd>permitted directories to run within</dd> 
<dt><b>permit_env=[regex]</b></dt> 
<dd>allow environments that match <b>regex</b> to optionally pass through</dd> 
<dt><b>search_path=[string]</b></dt> 
<dd>configure a <b>:</b> separated directory list to locate the binary to execute, does not configure a <b>PATH</b> environment and is searched as the user running <b>please</b>, not as the <b>target</b> user (no plans to change that at present)</dd>
</dl>
<p><b>regex</b> is a regular expression, <b>%{USER}</b> will expand to the user who is currently running please, <b>%{HOSTNAME}</b> expands to the hostname. See below for examples. Other <b>%{}</b> expansions may be added at a later date.</p>
<p>Spaces within arguments will be substituted as <b>`\ '</b> (backslash space). Use <b>^/bin/echo hello\\ world$</b> to match <b>/bin/echo “hello world”</b>, note that <b>\</b> is a regex escape character so it must be escaped, therefore matching a space becomes <b>`\\ '</b> (backslash backslash space).</p>
<p>To match a <b>\</b> (backslash), the hex code <b>\x5c</b> can be used.</p>
<p>To match the string <b>%{USER}</b>, the sequence <b>\x25\{USER\}</b> can be used.</p>
<p>Rules starting <b>exact</b> are string matches and not <b>regex</b> processed and take precedence over <b>regex</b> matches.</p>
<dl> 
<dt><b>exact_name=[string]</b></dt> 
<dd>only permit a user/group name that matches exactly</dd> 
<dt><b>exact_hostname=[string]</b></dt> 
<dd>only permit a hostname that matches exactly</dd> 
<dt><b>exact_target=[string]</b></dt> 
<dd>only permit a target that matches exactly</dd> 
<dt><b>exact_target_group=[groupname]</b></dt> 
<dd>requires that the user runs with <b>--group</b> to run or edit as <b>groupname</b></dd> 
<dt><b>exact_rule=[string]</b></dt> 
<dd>only permit a command rule that matches exactly</dd> 
<dt><b>exact_dir=[string]</b></dt> 
<dd>only permit a dir that matches exactly</dd>
</dl> <h2>ACTIONS</h2>
<dl> 
<dt><b>permit=[true|false]</b></dt> 
<dd>permit or disallow the entry, defaults to true</dd> 
<dt><b>require_pass=[true|false]</b></dt> 
<dd>if entry matches, require a password, defaults to true</dd> 
<dt><b>timeout=[number]</b></dt> 
<dd>length of timeout in whole seconds to wait for password input</dd> 
<dt><b>last=[true|false]</b></dt> 
<dd>if true, stop processing when entry is matched, defaults to false</dd> 
<dt><b>reason=[true|false|regex]</b></dt> 
<dd>require a reason for execution/edit. If reason is <b>true</b> then any reason will satisfy. Any string other than <b>true</b> or <b>false</b> will be treated as a regex match. Defaults to false</dd> 
<dt><b>token_timeout=[number]</b></dt> 
<dd>length of timeout for token authentication in whole seconds (default 600)</dd> 
<dt><b>syslog=[true|false]</b></dt> 
<dd>log this activity to syslog, defaults to true</dd> 
<dt><b>env_assign.[key]=[value]</b></dt> 
<dd>assign <b>value</b> to environment <b>key</b></dd> 
<dt><b>editmode=[octal mode|keep]</b></dt> 
<dd>(<b>type=edit</b>) set the file mode bits on replacement file to octal mode. When set to <b>keep</b> use the existing file mode. If the file is not present, or mode is not declared, then mode falls back to 0600. If there is a file present, then the mode is read and used just prior to file rename</dd> 
<dt><b>exitcmd=[program]</b></dt> 
<dd>(<b>type=edit</b>) run program after editor exits as the target user, if exit is zero, continue with file replacement. <b>%{NEW}</b> and <b>%{OLD}</b> placeholders expand to new and old edit files</dd>
</dl> <h2>EXAMPLES</h2>
<p>To allow all commands, you can use a greedy match (<b>^.*$</b>). You should reduce this to the set of acceptable commands though.</p>
<dl> 
 
<dd> <pre>[user_jim_root]
name = jim
target = root
rule = ^.*$
    </pre> </dd>
</dl>
<p>If you wish to permit a user to view another’s command set, then you may do this using <b>type=list</b> (<b>run</b> by default). To list another user, they must match the <b>target</b> regex.</p>
<dl> 
 
<dd> <pre>[user_jim_list_root]
name = jim
type = list
target = root
    </pre> </dd>
</dl>
<p><b>type</b> may also be <b>edit</b> if you wish to permit a file edit with <b>pleaseedit</b>.</p>
<dl> 
 
<dd> <pre>[user_jim_edit_hosts]
name = jim
type = edit
target = root
rule = ^/etc/hosts$
editmode = 644
    </pre> </dd>
</dl>
<p>Naming sections should help later when listing permissions.</p>
<p>Below, user <b>mandy</b> may run <b>du</b> without needing a password, but must enter her password for a <b>bash</b> running as root:</p>
<dl> 
 
<dd> <pre>[mandy_du]
name = mandy
rule = ^(/usr)?/bin/du .*$
require_pass = false
[mandy_some]
name = mandy
rule = ^(/usr)?/bin/bash$
require_pass = true
    </pre> </dd>
</dl>
<p>The rule <b>regex</b> can include repetitions. To permit running <b>wc</b> to count the lines in the log files (we don’t know how many there are) in <b>/var/log</b>. This sort of regex will allow multiple instances of a <b>()</b> group with <b>+</b>, which is used to define the character class <b>[a-zA-Z0-9-]+</b>, the numeric class <b></b> and the group near the end of the line. In other words, multiple instances of files in <b>/var/log</b> that may end in common log rotate forms <b>-YYYYMMDD</b> or <b>.N</b>.</p>
<p>This will permit commands such as the following, note how for efficiency find will combine arguments with <b>+</b> into fewer invocations. <b>xargs</b> could have been used in place of <b>find</b>.</p>
<dl> 
 
<dd> <pre>$ find /var/log -type f -exec please /usr/bin/wc {} \+
    </pre> </dd>
</dl>
<p>Here is a sample for the above scenario:</p>
<dl> 
 
<dd> <pre>[user_jim_root_wc]
name = jim
target = root
permit = true
rule = ^/usr/bin/wc (/var/log/[a-zA-Z0-9-]+(\.\d+)?(\s)?)+$
    </pre> </dd>
</dl>
<p>User jim may only start or stop a docker container:</p>
<dl> 
 
<dd> <pre>[user_jim_root_docker]
name = jim
target = root
permit = true
rule = ^/usr/bin/docker (start|stop) \S+
    </pre> </dd>
</dl>
<p>User ben may only edit <b>/etc/fstab</b>, and afterwards check the fstab file:</p>
<dl> 
 
<dd> <pre>[ben_fstab]
name = ben
target = root
permit = true
type = edit
editmode = 644
rule = ^/etc/fstab$
exitcmd = /bin/findmnt --verify --tab-file %{NEW}
    </pre> </dd>
</dl>
<p>User ben may list only users <b>eng</b>, <b>net</b> and <b>dba</b>:</p>
<dl> 
 
<dd> <pre>[ben_ops]
name = ben
permit = true
type = list
target = ^(eng|net|dba)ops$
    </pre> </dd>
</dl>
<p>All users may list their own permissions. You may or may not wish to do this if you consider permitting a view of the rules to be a security risk.</p>
<dl> 
 
<dd> <pre>[list_own]
name = ^%{USER}$
permit = true
type = list
target = ^%{USER}$
    </pre> </dd>
</dl> <h2>DEFAULT SECTION</h2>
<p>Sections that are named starting with <b>default</b> retain their actions, which can be useful for turning off <b>syslog</b> or setting a <b>token_timeout</b> globally, for example, but they will retain <b>permit</b> which implicitly is <b>true</b>, it is therefore sensible to negate this (setting <b>permit=false</b>) and set <b>permit=true</b> in subsequent sections as needed.</p>
<dl> 
 
<dd> <pre>[default:nosyslog]
name = .*
rule = .*
require_pass = false
syslog = false
permit = false
token_timeout = 1800
[mailusers]
name = mailadm
group = true
rule = ^/usr/sbin/postcat$
require_pass = true
permit = true
    </pre> </dd>
</dl> <h2>EXITCMD</h2>
<p>When the user completes their edit, and the editor exits cleanly, if <b>exitcmd</b> is included then this program will run as the target user. If the program also exits cleanly then the temporary edit will be copied to the destination.</p>
<p><b>%{OLD}</b> and <b>%{NEW}</b> will expand to the old (existing source) file and edit candidate, respectively. To verify a file edit, <b>ben</b>’s entry to check <b>/etc/hosts</b> after clean exit could look like this:</p>
<dl> 
 
<dd> <pre>[ben_ops]
name = ben
permit = true
type = edit
editmode = 644
rule = ^/etc/hosts$
exitcmd = /usr/local/bin/check_hosts %{OLD} %{NEW}
    </pre> </dd>
</dl>
<p><b>/usr/local/bin/check_hosts</b> takes two arguments, the original file as the first argument and the modify candidate as the second argument. If <b>check_hosts</b> terminates zero, then the edit is considered clean and the original file is replaced with the candidate. Otherwise the edit file is not copied and is left, <b>pleaseedit</b> will exit with the return value from <b>check_hosts</b>.</p>
<p>A common <b>exitcmd</b> is to check the validity of <b>please.ini</b>, shown below. This permits members of the <b>admin</b> group to edit <b>/etc/please.ini</b> if they provide a reason (<b>-r</b>). Upon clean exit from the editor the tmp file will be syntax checked.</p>
<dl> 
 
<dd> <pre>[please_ini]
name = admins
group = true
reason = true
rule = /etc/please.ini
type = edit
editmode = 600
exitcmd = /usr/bin/please -c %{NEW}
    </pre> </dd>
</dl> <h2>DATED RANGES</h2>
<p>For large environments it is not unusual for a third party to require access during a short time frame for debugging. To accommodate this there are the <b>notbefore</b> and <b>notafter</b> time brackets. These can be either <b>YYYYmmdd</b> or <b>YYYYmmddHHMMSS</b>.</p>
<p>The whole day is considered when using the shorter date form of <b>YYYYmmdd</b>.</p>
<p>Many enterprises may wish to permit periods of access to a user for a limited time only, even if that individual is considered to have a permanent role.</p>
<p>User joker can do what they want as root on 1st April 2021:</p>
<dl> 
 
<dd> <pre>[joker_april_first]
name = joker
target = root
permit = true
notbefore = 20210401
notafter = 20210401
rule = ^/bin/bash
    </pre> </dd>
</dl> <h2>DATEMATCHES</h2>
<p><b>datematch</b> matches against the date string <b>Day dd mon</b> <b>HH:MM:SS UTC Year</b>. This enables calendar style date matches.</p>
<p>Note that the day of the month (<b>dd</b>) will be padded with spaces if less than two characters wide.</p>
<p>You can permit a group of users to run <b>/usr/local/housekeeping/</b> scripts every Monday:</p>
<dl> 
 
<dd> <pre>[l2_housekeeping]
name = l2users
group = true
target = root
permit = true
rule = /usr/local/housekeeping/tidy_(logs|images|mail)
datematch = ^Mon\s+.*
    </pre> </dd>
</dl> <h2>REASONS</h2>
<p>When <b>reason=true</b>, a user must pass a reason with the <b>-r</b> option to <b>please</b> and <b>pleaseedit</b>. Some organisations may prefer a reason to be logged when a command is executed. This can be helpful for some situations where something such as <b>mkfs</b> or <b>useradd</b> might be preferable to be logged against a ticket.</p>
<dl> 
 
<dd> <pre>[l2_user_admin]
name = l2users
group = true
target = root
permit = true
reason = true
rule = ^/usr/sbin/useradd -m \w+$
    </pre> </dd>
</dl>
<p>Or, if tickets have a known prefix:</p>
<dl> 
 
<dd> <pre>reason = .*(bug|incident|ticket|change)\d+.*
    </pre> </dd>
</dl>
<p>Perhaps you want to add a mini molly-guard where the hostname must appear in the reason:</p>
<dl> 
 
<dd> <pre>[user_poweroff]
name = l2users
group = true
rule = (/usr)?/s?bin/(shutdown( -h now)?|poweroff|reboot)
require_pass = true
reason = .*%{HOSTNAME}.*
    </pre> </dd>
</dl> <h2>DIR</h2>
<p>In some situations you may only want a command to run within a set of directories. The directory is specified with the <b>-d</b> argument to <b>please</b>. For example, a program may output to the current working directory, which may only be desirable in certain locations.</p>
<dl> 
 
<dd> <pre>[eng_build_aliases]
name = l2users
group = true
dir = ^/etc/mail$
rule = ^/usr/local/bin/build_aliases$
    </pre> </dd>
</dl> <h2>LAST</h2>
<p><b>last = true</b> stops processing at a match:</p>
<dl> 
 
<dd> <pre>[mkfs]
name = l2users
group = true
target = root
permit = true
reason = true
rule = ^/sbin/mkfs.(ext[234]|xfs) /dev/sd[bcdefg]\d?$
last = true
    </pre> </dd>
</dl>
<p>For simplicity, there is no need to process other configured rules if certain that the <b>l2users</b> group are safe to execute this. <b>last</b> should only be used in situations where there will never be something that could contradict the match in an undesired way later.</p> <h2>SYSLOG</h2>
<p>By default entries are logged to syslog. If you do not wish an entry to be logged then specify <b>syslog=false</b>. In this case <b>jim</b> can run anything in <b>/usr/bin/</b> as root and it will not be logged.</p>
<dl> 
 
<dd> <pre>[maverick]
syslog = false
name = jim
rule = /usr/bin/.*
reason = false
    </pre> </dd>
</dl> <h2>FILES</h2>
<p>/etc/please.ini</p> <h2>NOTES</h2>
<p>At a later date repeated properties within the same section may be treated as a match list.</p> <h2>CONTRIBUTIONS</h2>
<p>I welcome pull requests with open arms. New features always considered.</p> <h2>BUGS</h2>
<p>Found a bug? Please either open a ticket or send a pull request/patch.</p> <h2>SEE ALSO</h2>
<p><b>please</b>(1)</p> <h2>AUTHORS</h2>
<p>Ed Neville (ed-please@s5h.net).</p>

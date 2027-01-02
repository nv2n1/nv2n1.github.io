---
title: "super.tab(5)"
name: "super-tab"
section: "5"
letter: "s"
url: "/docs/linux/man/5-super-tab/"
description: "super.tab – database of restricted commands for super(1)"
---

<p>super.tab – database of restricted commands for super(1)</p> <h2>DESCRIPTION</h2>
<p>The <i>super.tab</i> file contains the restrictions on who can execute commands with <b>super</b>(1). It may also contain options that modify the uid and/or gid under which a command is run; the list of environment variables that are discarded before executing a command, and so on. The reader is expected to be familiar with the <b>super</b>(1) man page.</p>
<p>If you are trying to avoid reading this lengthy man page, you need to know a few simple rules. First, for a user to successfully execute a command by typing <i>super commandName</i>, the minimum entry in the <i>super.tab</i> is something like <b>commandName   FullPathToCommand  userName</b> <br/> For example, the entry <b>cdmount   /usr/local/bin/cdmount  wally,dolly</b> <br/> says that users <i>wally</i> and <i>dolly</i> may execute the /usr/local/bin/cdmount program by typing <i>super cdmount</i>.</p>
<p>Second, when you define options in the <i>super.tab</i> file, remember that all options are orthogonal to each other, and it doesn't matter in what order they appear on a control line. Third, <i>global</i> options (defined on a <b>:global</b> or <b>:global_options</b> line) take effect immediately after the defining line, are valid until the end of the input or until there is a countermanding global option or pattern, and are overridden by <i>local</i> (per-command) options, which are defined on a regular control line.</p>
<p>Although <i>super</i> has a great many options that you can set inside the <i>super.tab</i> file, none of them are required for security, so you don't have to be intimately familiar with this entire document in order to use <i>super</i> securely. The most important options that you will probably want to use are (a) a logging option like <i>logfile=</i>xxx or <i>syslog=y</i>; and (b) <i>patterns=shell</i>, so that the default regular-expression interpretation of wildcards is changed to the more convenient shell-style glob patterns.</p>
<p>Unless modified with options in the <i>super.tab</i> file, super executes commands using effective uid root; unchanged real uid and gid; no supplementary groups; no open file descriptors save 0, 1, and 2; no environment variables except a few with safe values (see <b>super</b>(1)); and signal handling reset to the default.</p>
<p>When <i>super</i> uses a command from a user-supplied super file (<i>.supertab</i> in the user's home directory) these rules are modified: the real and effective uid and gid are set to the owner of the <i>.supertab</i> file, and the supplementary groups are set to the user's login groups.</p>
<p>If the special supplementary file named <i>super.init</i> exists, it is implictly include at the start of <i>super.tab</i> and every <i>.supertab</i> file. The file resides in the same directory as <i>super.tab</i> and must be owned by root, and should be world-readable. This provides a uniform configuration file applied to every super-executed command. Note that the configuration file should contain entries that are appropriate for use in both the <i>super.tab</i> file and any per-user <i>supertab</i> file. It is not a good idea to include commands in the <i>super.init</i> file. The variable <b>IS_USERTAB</b> is defined to be ``<i>yes</i>'' if <i>super</i> is processing a per-user .supertab file, and ``<i>no</i>'' otherwise. The following pair of entries could be used in a super.init file to allow different initialization for regular use and per-user use:</p>
 <pre><b>:if $IS_USERTAB == yes    :include /etc/super.init.per-user</b>
<b>:if $IS_USERTAB != yes    :include /etc/super.init.as-root</b></pre> <p>(The use of variables and conditional expressions is explained below, in the sections <i>Variables</i> and <i>Conditionally-included Control Lines</i>, respectively.)</p>
<p>The <i>super.tab</i> file is formatted as a series of control lines of the form</p>
<p><b>CmdPat  FullPath \</b> <b>Options PermittedUsers PermittedTimes</b> <br/> or <br/> <b>CmdPat1::FullPath1 CmdPat2::FullPath2 ... \</b> <b>Options PermittedUsers PermittedTimes</b> <br/> or <br/> <b><i>:</i>BuiltinCmd arguments</b></p>
<p>The <i>Options</i>, <i>PermittedUsers</i>, and <i>PermittedTimes</i> may be mixed together in any order. At least one <i>PermittedUsers</i> field is required, but neither <i>Options</i> nor <i>PermittedTimes</i> are required. For each control line, <i>Super</i> matches the following:</p> <p>• the user-entered command to a <i>CmdPat</i>;</p>
<p>• the {user,group,host} triplet to a <i>PermittedUsers</i> entry; and</p>
<p>• the current time to a <i>PermittedTimes</i> entry (the default permits any time).</p> <p>If these conditions are not satisfied, <i>super</i> ``falls through'' and tries the next control line.</p>
<p>For example, the entry</p>
 <pre><b>renice /etc/renice jack@hill jill@bucket time~8-17</b></pre> <p>specifies that between hours 8:00 and 17:00, user Jack can renice any process on host hill, and user Jill can do so on host bucket, by simply typing <b>super renice &lt;args&gt; .</b></p>
<p>Control lines begin in column 1, and the fields are whitespace-separated. Note that you can either use a single <i>CmdPat</i> and <i>FullPath</i>, separated by whitespace, or you can use a series of them in one control line by putting `<b>::</b>' between each <i>CmdPat</i> and <i>FullPath</i> pair.</p>
<p>Whitespace may be included in a field by enclosing text in single- or double-quotes. The quoting is shell-like, in the sense that quotemarks don't have to surround the entire field, and you can switch between quotemark types in a single entry. For instance, <b>X&quot;a b&quot;Y'd e'</b> is equivalent to <b>&quot;Xa bYd e&quot;</b>. Comments begin with a `#' and continue to the end of a line.</p>
<p>There can also be blank or comment lines without any control data.</p>
<p>A control line may be continued by preceding the newline with a backslash, and indenting the continuation line with whitespace. When the multiple-line entry is read, the text just before the backslash-newline is not modified (any whitespace before the backslash will be kept), and the backslash-newline-whitespace sequence is either eliminated entirely or treated as whitespace. The rule is simple: following a letter, digit, or underscore, it is treated as whitespace. Otherwise, it is eliminated. This means that</p>
 <pre><b>Cmd  File  user1\</b>
<b>           user2\</b>
<b>           user3</b></pre> 
<p>is equivalent to</p>

<p><b>Cmd  File  user1 user2 user3</b></p>
<p>On the other hand,</p>
 <pre><b>Cmd  File  {user1,\</b>
<b>           user2,\</b>
<b>           user3}</b></pre> 
<p>is equivalent to</p>

<p><b>Cmd  File  {user1,user2,user3}</b></p>
<p>That is, the sensible interpretation is done in both cases.</p>
<p>The indentation requirement for continuation lines helps <b>super</b> catch typos. Comments may be placed before each backslash-newline pair, not just at the end of a continued control line.</p> <h2>The CmdPat Field</h2>
<p>In response to the user typing</p>

<p><b>super</b> <i>cmd</i> [<i> args </i>],</p>
<p>the <i>cmd</i> is searched for in the <i>super.tab</i> file. The <i>cmd</i> is matched against each pattern <i>CmdPat</i>.</p>
<p><b>Basic Use: Simple Command Patterns without Wildcards.</b></p>
<p>Typically, a <i>CmdPat</i> just uses plain characters without any special pattern-matching characters, so a <i>cmd</i> must be the same as the <i>CmdPat</i> string. For example:</p>

<p><b>skill /usr/local/bin/skill user1 user2 user3</b></p>
<p>Here, any user in the list {user1, user2, user3} may type <b>super skill</b> to execute /usr/local/bin/skill.</p>
<p><b>Advanced Use: Command Patterns with Wildcards.</b></p>
<p>More generally, a <i>CmdPat</i> can be either an <i>ed</i>-style pattern (``regex'' — the BSD 4.x syntax used in the re_comp()/re_exec() routines), POSIX regular expressions, or a Bourne-shell-style pattern. You can set the pattern style using the global option <b>patterns</b> (see below). The default is ``regex'' for historical reasons; however, shell-style patterns are easier to use without errors, and most sites should use shell-style patterns. In all cases the patterns are extended to support csh-style brace expansion. For instance, <b>a{x,y,z}b</b> stands for the set of patterns <b>axb ayb azb</b>. Don't put any whitespace inside the braces!</p>
<p>For convenience, there is always an implied set of braces around an entire pattern. This means that any comma-separated list <b>a,b,c</b> is interpreted as <b>{a,b,c}</b>, and is very helpful so that you don't have to worry about getting braces just right when you build complex lists of out of (say) variables containing other lists of users.</p>
<p>All pattern matching is ``anchored'': patterns are forced to match the entire <i>cmd</i> string.</p>
<p>If the <i>CmdPat</i> is matched and the other conditions are met (such as the user being in the PermittedUser list to execute this command), <i>FullPath</i> gives the name of the actual command that will be executed with <i>execve()</i>. If <i>FullPath</i> contains an asterisk, the asterisk is first replaced by the user's <i>cmd</i>.</p>
<p>If you put special pattern-matching characters into the <i>CmdPat</i>, but don't put an asterisk into <i>FullPath</i>, you have simply given more ways a user can execute the same <i>FullPath.</i> This isn't useful, and in fact isn't a good idea at all. The power of using patterns in the <i>CmdPat</i> comes when <i>FullPath</i> includes an asterisk. For instance, a SysV-based host might have an entry in the <i>super.tab</i> file that looks like:</p>

<p><b>/usr/bin/{lp,lpstat,disable,enable,cancel} * \</b>
<br/>
<b>               :operators uid=0</b></p>
<p>This would allow anybody in the &quot;operators&quot; group to have root access to the line printer commands (the <i>uid=0</i> tells <b>super</b> to set the real uid to 0, not just the effective uid). For instance, if the user typed:</p>

<p><b>super /usr/bin/disable </b><i>some_printer</i></p>
<p>then the <i>FullPath</i> (``<b>*</b>'') would be replaced by <b>/usr/bin/disable</b>, which would be the command to exec.</p>
<p>More conveniently, the <i>super.tab</i> file could have a line like:</p>

<p><b>{lp,lpstat,disable,enable,cancel} /usr/bin/* \</b>
<br/>
<b>               :operators uid=0</b></p>
<p>In this case, the user can type</p>

<p><b>super disable </b><i>some_printer</i></p>
<p>The asterisk-replacement ability also lets a user execute any of an entire directory of commands, using a <i>super.tab</i> entry like the following:</p>

<p><b>op/* /usr/local/super/scripts/* :operators uid=0</b></p>
<p>In this case, the user can type</p>

<p><b>super op/</b><i>xyz</i></p>
<p>and <i>super</i> will execute <i>/usr/local/super/scripts/op/xyz.</i></p>
<p>The asterisk-replacement capability is useful but potentially dangerous, because it may unintentionally open the door to programs you hadn't intended to give away. It is a sensible precaution to restrict asterisk-replacement to entries where the valid-user list includes trusted users only.</p>
<p>If you <i>completely</i> trust some users, but want logging of all actions executed as root, you could use:</p>

<p><b>/*   *   <i>ReallyReallyTrustedUsers</i></b></p><p>or</p><p><b>/.*   *   <i>ReallyReallyTrustedUsers</i></b></p>
<p>(depending on whether <b>patterns=shell</b>, <b>patterns=regex</b>, or <b>patterns=posix</b>).</p>
<p>The trusted users can now execute any command. Note that the pattern begins with a slash, to ensure that the <i>cmd</i> must be an absolute path — this helps avoid accidental execs of the wrong program.</p>
<p>If you were really going to give everything away as shown above, you'd probably want to exclude any public-area workstations, require the trusted users to periodically give their passwords, and set the real uid=root (instead of just the effective uid), so the entry might be modified to read something like:</p>
 <pre><b>/*   *   </b><i>TrustedUsers</i><b> \</b>
<b></b><b>         !{</b><i>PatternsOfPublicWorkstations</i><b>} \</b><i></i>
<i></i><b>         password=y timeout=5 uid=0</b><i></i></pre>  <h2>The FullPath Field</h2>
<p>The <i>FullPath</i> field gives the name of the actual command that will be executed, and if it contains an asterisk, the asterisk is first replaced by the user's <i>cmd</i> string. The <i>FullPath</i> can optionally contain a list of initial arguments that precede any arguments passed by the user. For example,</p>

<p><b>xyz	&quot;/usr/local/bin/blah -o1 -o2 -xrm 'a b c'&quot; ...</b></p>
<p>specifies that when a valid user types <b>super xyz</b>, the command to execute is <b>/usr/local/bin/blah</b> and its arguments will be</p>
<p>argv[1]: <b>-o1</b>
<br/>
argv[2]: <b>-o2</b>
<br/>
argv[3]: <b>-xrm</b>
<br/>
argv[4]: <b>a b c</b></p><p>followed by any arguments that the user put on the super command line. Note: asterisk replacement is only done on the filename part of the <i>FullPath</i>, not on the arguments. You can safely include asterisks in the argument list. For security, the user's <i>cmd</i> may not contain any whitespace or backslashes.</p><p>The <i>FullPath</i> string is parsed using rules similar to the Bourne shell rules for backslashes in quoted strings, namely:</p>
<p><br/>
(a) backslash-newline is discarded;
<br/>
(b) Otherwise, if outside a quoted substring, <b>\</b><i>x</i> → plain <i>x</i>, which will not be treated as a delimiter, quotemark, or comment character;
<br/>
(c) Otherwise, inside a quoted substring of <i>FullPath</i>:</p><p><b>\\</b> → <b>\</b>;
<br/>
<b>\</b><i>q</i> → <i>q</i>, where <i>q</i> is the quote character that encloses the <i>FullPath</i> string;
<br/>
other backslashes are preserved: <b>\x</b> → <b>\x</b>.</p> <p>After writing a command with such backslash escapes, you should certainly use ``<b>super -d cmd</b>'' to check that your args are being parsed as expected before you offer this command to your users.</p>
<p>The same <i>cmd</i> can be listed several times in the <i>super.tab</i> file, in which case the first entry that allows the user to execute the command is chosen. The EXAMPLES section shows how this can be useful.</p> <h2>Permitted Users</h2>
<p>Permitted users are those who may execute the specified <i>Cmd</i>'s. Entries for any number of permitted users are given after the <i>CmdPat</i> and <i>FullPath</i> fields. Local options — options that apply to this command only — may also appear anywhere after the <i>FullPath</i>. Options are distinguished from permitted users because options all have the form <i>key</i>=<i>value</i>, whereas permitted-user entries may not contain unescaped equal signs. Each whitespace-separated word is a pattern in one of the formats <br/>
</p>
<p>•	[<b>user~</b>]<i>user</i>[<b>:</b>][<b>@</b><i>host</i>]</p>
<p>•	[<b>user~</b>]<b>:</b><i>group</i>[<b>@</b><i>host</i>]</p>
<p>•	[<b>user~</b>]<i>user</i>[<b>:</b><i>group</i>][<b>@</b><i>host</i>]</p>
<p> <br/> Note that the <b>user~</b> part is optional. The user's login name must match the <i>user</i> pattern; the user must belong to a group whose name matches the <i>group</i> pattern; and the hostname must match the <i>host</i> pattern. If the <i>user,</i> <i>group,</i> or <i>host</i> part is not given, there are no corresponding restrictions.</p>
<p>If the user is root, <i>super</i> acts as if all permitted-user patterns are preceded by the pattern <b>user~root</b> — that is, root's rule is default-allow, instead of the default-deny rule that applies to all ordinary users.</p>
<p>By default, the ``group'' field is first matched against named groups to which the user belongs, and then against the user's decimal gid — this allows the user to be put in a group in the /etc/passwd file that isn't given a name in the /etc/group file. (If you want to change the rules for using decimal gid, see the use of MATCH_DECIMAL_UID and MATCH_DECIMAL_GID in <i>super.c</i> for details.)</p>
<p>Since you can restrict users to particular hosts, a single <i>super.tab</i> file can be shared among many different machines. If the <i>host</i> part is of the form <b>+</b><i>xyz</i><b>,</b> then <i>xyz</i> is interpreted as a netgroup name and any host in netgroup <i>xyz</i> is matched. In that case, <i>xyz</i> is taken literally, and <i>not</i> interpreted as a pattern to be matched. Note: netgroup lookup is only implemented if the function <i>innetgr()</i> is available.</p>
<p>If the <i>host</i> part doesn't match the hostname, it might be because the pattern and actual hostnames contain two different (but both valid) incomplete versions of the fully-qualified domain name (FQDN). By default, if the <i>host</i> part fails to match the hostname, the FQDN is looked up and all of the ways of naming the host are matched against the pattern. For example, if the FQDN is <i>spacely.sprockets.com</i>, <b>super</b> will first try <i>spacely.sprockets.com</i>, then <i>spacely.sprockets</i>, and finally <i>spacely</i>. This can be turned off; see option <b>gethostbyname</b>. (You might want to turn it off because using nameserver lookup can reduce security a bit — your host may query a nameserver on another host to obtain the FQDN, and (a) that nameserver or an intermediate host along the way could have been subverted, or (b) another host could impersonate the nameserver. In either case your computer could receive incorrect hostnames.)</p>
<p>The patterns for valid users, groups, and hosts follow the same rules for the <i>CmdPat</i>s, described above: they can be entered with either <i>ed</i>-style or Bourne-shell-style patterns (depending on the setting of the <b>patterns</b> global option); csh-style brace expansion is allowed; and all pattern matching is ``anchored'': patterns are forced to match the entire username, groupname, or hostname.</p>
<p>To make it easy to exclude some users/groups/hosts, any of these patterns can be negated by prefixing the pattern with `<b>!</b>'. If a negated pattern is matched, the user may <i>not</i> execute the command, even if there was a previous non-negated pattern that the user matched. All patterns are read left-to-right, and the last matched pattern ``wins''. Thus if the user/group/host list is</p>

<p><b>j.* !jo</b>
<br/>
or
<br/>
<b>user~j.* !user~jo</b></p>
<p>then the first entry allows any username beginning with `<b>j</b>' to execute the command, but the second entry disallows user `<b>jo</b>'. If entered in the reverse order,</p>

<p><b>!jo j.*</b></p>
<p>then the second entry, `<b>j.*</b>', allows all users beginning `<b>j</b>', and therefore the first entry has no effect.</p> <h2>Permitted Times</h2>
<p>The <b>time</b> condition restricts the days and times during which this command may be matched. If the execution time isn't acceptable, then super ignores the control line, and ``falls through'' to inspect the next entry, just as it does if the user/group/host aren't acceptable. A time condition looks like: <b>time~</b><i>pattern</i></p>
<p>with <i>pattern</i>s that look like:</p>

<p><i>Pattern	Example</i>
<br/>
<b>hh</b>[<b>:mm</b>]<b>-hh</b>[<b>:mm</b>][<b>/dayname</b>]	13:30-17/monday
<br/>
{<b>&lt;</b>,<b>&gt;</b>,<b>&lt;=</b>,<b>&gt;=</b>}<b>hh</b>[<b>:mm</b>][<b>/dayname</b>]	&lt;17/tues
<br/>
<b>dayname</b>	Friday
</p>
<p>The first form explicitly specifies an interval during which the command may be used. Times may not go past midnight; to specify the night between Monday and Tuesday, you must do something like:</p>
<p><b>time~{17:30-24:00/mon,0-8/tues}</b></p>
<p>The second form for time patterns allows you to use logical operators. The Monday-night example could equally have been rendered as:</p>
<p><b>time~{&gt;17:30/mon,&lt;8/tues}</b></p><p>(There is a tiny difference in the two examples above: in the first example, the time range includes 17:30 and 8:00; in the second example, the time range is 17:31-07:59. Use <b>time~{&gt;=17:30/mon,&lt;=8/tues}</b> to make the interpretation identical to the first example.)</p><p>If there are a series of time patterns, they are evaluated left-to-right, and the rightmost matching pattern is used. To permit execution between 17:30 Monday and 8:00 Tuesday, but exclude 0:00 to 1:00 Tuesday, use:</p>
<p><b>time~{&gt;=17:30/mon,&lt;=8/tues}  !time~{0-1/tues}</b></p>
<p>By default, valid <i>dayname</i>s are English, but if your system supports the <i>setlocale(</i>3<i>)</i> function, the global option <b>lang=</b><i>zzz</i> will set the valid names to those of locale <i>zzz</i>. Valid <i>dayname</i>s are either (a) the full names of the chosen language; (b) an official abbreviated day name for that language; (c) a 3-or-more character abbreviation of the full weekday; or (d) <b>*</b>, meaning any day. (You can check on super's valid daynames by executing <i>super -d</i>, which will show the default names of the weekdays at or near the top of its debugging output, and show the new weekday names that take effect when the <b>lang=</b><i>zzz</i> option is encountered.)</p>
<p>Time patterns have a special defaulting rule when the execution time is not in one of the intervals in the time list:</p>
<p>• if <i>all</i> time patterns are negated, <i>super</i> permits execution at any time not in one of the listed intervals;
<br/>
• otherwise, there is at least one non-negated pattern, and <i>super</i> defaults to deny execution at times outside the specified acceptable intervals.</p><p>The reason is that the natural interpretation of a series of negated conditions, such as</p><p><b>!time~{0-8,17-24} !time~{sat,sun}</b></p><p>is to infer that all other times are acceptable for execution. On the other hand, if there are any ordinary, non-negated times, such as</p><p><b>time~8-17/{mon,tues,wed,thu,fri}</b></p><p>the natural interpretation is that any times not explicitly mentioned are not acceptable.</p><p>Note that explicit braces are important in the above list. If they were missing, the implied braces around the entire pattern would render this equivalent to</p>
<p><b>time~8-17/mon time~tues time~wed time~thu time~fri</b></p><p>That is, the permitted times are 8-17h on Monday, and any time on Tuesday through Friday.</p><h2>Global Conditions</h2>
<p>Global options and conditions affect the overall <b>super</b> processing. To set them, you must use a line like</p>

<p><b>:global</b>		<i>Global Options And Patterns</i></p><p>or</p><p><b>:global_options</b>	<i>Global Options And Patterns</i></p>
<p>For backwards compatibility, you can alternatively use</p> <p><b>/	/	</b><i>GlobalOptionsAndPatterns</i></p>
<p>but this use is discouraged.</p><p>These so-called ``global'' options and conditions actually take effect immediately after the line on which they appear, and are valid until the end of the input or until there is a countermanding global option or pattern. To have a global option or pattern affect the entire file, you must place it as the <i>first non-comment line</i> of the <i>super.tab</i> file.</p>
<p>If there are any PermittedUser or PermittedTime conditions on the global settings line, they are applied to each following command in the <i>super.tab</i> file. The conditions look like</p>

<p><b>:global	</b><i>cond cond ... </i><b>&lt;&gt;</b><i> </i><i>cond cond ...</i></p>
<p>PermittedUser and PermittedTime conditions to the left of ``<b>&lt;&gt;</b>'' are processed <i>before</i> the local (per-command) conditions; conditions to the right of ``<b>&lt;&gt;</b>'' are processed <i>after</i> the per-command conditions. If ``<b>&lt;&gt;</b>'' is missing, all conditions are processed after the local conditions. Example 1:</p>

<p><b>:global	jan &lt;&gt; !@+badhosts</b></p>
<p>says that user <i>jan</i> can usually execute any command, but under no circumstances will a user on any host in netgroup <i>badhosts</i> be allowed to execute any command. (User <i>jan</i> will not be allowed to execute a command if the per-command conditions disallow it, or if <i>jan</i> is on one of the <i>badhosts</i> computers).</p>
<p>Example 2:</p>
<p><b>:global	!root &lt;&gt;</b></p>
<p>changes <i>root</i>'s default setting from default-allow to default-deny, just like ordinary users. Root will only be given execute permission for entries that explicitly allow root on the per-entry line.</p>
<p>Global PermittedUser (PermittedTime) conditions take effect on the line on which they are defined, and are good until another set of global PermittedUser (PermittedTime) conditions is entered on another <b>:global_option</b> line. That is, a new global condition line replaces any previous global conditions.</p>
<p>One sensible approach to using global conditions is to put conditions that allow users to execute commands <i>before</i> the per-command conditions are processed, and to put negating patterns (for users/groups/hosts that are never to be allowed to execute anything) <i>after</i> the per-command conditions.</p>
<p>(Global options are discussed below, together with local options).</p> <h2>Conditionally-included Control Lines</h2>
<p>Control lines can be conditionally included by using the <b>:if</b> control line. This can be helpful when using a single <i>super.tab</i> file for hosts with different architectures, or hosts in different NIS domains, etc. The syntax is:</p>

<p><b>:if </b><i>left   op   </i><i>right</i><i>     </i><i>moreText</i><i></i></p>
<p>The expression <i>left op right</i> is evaluated, and if true, <i>moreText</i> is evaluated as an ordinary control line. The valid comparison operators are: <br/>
</p>
<p>•	==	string equality <br/> •	!=	string inequality <br/> •	~	glob match string <i>left</i> against pattern <i>right</i> <br/> •	!~	negated glob-match. <br/> <br/> For example, you could include a file of commands only valid on Sun4-type machines as follows:</p>
 <pre><b>:if $UNAME_MACHINE ~ sun* \</b>
<b></b><b>         :include  /Path/To/Sun4/File</b></pre><p>(UNAME_MACHINE is a variable automatically defined by <i>super</i>; see the following section on variables.)</p><p>If you wanted to exclude Sun4c-type machines from using the file, you could modify this to be:</p>
 <pre><b>:if $UNAME_MACHINE ~ sun* \</b>
<b></b><b>    :if $UNAME_MACHINE != sun4c \</b>
<b></b><b>         :include  /Path/To/Sun4/File</b></pre> <p>There are no boolean operators provided, but note that there is an implicit boolean <b>and</b> available by concatenating <b>:if</b> commands, as shown in the second example above.</p> <h2>Variables</h2>
<p><b>Super</b> offers variables to make it easier to handle entries that are duplicated or are constructed out of other entries. Variables are defined by typing</p>

<p><b>:define VariableName VariableDefinition</b></p>
<p>or they may be imported from the environment by using</p>

<p><b>:getenv </b><i>[</i><b>EnvVarName</b><i>...]</i></p>
<p>If you use the <b>:getenv</b> command, then the values of any imported environment variables may only contain the following ``safe'' characters: <b>-/:+._a-zA-Z0-9.</b> If ``bad'' characters are found in a value, the entire value is replaced with an empty string. Note that these imported variables do <i>not</i> enter the environment of any executed command; they simply become part of the super.tab variable set.</p>
<p>The <i>VariableName</i> should be made up only of letters, digits, and/or underscore. (You can actually use any characters you wish, but super doesn't promise to work correctly if you use characters outside the standard set.)</p>
<p>The <i>VariableDefinition</i> begins at the first non-whitespace character after the <i>VariableName</i> and continues up to but not including the final newline. Comments embedded on the variable definition line(s) are deleted before the variable definition is stored. A variable definition may be continued across multiple lines by preceding each newline with a backslash, and indenting the continuation line with whitespace. Just as for regular control lines, the backslash-newline-whitespace sequence is treated as whitespace if it follows a letter, digit, or underscore; otherwise, it is eliminated. For example,</p>

<pre><b></b></pre> <pre>:define  Users   user1,\
                 user2,\
                 user3</pre> <p>and</p><p>:define Users user1,user2,user3</p>
<p>are equivalent definitions.</p>
<p>Unlike Makefiles, the variable definitions are not scanned first and then the file re-scanned. Instead, variables take effect at the point they are defined, and remain in effect until they are re-defined or end of file — thus variables definitions must precede their first use in the file.</p>
<p>Variables may contain other variables (which must have already been defined). Variable substitution is done when a line is first read. A line is never re-scanned after variable substitution.</p>
<p>Variables are used in a file by typing</p>

<p><b>$VariableName</b></p>
<p>or</p>

<p><b>$(VariableName)</b></p>

<p>The special variable <b>$$</b> is replaced by a single ``<b>$</b>''. Any other name <b>$</b><i>X</i> (where <i>X</i> is not a letter, digit, or underscore) is an error.</p>
<p>Because a line is never re-scanned after variable substitution, the following sequence:</p>
 <pre><b>:define A $$</b>
<b>:define B A</b>
<b>:define C $B $$B</b>
<b>$C</b></pre> 
<p>defines <b>C</b> to be simply ``<b>A $B</b>''.</p>
<p>Variables can be helpful in grouping users or hosts together. For example, you might restrict access to a command so that it can't be run from a public-access workstation:</p> <pre><b>:define Room103_WS hosta,hostb,hostc,hostd</b>
<b>:define Room105_WS hoste,hostf,hostg,hosth</b>
<b>:define Room106_WS +nonprivate</b>
<b>:define PublicWorkstations $Room103_WS,$Room105_WS,$Room106_WS</b>
<b>SomeCmd FullPathHere !@$(PublicWorkstations)</b></pre> 
<p>In the above example, we have taken advantage of the implied braces that are always placed around any pattern, so that the comma-separated list of workstations is brace-expanded into <b>!@hosta</b> <b>!@hostb ... !@hoste</b> <b>!@hostf ... !@+nonprivate</b>.</p>
<p>Some variables are automatically defined by <i>super.</i></p>
<p>After super determines whether it is processing a per-user .supertab (see super(1)), it defines <b>IS_USERTAB</b> to be ``<i>yes</i>'' if <i>super</i> is processing a per-user .supertab file, and ``<i>no</i>'' otherwise. The allows the super.init to act differently depending on how it is being invoked.</p>
<p>When the top-level <i>super.tab</i> file is opened, <b>SUPER_OWNER</b> is set to the login name of the owner, and <b>SUPER_HOME</b> is set to the home directory of the owner. This can be useful in per-user <i>.supertab</i> files, especially when they include files shared among several accounts. For example, each person's <i>.supertab</i> file could be simply</p>

<p><b>:include /opt/proj/common.supertab owner=cristy</b></p>
<p>Then, the <i>/opt/proj/common.supertab</i> file can use entries like the following:</p>

<p><b>:global logfile=$SUPER_HOME/.superlog</b>
<br/>
<b>* /project/tools/$SUPER_OWNER/* :toolgroup</b></p>
<p>Because the <b>SUPER_HOME</b> and <b>SUPER_OWNER</b> variables apply to the top-level per-user files, they always refer to per-user locations.</p>
<p>Super defines the built-in variable <b>CALLER</b> to be the the login name of the of account invoking super, and <b>CALLER_HOME is the home directory of</b> <b>$CALLER</b>. Sample use:</p> <pre><b></b>
<b>sam  /usr/sbin/sam  group~operator  uid=0 \</b>
<b>		env=DISPLAY \</b>
<b>		setenv=XAUTHORITY=$CALLER_HOME/.Xauthority</b>
<b></b></pre><p>Here, the <i>operator</i> group can execute <i>sam</i> as root, and the GUI will display at the caller's display (due to the use of <b>env=DISPLAY</b>). Since the XAUTHORITY environment variable is set to the caller's <i>.Xauthority</i> file, this will give the caller access to the same display(s) to which s/he already has access.</p><p>The following variables are defined when super starts up. They can be useful in conditionally-included lines (<b>:if</b> lines). If your host doesn't supply these functions, or doesn't support some of the values that <i>super</i> tries to fetch, the corresponding variable will be initialized to an empty string. (Use <b>super -b</b> to print the names and values of all builtin variables. This makes it simple to see what variable values to check in <b>:if</b> lines.)</p>
<p>From the <i>gethostname()</i> or <i>sysinfo()</i> function: <br/> • HOSTNAME	Hostname, possibly canonicalized. <br/> • HOST	Hostname, short (unqualified). <br/> <br/>
</p>
<p>From the <i>getdomainname()</i> function: <br/> • NIS_DOMAIN	domain set for NIS purposes. <br/> <br/>
</p>
<p>From the <i>sysinfo()</i> function: <br/> • SI_SYSNAME	Name of operating system. <br/> • SI_HOSTNAME	Name of node. <br/> • SI_RELEASE	Release of operating system. <br/> • SI_VERSION	Version field of utsname. <br/> • SI_MACHINE	Kind of machine. <br/> • SI_ARCHITECTURE	Instruction set arch. <br/> • SI_HW_SERIAL	Hardware serial number. <br/> • SI_HW_PROVIDER	Hardware manufacturer. <br/> • SI_SRPC_DOMAIN	Secure RPC domain. <br/> • <br/>
</p>
<p>From the <i>uname()</i> function: <br/> • UNAME_SYSNAME	Operating system name. <br/> • UNAME_NODENAME	The nodename. <br/> • UNAME_RELEASE	Operating system release. <br/> • UNAME_VERSION	Operating system version. <br/> • UNAME_MACHINE	Machine hardware name (class). <br/> <br/>
</p> <h2>Options</h2>
<p>The configuration file can specify a wide variety of options, such as requiring the user's password before executing some commands, or restricting the command-line arguments to match certain patterns.</p>
<p><i>Options</i> are handled very differently from <i>conditions</i> (conditions include user, group, host, and time). If a control line's conditions aren't met, super falls through and tries the next control line in the file. After finding an acceptable control line, super will execute the command if the options are satisfied; otherwise, it stops and doesn't search the <i>super.tab</i> file any further.</p>
<p>Options can be divided into (a) <i>local</i> options, which are defined on a regular control line, and apply only to that control line; and (b) <i>global</i> options, which are defined on a <b>:global</b> or <b>:global_options</b> line, take effect immediately after the line, and are valid until the end of the input or until there is a countermanding global option or pattern.</p>
<p>All options are orthogonal to each other. It doesn't matter in what order they appear on a control line.</p>
<p>Some options can be given as either local or global options. If both are used, the local setting overrides the global one.</p>
<p>Two special names can be used with any of the options that take user or group ids as arguments: <b>owner=</b><i>xxx,</i> <b>uid=</b><i>xxx,</i> <b>euid=</b><i>xxx,</i> <b>gid=</b><i>xxx,</i> <b>egid=</b><i>xxx,</i> <b>u+g=</b><i>xxx,</i> <b>groups=</b><i>xxx,</i> <b>addgroups=</b><i>xxx.</i> These names are <b>&lt;owner&gt;</b>, meaning the owner of the file to be executed (or the owner's group, whichever is appropriate in the context); and <b>&lt;caller&gt;</b>, meaning the owner or group of the user calling super. The angle brackets are literally part of the name. These have the same values as the built-in variables <b>CALLER</b> and <b>OWNER</b> (see the <i>Variables</i> section, above). For example, the options</p>
<p>gid=Foo uid=&lt;caller&gt;</p><p>would change the group to <i>Foo</i>, but leave the uid unchanged.</p><p>The recognized options are:</p>
<p><i>Group 1. Options Affecting How Superfiles Are Read and Processed.</i></p>
<p><b>patterns=</b><i>xxx</i> <br/> <b>(Global)</b> Specifies the pattern-matching type for conditions and options. The string <i>xxx</i> must be one of:</p> <p><b>posix</b> — patterns are POSIX regular expressions. You can use ``<b>posix/extended</b>'' for extended regular expressions; ``<b>posix/icase</b>'' for case-insensitive regular expressions; or ``<b>posix/extended/icase</b>'' for both. See your regular-expression man pages for details.</p>
<p><b>regex</b> — patterns are ed-style regular expressions, using the rules embodied in the BSD 4.x routines <i>re_comp()/re_exec()</i>, with the addition of csh-style brace expansion. This is the default for historical reasons, but most people prefer to use shell-style patterns here, and it is recommended that you put <b>patterns=shell</b> (see below) in your global options list.</p>
<p><b>shell</b> — patterns are approximately Bourne-shell style, with the addition of csh-style brace expansion and the special <b>[[</b><i>chars</i><b>]]</b> pattern. The patterns are formed from:</p> <p>\x	force x to be a plain character;</p>
<p>?	matches any single character;</p>
<p>*	matches any sequence of 0 or more chars;</p>
<p>[<i>chars</i>]	matches any single character in the set;</p>
<p>[^<i>chars</i>]	matches any single char NOT in the set;</p>
<p>[[<i>chars</i>]]	When the pattern begins with <b>[[</b>, and ends with <b>]]</b>, then each and every character in the string must match the ordinary square-bracket pattern <b>[</b><i>chars</i><b>]</b> (or <b>[</b>^<i>chars</i><b>]</b>).</p>
<p>^<i>pat</i>	inverts the sense of the match — the string must NOT match the pattern.</p> <p><b>lang=</b><i>zzz</i> <br/> <b>(Global)</b> This option sets the language used for weekdays (in time conditions). Here, <i>zzz</i> may be any locale available on your host. For example, <b>lang=de</b> would typically cause <i>super</i> to use German names. The default is the <b>C</b> locale, hence English names.</p>
<p><b>relative_path=</b><i>y</i>|<i>n</i> <br/> <b>(Global)</b> If <i>y</i>, FullPathNames can be relative instead of absolute. By default this is disallowed, because it is almost always a very foolish (unsafe) thing to do.</p>
<p><b>group_slash=</b><i>y</i>|<i>n</i> <br/> <b>(Global)</b> If <i>y</i>, group names can contain a slash. By default this is disallowed, so that <b>super</b> can catch certain typos in the <i>super.tab</i> file. (Namely, <b>super</b> can catch errors in which an entry is of the form <i>Cmd</i><b>:</b><i>File</i> instead of the required <i>Cmd</i><b>::</b><i>File.</i> The trouble is that <i>Cmd</i><b>:</b><i>File</i> looks syntactically like <i>user</i><b>:</b><i>group,</i> and can therefore be mistaken for a valid part of a control line. But the filename will contain a slash — unless you have unwisely enabled the <b>relative_path</b> option — so disallowing slashes allows <b>super</b> to flag the line as syntactically invalid.)</p>
<p><b>gethostbyname=</b><i>y</i>|<i>n</i> <br/> <b>(Global)</b> Enables or disables the use of <i>gethostbyname()</i> to find the fully-qualified domain name (see the discussion in the <b>Permitted Users</b> section, which describes the security issues associated with enabling this option.) Default: enabled (if your host supports gethostbyname()).</p>
<p><i>Group 2. Logging Options.</i></p>
<p><b>logfile=</b><i>fname</i> <br/> <b>(Global)</b> Enables logging to a local file. Each invocation of <b>super</b> (aside from ones for help) generates an entry in file <i>fname</i>.</p>
<p><b>loguid=</b><i>xxx</i> <br/> <b>(Global)</b> If logging is enabled with logfile=<i>fname</i>, the logfile will be opened for writing using uid=<i>xxx</i> (can be either a username or numeric uid). This option allows you to have the file created/opened under another uid that does have cross-host access, such as the uid of a system manager. (See <i>timestampuid=xxx</i> for additional comments). Default: loguid=0.</p>
<p><b>mail=&quot;</b><i>mail-command</i><b>&quot;</b> <br/> <b>(Local|Global)</b> Notices of super failures are piped to the shell command <i>mail-command</i>. This is independent of the setting of the <b>logfile</b> and <b>syslog</b> options. For instance, <i>mail=&quot;mail -s Super joeblow&quot;</i> will cause error messages to be mailed to user <i>joeblow</i> (on some systems you may need to substitute <i>mailx</i> for <i>mail</i>). Note: the <i>mail-command</i> is executed by passing it as an argument to <i><a href="/docs/linux/man/3-popen/">popen</a>(3)</i>. This is safe to execute because of the clean environment assured by <b>super.</b></p>
<p><b>mailany=&quot;</b><i>mail-command</i><b>&quot;</b> <br/> <b>(Local|Global)</b> This is identical to the <i>mail</i> option, except that <i>mailany</i> sends notification of successful invocations as well as errors.</p>
<p><b>rlog_host=</b><i>hostname</i> <br/> <b>(Global)</b> Tells super which host's syslog daemon is to receive log messages when option <b>syslog=y</b> is enabled. The option has no effect if used after the first message is logged: once the logger has been opened, it is not re-opened if the <b>rlog_host</b> is changed. Default: the local host. Note: One could instead configure the <i>syslog.conf</i> file to forward the messages to a central machine.</p>
<p><b>syslog=</b><i>y</i>|<i>n</i> <br/> <b>(Global)</b> Logging information is passed to the logs maintained by the <i>syslogd</i> daemon. This is independent of the setting of the <b>logfile</b> option (above). Error messages are by default logged at priority LOG_ERR and successful attempts to run programs are logged at priority LOG_INFO. (See options <i>syslog_error</i> and <i>syslog_success</i> to change these levels.)</p>
<p><b>syslog_error=</b><i>xxx</i> <br/> <b>(Global)</b> If syslog is enabled (see the <i>syslog</i> option), then by default super logs error messages using <i><a href="/docs/linux/man/3-syslog/">syslog</a>(3)</i> code <b>LOG_ERR.</b> This option changes the code to <i>xxx</i>, where <i>xxx</i> is any of the usual <i><a href="/docs/linux/man/3-syslog/">syslog</a>(3)</i> priority and/or facility codes, such as <b>LOG_WARNING</b> or <b>LOG_LOCAL7|LOG_ERR</b>. The <b>LOG_</b><i>xxx</i> words can be separated by whitespace, dot, and/or ``|'', but of course you must use quotes if whitespace is included. The leading &quot;LOG_&quot; is optional, and the value is case-insensitive. For example, <b>LOG_LOCAL7|LOG_ERR</b> can alternatively be written as <b>local7.err</b>. Super doesn't know what are sensible codes — it's up to the <i>super.tab</i> writer to choose meaningful values. For instance, if you put <b>syslog_error=&quot;LOG_INFO | LOG_ERR&quot; <i>(bad!)</i></b> <br/> then you will get both those values or'd together and passed to <i>syslog().</i></p>
<p><b>syslog_success=</b><i>xxx</i> <br/> <b>(Global)</b> This option is just like <b>syslog_error</b>, except that it applies to successful-execution messages instead of error messages. Default: <b>LOG_INFO .</b></p>
<p><i>Group 3. Extra Help Information for Users.</i></p>
<p><b>info=</b><i>xxx</i> <br/> <b>(Local)</b> The string <i>xxx</i> is printed when giving help to users. It should be set to a helpful one-line description of the command.</p>
<p><i>Group 4. Password and Other Restrictions Before Approval.</i></p>
<p><b>maxlen=</b>[<i>mmm</i><b>,</b>]<i>nnn</i> <br/> <b>(Local|Global)</b> Each argument must be no more than <i>mmm</i> characters long (including the terminating null), and the sum length of all arguments must not exceed <i>nnn</i> characters. A negative value means that no limit is applied. The defaults for <i>mmm</i> and <i>nnn</i> are set by the compile-time manifest constants MAXLEN1ARG and MAXLENARGS, which are usually 1000 and 10,000 characters, respectively.</p>
<p><b>nargs=</b>[<i>mmm</i><b>-</b>]<i>nnn</i> <br/> <b>(Local|Global)</b> The user is required to enter <i>mmm - nnn</i> arguments to the command. If just <i>nnn</i> is given, the user must enter exactly <i>nnn</i> arguments. These arguments are in addition to any arguments entered in the command part of the <i>super.tab</i> file. The default is to allow the user to enter any number of arguments.</p>
<p><b>arg</b>[<i>mmm</i><b>-</b>]<i>nnn</i><b>=</b><i>sss</i> <br/> <b>(Local|Global)</b> This means that the <i>nnn</i>'th or <i>mmm-nnn</i>'th arguments must match pattern <i>sss</i>. (Arguments are numbered from 1.) The pattern must be enclosed in quotes if it contains whitespace. Note that this option does not <i>require</i> that there be <i>mmm</i>-<i>nnn</i> arguments; it only says what those arguments must look like, if entered. You can use this option several times on one line, with different <i>mmm</i>-<i>nnn</i> values each time, to apply different patterns to different arguments. If more than one pattern applies to a given argument, all of those patterns must be matched. An empty pattern (&quot;&quot;) is special: it has the effect of <i>unsetting</i> (removing) any previous patterns for the matching [<i>mmm</i>-]<i>nnn</i>. This can be useful if you want to change <b>:global</b> settings, instead of adding to them. If there are local <b>arg</b>[<i>mmm</i><b>-</b>]<i>nnn</i> option(s), they completely replace all global <b>arg</b>[<i>mmm</i><b>-</b>]<i>nnn</i> values, even if the local <i>mmm</i>-<i>nnn</i> values do not overlap with the global values.</p>
<p><b>owner=</b><i>xxx</i> <br/> <b>(Local|Global)</b> This option specifies that the <i>FullPath</i> (after asterisk-substitution) must be owned by user (or uid) <i>xxx</i>, or else it won't be executed.</p>
<p><b>auth=</b><i>y</i>|<i>n</i> <br/> <b>(Local|Global)</b> If <i>y</i>, user authentication is required before the command is executed. The default authentication method is Unix password authentication. See also the options <i>authprompt</i>, <i>authtype</i>, <i>authuser</i>, <i>timeout</i>, and <i>renewtime</i>, and be sure to read the warning under <i>timestampbyhost.</i></p>
<p><b>authprompt=</b><i>message</i> <br/> <b>(Local|Global)</b> Specifies the prompt used when authenticating the user (usually the default prompt is fine). Variable substitution is done on the prompt before printing.</p>
<p><b>authtype=</b><i>type</i> <br/> <b>(Local|Global)</b> Specifies the type of authentication used when <i>auth=y</i>. The <i>type</i> can be <b>password</b> or <b>pam</b> (if PAM is supported on your system). The default is <b>password</b>. If PAM authentication is used, <i>super</i> uses the service name ``<b>super</b>'' when looking for authentication in your system PAM configuration files.</p>
<p><b>authuser=</b><i>username</i> <br/> <b>(Local|Global)</b> Specifies the user whose authentication is required when <i>auth=y</i>. The default is the password (or other authentication) for the user who invoked super.</p>
<p><b>password=</b><i>y</i>|<i>n</i> <br/> <b>(Local|Global)</b> This is a deprecated option; it has been replaced by the <i>auth</i> and <i>authtype</i> options. <b>Password=y</b> is equivalent to <b>auth=y authtype=password</b> ; and <b>Password=n</b> is equivalent to <b>auth=n.</b></p>
<p><b>renewtime=</b><i>y</i>|<i>n</i> <br/> <b>(Global)</b> If <i>y</i>, the user's timestamp file is updated to the current time whenever an authentication-requiring command is executed. The result is that a user who frequently executes authentication-requiring commands won't need to re-authenticate until more than <i>timeout</i> minutes elapse since the last such command. Otherwise, the user will need to re-authenticate <i>timeout</i> minutes after last entering the password. The default is <i>n</i>.</p>
<p><b>timeout=</b><i>m</i> <br/> <b>(Local|Global)</b> User authentication is good for <i>m</i> minutes; that is, the command may be executed without re-authenticating for <i>m</i> minutes after the previous authentication (for any command). After <i>m</i> minutes, user authentication will be required again before the command can be executed. If <i>timeout</i> is zero or negative, authentication is required every time the command is used. The timestamp for user <i>usr</i> is recorded in the file <b>TIMESTAMP_DIR</b> directory (see <b>timestampbyhost</b> and the FILES section, below).</p>
<p><b>timestampbyhost=</b><i>y</i>|<i>n</i> <br/> <b>(Global)</b> If <i>y</i> (default), the timestamp files are given names that are unique on each host. For instance, <i>jouser@somehost</i> will be given a timestamp file named <i>TIMESTAMP_DIR/somehost/jouser</i>, where <i>TIMESTAMP_DIR</i> is defined in the FILES section. If <i>timestmapbyhost=n</i>, the timestamp files are given names that are unique to each user, but not unique per host. For instance, <i>jouser</i> on any host will be given a timestamp file named <i>TIMESTAMP_DIR/jouser</i>. <br/> <i>WARNING:</i> The hostname used is that from <i>gethostname().</i> Note that this is not necessarily unique across internet domains, since it is frequently not a fully-qualified domain name. Therefore you should not share timestamp directories with hosts outside the local domain. (Generally such connections don't exist, but one <i>could</i> crossmount the timestamp directory disk...)</p>
<p><b>timestampuid=</b><i>xxx</i> <br/> If a password is required, the time at which it was entered is recorded as the mtime of a timestamp file. The timestamp file is normally created with owner=root; however, this option causes it to be created/modified using uid=<i>xxx</i> (<i>xxx</i> can be either a username or numeric uid). This option is useful when a network of hosts are sharing a cross-mounted timestamp directory. Note that networks are typically configured to not allow root on one host to have root access to files on another host, which will forbid root on other hosts from creating the timestamp file unless it's world-writable. This option allows you to have the file created/opened under another uid that does have cross-host access, such as the uid of a system manager. Default: timestampuid=0.</p>
<p><b>checkvar=</b><i>name</i>[,...] <br/> <b>(Local)</b> Each <i>name</i> in the comma-separated list is a <i>super.tab</i> variable which the user must enter at a prompt from <i>super.</i> For example, you might have a <b>super shutdown</b> command which halts the computer. If you execute this on the wrong host there may be some very annoyed users! So, you can include <b>checkvar=HOST</b>, and the user will have to type the correct hostname in response to a prompt from <i>super.</i></p>
<p><i>Group 5. Modifications to Environment Before Executing Command.</i></p>
<p><b>uid=</b><i>xxx</i> <br/> <b>(Local)</b> Sets the real uid to <i>xxx</i> just before executing the command. If option <b>euid</b> isn't used, also sets the effective uid to <i>xxx</i>. The uid <i>xxx</i> is first tried as a login name and then as a number. If the options <b>uid</b><i>=xxx</i> and <b>u+g</b><i>=yyy</i> (see below) are used together, then the <b>u+g</b> option only sets the group id, and not the user id.</p>
<p><b>euid=</b><i>xxx</i> <br/> <b>(Local)</b> Sets the effective uid to <i>xxx</i> just before executing the command. The uid <i>xxx</i> is first tried as a login name and then as a number.</p>
<p><b>gid=</b><i>yyy</i> <br/> <b>(Local)</b> Sets the real gid to <i>yyy</i> just before executing the command. If option <b>egid</b> isn't used, also sets the effective gid to <i>yyy</i>. The gid <i>yyy</i> is first tried as a group name and then as a number.</p>
<p><b>egid=</b><i>yyy</i> <br/> <b>(Local)</b> Sets the effective gid to <i>yyy</i> just before executing the command. The gid <i>yyy</i> is first tried as a group name and then as a number.</p>
<p><b>u+g=</b><i>zzz</i> <br/> <b>(Local)</b> Sets the real uid to <i>zzz</i>, the real gid to <i>zzz</i>'s login gid, and the supplementary groups list to <i>zzz</i>'s supplementary groups just before executing the command. If the <b>euid</b> and/or <b>egid</b> option aren't given, the effective uid and/or gid are also set. The options <i>u+g</i> and <b>gid=yyy</b> conflict with each other, and may not be used together.</p>
<p><b>groups=</b><i>name</i>[,...] <br/> <b>(Local|Global)</b> By default, the user's supplementary groups list is deleted before executing a command (unless the option <b>u+g</b> is used). This option instead sets the group list to <i>name</i>[,...]</p>
<p><b>addgroups=</b><i>name</i>[,...] <br/> <b>(Local|Global)</b> This option adds the listed groups to the supplementary groups list. Since the default is to provide an empty supplementary groups list, this option usually has the same effect as the plain <b>groups</b> option. However, if the options <b>u+g=</b><i>foo</i> <b>addgroups=</b><i>a,b,c</i> are used, then the supplementary groups list is composed of user <i>foo</i>'s supplementary groups plus <i>a, b</i>, and <i>c</i>.</p>
<p><b>argv0=</b><i>name</i> <br/> <b>(Local)</b> Execute the command will execute with its first argument (that is, the argument conventionally denoted as <i>argv[0]</i>), set to <i>name</i>. As a convenient shorthand, the value <b>&lt;path&gt;</b> (the angle brackets are literally part of the name) means to use the <i>FullPath</i> specified in the <i>super.tab</i> file. By default, <i>argv[0]</i> is set to <i>Cmd</i>, the name of the <i>super</i> command invoked by the user, regardless of the actual path being invoked. However, some programs will not run properly unless <i>argv[0]</i> has a particular value. For example, suppose you want to permit users to safely mount zip disks, and you use something like: <b>zipmount</b> &quot;/etc/mount -o nosuid /dev/xz10 /zip&quot; <br/> This command will fail if <i>/etc/mount</i> requires that it be invoked with <i>argv[0]</i> set to [<i>.../</i>]<i>mount,</i> because <i>super</i> will use the name <i>zipmount.</i> However, you can put <b>argv0=&lt;path&gt;</b> into your super.tab file, and then the mount command will work properly.</p>
<p><b>env=</b><i>name</i>[,...] <br/> <b>(Global|Local)</b> Each <i>name</i> in the comma-separated list is an environment variable which should <i>not</i> be deleted before executing the <i>Cmd</i>; these variables are in addition to the normal variables created or passed by <b>super</b> (TERM, IFS, PATH, USER, LOGNAME, HOME, ORIG_USER, ORIG_LOGNAME, ORIG_HOME, LINES, COLUMNS, SUPERCMD). Be careful here; environment variables can sometimes be abused to create security holes. If you use the option more than once, the later instance overrides the earlier one, instead of adding to it. Similarly, using it as a local option completely overrides any global setting.</p>
<p><b>maxenvlen=nnn</b> <br/> <b>(Global|Local)</b> Specifies the maximum length of an environment variable definition (including name, equal sign, value, and trailing null character). The default is given by the compile-time manifest constant MAXENVLEN, usually 1000 characters. A negative value means no limit.</p>
<p><b>cd=</b><i>dir</i> <br/> <b>(Local|Global)</b> Just before executing the command, <i>super</i> changes the working directory to <i>dir</i>.</p>
<p><b>setenv=</b><i>var</i><b>=</b><i>xxx</i> <br/> <b>(Local|Global)</b> The environment variable <i>var</i> is defined to have the value <i>xxx</i>, and is passed on when executing the <i>Cmd</i>. You can add several environment variable definitions by using the option more than once.</p>
<p><b>fd=</b><i>n</i>[,...] <br/> <b>(Local)</b> Each file descriptor <i>n</i> in the comma-separated list should <i>not</i> be closed before executing the <i>Cmd.</i> These descriptors are added to the usual set of descriptors kept open, namely 0, 1, 2.</p>
<p><b>nice=</b><i>n</i> <br/> <b>(Local|Global)</b> changes the ``nice'' value of the executed command by an amount <i>n</i> from the default level. (Positive increments reduce the command's priority; negative increments increase it.)</p>
<p><b>umask=</b><i>nnn</i> <br/> <b>(Local|Global)</b> sets the umask of any executed command to <i>n</i>. A leading <b>0x</b> or <b>0X</b> in <i>nnn</i> means a hexadecimal value; otherwise, a leading <b>0</b> means octal; otherwise it's decimal.</p>
<p><i>Group 6. Other Options</i></p>
<p><b>print=</b><i>message</i> <br/> <b>(Local)</b> If the rest of the line is matched, then <b>super</b> prints the specified <i>message</i> just before executing the command.</p>
<p><b>die=</b><i>message</i> <br/> <b>(Local)</b> If the rest of the line is matched, then <b>super</b> does variable-substitution on the specified message <i>message</i>, prints it, and exits. This lets you conveniently set up some ``stop'' conditions, and use the die option to prevent super from looking at any line past the stop conditions. Otherwise, you'd have to individually attach the stop conditions to every control line.</p> <h2>Include Files</h2>
<p>A <i>super.tab</i> file can include other files by means of an entry like</p>
<p><b>:include</b><i> filename [</i><b> owner=</b><i>xxx ] [</i><b> group=</b><i>yyy  ]</i></p><p>or</p><p><b>:optinclude</b><i> file [</i><b> owner=</b><i>xxx ] [</i><b> group=</b><i>yyy  ]</i></p><p>If the <i>file</i> isn't an absolute path, it is taken to be relative to the directory containing the <i>super.tab</i> file. Include files may be nested up to the system limit on the number of simultaneously-open file descriptors.</p><p>The <b>owner=</b><i>xxx</i> option specifies that the <i>file</i> must be owned by user <i>xxx;</i> the <b>group=</b><i>yyy</i> options specifies that the <i>file</i> must belong to group <i>yyy.</i> If <b>group=</b><i>yyy</i> is specified, then the file can be group-writable; by default, the file must be writable only by owner. This can be useful for a collection of accounts that are operated together as part of a single project — the several of accounts can share <i>.supertab</i> files by <b>:include</b><i>-ing</i> files belonging to the trusted user <i>xxx</i> and/or group <i>yyy.</i> Notes:</p> <p>1. The regular root-owned <i>super.tab</i> file can also use the <i>owner=</i> or <i>group=</i> constructs, but it's not a good idea. Don't do it.</p>
<p>2. Beware of the transitive nature of this trust: the file owned by <i>xxx</i> can in turn include a file owned by yet another user. You might wind up trusting a user you didn't intend to trust!</p> <p>The difference between <b>:include</b> and <b>:optinclude</b> is that the former generates an error if the named file doesn't exist, whereas the latter (optional-include) silently ignores files that don't exist.</p>
<p><i>WARNING:</i> You should use <b>:optinclude</b> with great caution, and be sure not to depend on that file being present. It is easy to imagine a scenario in which an administrator carelessly changes an entry so that the wrong permission is granted if an :optinclude'd file was missing.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/super.tab</i></dt> 
<dd>The location of the <i>super.tab</i> file on your system.</dd> 
<dt><i>/etc/super.init</i></dt> 
<dd>The location of the <i>super.init</i> file on your system.</dd> 
<dt><i>/run/superstamps/</i>username</dt> 
<dd>Default location of the file whose <i>mtime</i> is used as the timestamp for the last time the user entered his or her password for password-requiring commands. Check your installation for the directory used on your system.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Example 1. The control line</p>

<pre>doit /usr/local/bin/doit		\
	me	\
	you@{h1,h32}	\
	ja.*:ok_j	\
	:goodguys</pre><p>allows /usr/local/bin/doit to be run setuid-root by <br/> • user <b>me</b> on any host, <br/> • user <b>you</b> on hosts <b>h1</b> and <b>h32</b>; <br/> • any users named <b>ja.*</b> in group <b>ok_j</b>; <br/> • and anybody in group <b>goodguys</b>. <br/> <br/>
</p>
<p>Example 2. The pair of control lines</p>

<pre>doit /usr/local/bin/doit		\
	u+g=smith env=TZ,TAPE	\
	password=y timeout=0	\
	jo@PublicWorkstation
doit /usr/local/bin/doit		\
	u+g=smith env=TZ,TAPE	\
	jo</pre><p>allows user <b>jo</b> to run /usr/local/bin/doit with uid = <b>smith</b>, gid = <b>smith</b>'s login gid, and keeping the environment variables TZ and TAPE in addition to the standard set. If user <b>jo</b> is at <b>PublicWorkstation</b>, the first entry will match, requiring jo's password every time the command is used; otherwise, <i>super</i> will match at the second entry, and no password is needed to run the command.</p>
<p>Example 3. Here is an entry restricting CD-ROM mounting on different hosts: <b>tas</b> is the only user who may mount CD's on <b>elgar</b>; anybody in group <b>xyz</b> may mount CD's on <b>alpha</b> or <b>delta</b>; and anybody on a host in the netgroup <b>india</b> may mount a CD on the <b>india</b> hosts. However, user <b>jo</b> may never run <i>cdmount</i>, regardless of his or her group or host (assuming that there is no overriding global pattern that permits <b>jo</b> to use the command). Note that shell-style patterns are used, not regex-style patterns.</p>

<pre>cdmount /usr/local/bin/cdmount		\
	tas@elgar		\
	:xyz@{alpha,delta}	\
	*@+india		\
	!jo
</pre> <h2>SEE ALSO</h2>
<p><b>super</b>(1).</p>

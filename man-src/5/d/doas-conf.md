---
title: "doas.conf(5)"
name: "doas-conf"
section: "5"
letter: "d"
url: "/docs/linux/man/5-doas-conf/"
description: "doas.conf – doas configuration file"
---

<p><code>doas.conf</code> – doas configuration file</p> <h2>DESCRIPTION</h2>
<p>The doas(1) utility executes commands as other users according to the rules in the <code>doas.conf</code> configuration file.</p>
<p>The rules have the following format:</p>
<p><code>permit</code>|<code>deny</code> [<var>options</var>] <var>identity</var> [<code>as</code> <var>target</var>] [<code>cmd</code> <var>command</var> [<code>args</code> ...]]</p>
<p>Rules consist of the following parts:</p>
<dl> 
<dt><code>permit</code>|<code>deny</code></dt> 
<dd>The action to be taken if this rule matches.</dd> 
<dt><var>options</var></dt> 
<dd>Options are: <dl> 
<dt><code>nopass</code></dt> 
<dd>The user is not required to enter a password.</dd> 
<dt><code>nolog</code></dt> 
<dd>Do not log successful command execution to syslogd(8).</dd> 
<dt><code>persist</code></dt> 
<dd>After the user successfully authenticates, do not ask for a password again for some time.</dd> 
<dt><code>keepenv</code></dt> 
<dd>Environment variables other than those listed in doas(1) are retained when creating the environment for the new process.</dd> 
<dt><code>setenv {</code> [<var>variable ...</var>] [<var>variable=value ...</var>] <code>}</code></dt> 
<dd>Keep or set the space-separated specified variables. Variables may also be removed with a leading ‘-’ or set using the latter syntax. If the first character of <var>value</var> is a ‘<code>$</code>’ then the value to be set is taken from the existing environment variable of the indicated name. This option is processed after the default environment has been created.</dd> </dl> </dd> 
<dt><var>identity</var></dt> 
<dd>The username to match. Groups may be specified by prepending a colon (‘:’). Numeric IDs are also accepted.</dd> 
<dt><code>as</code> <var>target</var></dt> 
<dd>The target user the running user is allowed to run the command as. The default is all users.</dd> 
<dt><code>cmd</code> <var>command</var></dt> 
<dd>The command the user is allowed or denied to run. The default is all commands. Be advised that it is best to specify absolute paths. If a relative path is specified, only a restricted <code>PATH</code> will be searched.</dd> 
<dt><code>args</code> [<var>argument ...</var>]</dt> 
<dd>Arguments to command. The command arguments provided by the user need to match those specified. The keyword <code>args</code> alone means that command must be run without any arguments.</dd>
</dl>
<p>The last matching rule determines the action taken. If no rule matches, the action is denied.</p>
<p>Comments can be put anywhere in the file using a hash mark (‘#’), and extend to the end of the current line.</p>
<p>The following quoting rules apply:</p>
<ul> <li>The text between a pair of double quotes (‘&quot;’) is taken as is.</li> <li>The backslash character (‘\’) escapes the next character, including new line characters, outside comments; as a result, comments may not be extended over multiple lines.</li> <li>If quotes or backslashes are used in a word, it is not considered a keyword.</li>
</ul> <h2>FILES</h2>
<dl> 
<dt>/etc/doas.conf</dt> 
<dd>doas(1) configuration file.</dd> 
<dt>/usr/share/doc/opendoas/examples/doas.conf</dt> 
<dd>Example configuration file.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example permits user aja to install packages from a preferred mirror; group wheel to execute commands as any user while keeping the environment variables <code>PS1</code> and <code>SSH_AUTH_SOCK</code> and unsetting <code>ENV</code>; permits tedu to run procmap as root without a password; and additionally permits root to run unrestricted commands as itself while retaining the original PATH.</p> <pre>permit persist setenv { PKG_CACHE PKG_PATH } aja cmd pkg_add
permit setenv { -ENV PS1=$DOAS_PS1 SSH_AUTH_SOCK } :wheel
permit nopass tedu as root cmd /usr/sbin/procmap
permit nopass keepenv setenv { PATH } root as root</pre> <h2>SEE ALSO</h2>
<p>doas(1), syslogd(8)</p> <h2>HISTORY</h2>
<p>The <code>doas.conf</code> configuration file first appeared in OpenBSD 5.8.</p> <h2>AUTHORS</h2>
<p>Ted Unangst &lt;<a href="mailto:tedu@openbsd.org">tedu@openbsd.org</a>&gt;</p>

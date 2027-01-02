---
title: "fapolicyd.rules(5)"
name: "fapolicyd-rules"
section: "5"
letter: "f"
url: "/docs/linux/man/5-fapolicyd-rules/"
description: "compiled.rules – compiled fapolicyd rules to determine access rights fapolicyd.rules – deprecated fapolicyd rules to determine access rights"
---

<p>compiled.rules – compiled fapolicyd rules to determine access rights fapolicyd.rules - deprecated fapolicyd rules to determine access rights</p> <h2>DESCRIPTION</h2>
<p><b>compiled.rules</b> is a file that is compiled by <b>fagenrules</b> which contains the rules that <b>fapolicyd</b> uses to make decisions about access rights. The rules follow a simple format of:</p>

<pre><b>decision perm subject : object</b></pre>
<p>They are evaluated from top to bottom with the first rule to match being used for the access control decision. The colon is mandatory to separate subject and object since they share keywords.</p>
 <h3>Decision</h3>
<p>The decision is either <i>allow</i>, <i>deny</i>, <i>allow_audit</i>, <i>deny_audit</i>, <i>allow_syslog</i>, <i>deny_syslog</i>, <i>allow_log</i>, or <i>deny_log</i>. If the rule triggers, this is the access decision that fapolicyd will tell the kernel. If the decision is one of the audit variety, then the decision will trigger a FANOTIFY audit event with all relevant information. <b>You must have at least one audit rule loaded to generate an audit event.</b> If the decision is one of the syslog variety, then the decision will trigger writing an event into syslog. If the decision is of one the log variety, then it will create an audit event and a syslog event. Regardless of the notification, any rule with a deny in the keyword will deny access and any with an allow in the keyword will allow access.</p>
 <h3>Perm</h3>
<p>Perm describes what kind permission is being asked for. The permission is either <i>open</i>, <i>execute</i>, or <i>any</i>. If none are given, then open is assumed.</p>
 <h3>Subject</h3>
<p>The subject is the process that is performing actions on system resources. The fields in the rule that describe the subject are written in a name=value format. There can be one or more subject fields. Each field is and'ed with others to decide if a rule triggers. The name values can be any of the following:</p>
 <dl> 
<dt><b>all</b></dt> 
<dd>This matches against any subject. When used, this must be the only subject in the rule.</dd> 
<dt><b>auid</b></dt> 
<dd>This is the login uid that the audit system assigns users when they log in to the system. When the audit login uid is unset, as is common for system daemons and kernel threads, the kernel value is -1 and fapolicyd reports it as 4294967295. The auid attribute is unsigned, so rules must use <b>auid=4294967295</b>; <b>auid=-1</b> is invalid. The given value may otherwise be numeric or the account name.</dd> 
<dt><b>uid</b></dt> 
<dd>This is the user id that the program is running under. The given value may be numeric or the account name.</dd> 
<dt><b>gid</b></dt> 
<dd>This is the group id that the program is running under. The given value may be numeric or the group name.</dd> 
<dt><b>sessionid</b></dt> 
<dd>This is the numeric session id that the audit system assigns to users when they log in. Daemons have a value of -1.</dd> 
<dt><b>pid</b></dt> 
<dd>This is the numeric process id that a program has.</dd> 
<dt><b>ppid</b></dt> 
<dd>This is the numeric process id of the program's parent. Note that programs that are orphaned or started directly from systemd have a ppid value of 1. Kernel threads have a ppid value of 2.</dd> 
<dt><b>trust</b></dt> 
<dd>This is a boolean describing whether it is required for the subject to be in the trust database or not. A value of 1 means its required while 0 means its not. Trust checking is extended by the integrity setting in fapolicyd.conf. When trust is used on the subject, it could be a daemon. If that daemon gets updated on disk, the trustdb will be updated to the new SHA256 hash. If the integrity setting is not none, the running daemon is not likely to be trusted unless it gets restarted. The default rules are not written in a way that this would happen. But this needs to be highlighted as it may not be obvious when writing a new rule.</dd> 
<dt><b>comm</b></dt> 
<dd>This is the shortened command name. When an interpreter starts a program, it usually renames the program to the script rather than the interpreter.</dd> 
<dt><b>exe</b></dt> 
<dd>This is the full path to the executable. Values are exact paths unless they use the explicit <b>glob:</b> pattern prefix. See <b>PATH GLOBBING</b> below. You may also use the special keyword <b>untrusted</b> to match on the subject not being listed in the rpm database.</dd> 
<dt><b>dir</b></dt> 
<dd>If you wish to match a directory, then use this by giving the full path to the directory. Its recommended to end with the / to ensure it matches a directory. There are 3 keywords that <i>dir</i> supports: <b>execdirs</b>, <b>systemdirs</b>, <b>untrusted</b>.</dd>
</dl> <dl> 
<dt><b>execdirs</b></dt> 
<dd>The <i>execdirs</i> option will match against the following list of directories:</dd>
</dl> <dl> 
<dt>/usr/</dt> 
<dd>/bin/ /sbin/ /lib/ /lib64/ /usr/libexec/</dd>
</dl> <dl> 
<dt><b>systemdirs</b></dt> 
<dd>The <i>systemdirs</i> option will match against the same list as <i>execdirs</i> but also includes /etc/.</dd> 
<dt><b>untrusted</b></dt> 
<dd>The <i>untrusted</i> option will look up the current executable's full path in the rpm database to see if the executable is known to the system. The rule will trigger if the file in question is not in the trust database. This option is <b>deprecated</b> in favor of using object <b>trust</b> with execute permission when writing rules. Rules that use <b>dir=untrusted</b> emit a deprecation warning when parsed, and this compatibility option will be removed in a future release. For compatibility with older policies, a subject <b>dir=untrusted</b> rule paired with a path object at the same rule field position will not match a trusted object. This subject/object cross-reference is obsolete; use explicit object trust rules for new policy.</dd>
</dl> <dl> 
<dt><b>ftype</b></dt> 
<dd>This option takes the mime type of a file as an argument. Mime is determined based on magic patterns files. Fapolicyd uses two precompiled magic files /usr/share/fapolicyd/fapolicyd-magic.mgc and /usr/share/misc/magic.mgc. To compile a magic file run the command <b>file -C -m &lt;magic file&gt;</b>. If you wish to check the mime type of a file while writing rules, run the following command:  <pre><b>fapolicyd-cli --ftype /path-to-file</b></pre>  </dd> 
<dt><b>pattern</b></dt> 
<dd>There are various ways that an attacker may try to execute code that may reveal itself in the pattern of file accesses made during program startup. This rule can take one of several options depending on which access patterns is wished to be blocked. Fapolicyd is able to detect these different access patterns and provide the access decision as soon as it identifies the pattern. The pattern type can be any of:  </dd>
</dl> <dl> 
<dt><b>normal</b></dt> 
<dd>This matches against any ELF program that is dynamically linked.</dd> 
<dt><b>ld_so</b></dt> 
<dd>This matches against access patterns that indicate that the program is being started directly by the runtime linker.</dd> 
<dt><b>ld_preload</b></dt> 
<dd>This matches against access patterns that indicate that the program is being started with either LD_PRELOAD or LD_AUDIT present in the environment. Note that even without this rule, you have protection against LD_PRELOAD of unknown binaries when the rules are written such that trust is used to determine if a library should be opened. In that case, the preloaded library would be denied but the application will still execute. This rule makes it so that even trusted libraries can be denied and the application will not execute.</dd> 
<dt><b>static</b></dt> 
<dd>This matches against ELF files that are statically linked.</dd>
</dl>   <h3>Object</h3>
<p>The object is the file that the subject is interacting with. The fields in the rule that describe the object are written in a name=value format. There can be one or more object fields. Each field is and'ed with others to decide if a rule triggers. The name values can be any of the following:</p>
 <dl> 
<dt><b>all</b></dt> 
<dd>This matches against any object. When used, this must be the only object in the rule.</dd> 
<dt><b>path</b></dt> 
<dd>This is the full path to the file that will be accessed. Values are exact paths unless they use the explicit <b>glob:</b> pattern prefix. See <b>PATH GLOBBING</b> below. You may also use the special keyword <b>untrusted</b> to match on the object not being listed in the rpm database.</dd> 
<dt><b>dir</b></dt> 
<dd>If you wish to match on access to any file in a directory, then use this by giving the full path to the directory. Its recommended to end with the / to ensure it matches a directory. There are 3 keywords that <i>dir</i> supports: <b>execdirs</b>, <b>systemdirs</b>, <b>untrusted</b>. See the <b>dir</b> option under Subject for an explanation of these keywords.</dd> 
<dt><b>device</b></dt> 
<dd>This option will match against the device that the file being accessed resides on. To use it, start with /dev/ and add the target device name.</dd> 
<dt><b>ftype</b></dt> 
<dd>This option matches against the mime type of the file being accessed. See <b>ftype</b> under Subject for more information on determining the mime type.</dd> 
<dt><b>trust</b></dt> 
<dd>This is a boolean describing whether it is required for the object to be in the trust database or not. A value of 1 means its required while 0 means its not. Trust checking is extended by the integrity setting in fapolicyd.conf.</dd> 
<dt><b>FILE_HASH</b></dt> 
<dd>(the legacy keyword <b>SHA256HASH</b> is still accepted) This option matches against the hash of the file being accessed. The accepted hash length follows the trust source, so RPM entries built with SHA512 store SHA512 digests while other sources may continue to provide SHA256. The hash in the rules should be all lowercase letters and do NOT start with 0x. Lowercase is the default output of sha256sum and sha512sum. The SHA256HASH keyword remains for compatibility but is deprecated; prefer FILE_HASH for new rules.</dd>
</dl>  <h2>QUOTED VALUES</h2>
<p>Rule fields are separated by spaces. Enclose a complete string value in double quotes when it contains a space. The surrounding quotes are syntax and are not part of the value used for matching. This applies consistently to subject <b>exe ,</b> subject and object <b>dir ,</b> and object <b>path</b>:</p>

<pre><b>allow perm=execute all : dir=&quot;/tmp/first last/&quot;</b>
<b>allow perm=execute exe=&quot;/tmp/first last/tool&quot; : all</b>
<b>allow perm=execute all : path=&quot;/tmp/first last/tool&quot;</b></pre>
<p>Double quotes can also be used in named string-set definitions and in each comma-separated string value. Within a quoted value, a backslash before a double quote or another backslash represents that character. Other backslashes are preserved, so glob patterns retain their normal backslash behavior.</p>
<p>Percent escapes are not interpreted in rules. For example, <b>dir=&quot;/tmp/first%20last/&quot;</b> matches a literal percent sign followed by <b>20</b>, not a space. A backslash before a space and shell-style single quotes are not rule-file quoting forms; double quotes are the only supported way to include a literal space in a rule value.</p>
 <h2>PATH GLOBBING</h2>
<p>Rule values use exact matching by default. Prefix a value with <b>glob:</b> to request pattern matching. This explicit marker distinguishes exact paths from patterns, so path names containing literal <b>*</b>, <b>?</b>, or <b>[</b> characters keep their historical exact-match meaning. For example, <b>path=/tmp/name[1]</b> matches only that literal path, while <b>path=glob:/tmp/name[1]</b> uses <b>[1]</b> as a bracket expression and matches <b>/tmp/name1</b>.</p>
<p>The <b>glob:</b> prefix is supported only by the subject <b>exe</b> and object <b>path</b> attributes, and the pattern after the prefix must be an absolute path. The <b>dir</b> attribute remains a literal directory prefix; use it instead of a glob when a rule applies to a complete subtree rooted at a fixed directory. An unmarked <b>dir</b> value containing metacharacters remains literal. A <b>glob:</b> value assigned to <b>dir</b>, or to any attribute other than <b>exe</b> and <b>path</b>, is a rule error, including when the value comes from a named set. Use subject <b>exe</b> or object <b>path</b> when glob matching is required.</p>
<p>The pattern following <b>glob:</b> uses <b><a href="/docs/linux/man/3-fnmatch/">fnmatch</a></b>(3) syntax. A <b>*</b> matches zero or more characters, <b>?</b> matches one character, and bracket expressions such as <b>[0-9]</b> match one character from the expression. Matching is case-sensitive and must cover the complete path. Wildcards do not match a slash, so each variable path component must be written explicitly. A wildcard does not match a leading period in a path component unless the period appears explicitly in the pattern. Backslash quotes a metacharacter. Recursive <b>**</b> globstar matching is not supported.</p>
<p>When a glob value contains a space, quote the complete value, including the <b>glob:</b> prefix. For example:</p>

<pre><b>allow perm=execute all : path=&quot;glob:/tmp/first last/*&quot;</b>
<b>allow perm=execute exe=&quot;glob:/tmp/first last/*&quot; : all</b></pre>
<p>The quotes are removed before glob validation and matching. The <b>dir</b> attribute remains a literal prefix and does not accept a quoted or unquoted <b>glob:</b> value.</p>
<p>Bracket ranges such as <b>[a-z]</b> and named character classes such as <b>[[:alpha:]]</b> use the locale active in the daemon. Avoid ranges and named classes when policy must produce identical matches in every locale; use exact alternatives or enumerate the intended characters instead.</p>
<p>For example, <b>glob:/home/*/bin/tool</b> matches <b>/home/alice/bin/tool</b> but not <b>/home/alice/project/bin/tool</b> or <b>/home/.admin/bin/tool</b>. Each pattern in a comma-separated attribute value or named string set needs its own <b>glob:</b> prefix. Exact paths and patterns may be mixed in the same set. Rule order is unchanged: rules are evaluated from top to bottom, and the first complete rule match determines the decision.</p>
<p>The concrete object <b>path</b> is obtained from the event file descriptor through <i>/proc/self/fd/</i>, and the subject <b>exe</b> path is obtained through <i>/proc/PID/exe</i>. Symbolic links have therefore already been followed, so a rule normally matches the reported target path rather than the symbolic link name used by the application. Hard links and mount aliases can expose different concrete paths for the same inode; policy that must cover those aliases needs an exact value or pattern for each reported path.</p>
<p>Globbing selects paths; it does not expand the pattern, alter the path reported in logs, or make matching files trusted. Trust database entries continue to use concrete paths. An allow rule for a user-writable location should normally pair an object <b>path</b> glob with object <b>trust=1</b> or an explicit <b>FILE_HASH</b> constraint. A subject <b>exe</b> glob in a user-writable location should normally require subject <b>trust=1</b>. Otherwise, any file whose name fits the pattern can receive the allow decision. Prefer exact paths, named sets of exact paths, or <b>dir</b> when they express the policy because exact and prefix matching are less expensive than glob evaluation.</p>

<pre><b>deny_audit perm=execute all : path=glob:/opt/vendor/product-*/bin/tool</b>
<b>allow perm=execute all : path=glob:/home/*/bin/tool trust=1</b></pre>
 <h2>SETS</h2>
<p>Set is a named group of values of the same type. Fapolicyd internally distinguishes between INT and STRING set types. You can define your own set and use it as a value for a specific rule attribute. The definition is in key=value syntax and starts with a set name. The set name has to start with '%' and the rest is alphanumeric or '_'. The value is a comma separated list. The set type is inherited from the first item in the list. If that can be turned into number then whole list is expected to carry numbers. One can use these sets as a value for subject and object attributes. It is also possible to use a plain list as an attribute value without previous definition. The assigned set has to match the attribute type. It is not possible set groups for TRUST and PATTERN attributes.</p>

 <h3>SETS EXAMPLES</h3>
<pre><b># definition</b>
<b># string set</b>
<b>%python=/usr/bin/python2.7,/usr/bin/python3.6</b>
<b>allow exe=%python : all trust=1</b>
<b>#</b>
<b># definition</b>
<b># number set</b>
<b>%uuids=0,1000</b>
<b>allow uid=%uuids : all</b></pre>
 <h3>LANGUAGE SET EXTENSIONS</h3>
<p>The installed <b>%languages</b> set identifies MIME types that policy treats as language or interpreter content. A package may add a MIME type without modifying the distribution-owned definition by placing a naturally ordered macro fragment after <i>10-languages.rules</i> and before policy rules. For example, <i>11-vendor-languages.rules</i> can contain:</p>

<pre><b>%languages+=application/x-vendor-script</b></pre>
<p>The <b>+=</b> form is available only for <b>%languages</b>. It requires the base set to have been defined already, does not replace it, and treats an existing MIME type as a no-op. Run <b>fagenrules</b> after adding or removing a fragment. The added value must also be a MIME type emitted by fapolicyd's file type detector or the system magic database; adding it to the set alone does not add file type detection.</p>
 <h2>NOTES</h2>
<p>When writing rules, you should keep them focused to one goal and store them in one file. These rule files are kept in the /etc/fapolicyd/rules.d directory. During daemon startup, <b>fagenrules</b> will run and compile all these component files into one master file, compiled.rules. See the <b>fagenrules</b> man page for more information.</p>
<p>When you are writing a rule for the execute permission, remember that the file to be executed is an <b>object.</b> For example, you type ssh into the shell. The shell calls execve on /usr/bin/ssh. At that instant in time, ssh is the object that bash is working on. However, if you are blocking execution <i>from</i> a specific program, then you would normally state the program on the subject side and use <i>all</i> for the object side.</p>
<p>If you are writing rules that use patterns, just select <i>any</i> as the permission to be clear that this applies to anything. In reality, pattern matching ignores the permission but the suggestion is for documentation purposes.</p>
<p>Some interpreters do not immediately read all lines of input. Rather, they read content as needed until they get to end of file. This means that if they do stuff like networking or sleeping or anything that takes time, someone with the privileges to modify the file can add to it after the file's integrity has been checked. This is not unique to fapolicyd, it's simply how things work. Make sure that trusted file permissions are not excessive so that no unexpected file content modifications can occur.</p>
 <h2>EXAMPLES</h2>
<p>The following rules illustrate the rule syntax.</p>

<pre><b>deny_audit perm=open exe=/usr/bin/wget : dir=/tmp</b>
<b>allow perm=open exe=/usr/bin/python3.7 : ftype=text/x-python trust=1</b>
<b>deny_audit perm=any pattern ld_so : all</b>
<b>deny perm=any all : all</b></pre>
 <h2>SEE ALSO</h2>
<p><b>fapolicyd</b>(8), <b>fagenrules (8),</b> <b>fapolicyd-cli</b>(8), <b><a href="/docs/linux/man/3-fnmatch/">fnmatch</a></b>(3), and <b>fapolicyd.conf</b>(5)</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>

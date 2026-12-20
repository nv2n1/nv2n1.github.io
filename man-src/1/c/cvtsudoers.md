---
title: "cvtsudoers(1)"
name: "cvtsudoers"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cvtsudoers/"
description: "cvtsudoers – convert between sudoers file formats"
---

<p><code>cvtsudoers</code> – convert between sudoers file formats</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>cvtsudoers</code></td> <td>[<code>-ehMpV</code>] [<code>-b</code> <var>dn</var>] [<code>-c</code> <var>conf_file</var>] [<code>-d</code> <var>deftypes</var>] [<code>-f</code> <var>output_format</var>] [<code>-i</code> <var>input_format</var>] [<code>-I</code> <var>increment</var>] [<code>-l</code> <var>log_file</var>] [<code>-m</code> <var>filter</var>] [<code>-o</code> <var>output_file</var>] [<code>-O</code> <var>start_point</var>] [<code>-P</code> <var>padding</var>] [<code>-s</code> <var>sections</var>] [<var>input_file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>cvtsudoers</code> utility accepts one or more security policies in either <i>sudoers</i> or LDIF format as input, and generates a single policy of the specified format as output. The default input format is <i>sudoers</i>. The default output format is LDIF. It is only possible to convert a policy file that is syntactically correct.</p>
<p>If no <var>input_file</var> is specified, or if it is ‘<code>-</code>’, the policy is read from the standard input. Input files may be optionally prefixed with a host name followed by a colon (‘<code>:</code>’) to make the policy rules specific to a host when merging multiple files. By default, the result is written to the standard output.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-b</code> <var>dn</var>, <code>--base</code>=<var>dn</var></dt> 
<dd>The base DN (distinguished name) that will be used when performing LDAP queries. Typically this is of the form “ou=SUDOers,dc=my-domain,dc=com” for the domain my-domain.com. If this option is not specified, the value of the <code>SUDOERS_BASE</code> environment variable will be used instead. Only necessary when converting to LDIF format.</dd> 
<dt><code>-c</code> <var>conf_file</var>, <code>--config</code>=<var>conf_file</var></dt> 
<dd>Specify the path to the configuration file. Defaults to /etc/cvtsudoers.conf.</dd> 
<dt><code>-d</code> <var>deftypes</var>, <code>--defaults</code>=<var>deftypes</var></dt> 
<dd>Only convert <i>Defaults</i> entries of the specified types. One or more <i>Defaults</i> types may be specified, separated by a comma (‘<code>,</code>’). The supported types are: <dl> 
<dt>all</dt> 
<dd>All Defaults entries.</dd> 
<dt>global</dt> 
<dd>Global Defaults entries that are applied regardless of user, runas, host, or command.</dd> 
<dt>user</dt> 
<dd>Per-user Defaults entries.</dd> 
<dt>runas</dt> 
<dd>Per-runas user Defaults entries.</dd> 
<dt>host</dt> 
<dd>Per-host Defaults entries.</dd> 
<dt>command</dt> 
<dd>Per-command Defaults entries.</dd> </dl> <p>See the <b>Defaults</b> section in <a href="/docs/linux/man/5-sudoers/">sudoers</a>(5) for more information.</p> <p>If the <code>-d</code> option is not specified, all <i>Defaults</i> entries will be converted.</p> </dd> 
<dt><code>-e</code>, <code>--expand-aliases</code></dt> 
<dd>Expand aliases in <var>input_file</var>. Aliases are preserved by default when the output <var>format</var> is JSON or sudoers.</dd> 
<dt><code>-f</code> <var>output_format</var>, <code>--output-format</code>=<var>output_format</var></dt> 
<dd>Specify the output format (case-insensitive). The following formats are supported: <dl> 
<dt>CSV</dt> 
<dd>CSV (comma-separated value) files are often used by spreadsheets and report generators. See CSV output format for more details.</dd> 
<dt>JSON</dt> 
<dd>JSON (JavaScript Object Notation) files are usually easier for third-party applications to consume than the traditional <i>sudoers</i> format. The various values have explicit types which removes much of the ambiguity of the <i>sudoers</i> format. See JSON output format for more details.</dd> 
<dt>LDIF</dt> 
<dd>LDIF (LDAP Data Interchange Format) files can be imported into an LDAP server for use with sudoers.ldap(5). <p>Conversion to LDIF has the following limitations:</p> <ul> <li>Command, host, runas, and user-specific Defaults lines cannot be translated as they don't have an equivalent in the sudoers LDAP schema.</li> <li>Command, host, runas, and user aliases are not supported by the sudoers LDAP schema so they are expanded during the conversion.</li> </ul> </dd> 
<dt>sudoers</dt> 
<dd>Traditional sudoers format. A new sudoers file will be reconstructed from the parsed input file. Comments are not preserved and data from any include files will be output inline.</dd> </dl> </dd> 
<dt><code>--group-file</code>=<var>file</var></dt> 
<dd>When the <code>-M</code> option is also specified, perform group queries using <var>file</var> instead of the system group database.</dd> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Display a short help message to the standard output and exit.</dd> 
<dt><code>-i</code> <var>input_format</var>, <code>--input-format</code>=<var>input_format</var></dt> 
<dd>Specify the input format. The following formats are supported: <dl> 
<dt>LDIF</dt> 
<dd>LDIF (LDAP Data Interchange Format) files can be exported from an LDAP server to convert security policies used by sudoers.ldap(5). If a base DN (distinguished name) is specified, only sudoRole objects that match the base DN will be processed. Not all sudoOptions specified in a sudoRole can be translated from LDIF to sudoers format.</dd> 
<dt>sudoers</dt> 
<dd>Traditional sudoers format. This is the default input format.</dd> </dl> </dd> 
<dt><code>-I</code> <var>increment</var>, <code>--increment</code>=<var>increment</var></dt> 
<dd>When generating LDIF output, increment each sudoOrder attribute by the specified number. Defaults to an increment of 1.</dd> 
<dt><code>-l</code> <var>log_file</var>, <code>--logfile</code>=<var>log_file</var></dt> 
<dd>Log conversion warnings to <var>log_file</var> instead of to the standard error. This is particularly useful when merging multiple <i>sudoers</i> files, which can generate a large number of warnings.</dd> 
<dt><code>-m</code> <var>filter</var>, <code>--match</code>=<var>filter</var></dt> 
<dd>Only output rules that match the specified <var>filter</var>. A <var>filter</var> expression is made up of one or more <b>key =</b> <var>value</var> pairs, separated by a comma (‘<code>,</code>’). The <b>key</b> may be “cmnd” (or “cmd”), “host”, “group”, or “user”. For example, <b>user</b> = <var>operator</var> or <b>host</b> = <var>www</var>. An upper-case <i>Cmnd_Alias</i>, <i>Host_alias</i>, or <i>User_Alias</i> may be specified as the “cmnd”, “host”, or “user”. <p>A matching <i>sudoers</i> rule may also include users, groups, and hosts that are not part of the <var>filter</var>. This can happen when a rule includes multiple users, groups, or hosts. To prune out any non-matching user, group, or host from the rules, the <code>-p</code> option may be used.</p> <p>By default, the password and group databases are not consulted when matching against the filter so the users and groups do not need to be present on the local system (see the <code>-M</code> option). Only aliases that are referenced by the filtered policy rules will be displayed.</p> </dd> 
<dt><code>-M</code>, <code>--match-local</code></dt> 
<dd>When the <code>-m</code> option is also specified, use password and group database information when matching users and groups in the filter. Only users and groups in the filter that exist on the local system will match, and a user's groups will automatically be added to the filter. If the <code>-M</code> is <i>not</i> specified, users and groups in the filter do not need to exist on the local system, but all groups used for matching must be explicitly listed in the filter.</dd> 
<dt><code>-o</code> <var>output_file</var>, <code>--output</code>=<var>output_file</var></dt> 
<dd>Write the converted output to <var>output_file</var>. If no <var>output_file</var> is specified, or if it is ‘<code>-</code>’, the converted <i>sudoers</i> policy will be written to the standard output.</dd> 
<dt><code>-O</code> <var>start_point</var>, <code>--order-start</code>=<var>start_point</var></dt> 
<dd>When generating LDIF output, use the number specified by <var>start_point</var> in the sudoOrder attribute of the first sudoRole object. Subsequent sudoRole object use a sudoOrder value generated by adding an <var>increment</var>, see the <code>-I</code> option for details. Defaults to a starting point of 1. A starting point of 0 will disable the generation of sudoOrder attributes in the resulting LDIF file.</dd> 
<dt><code>--passwd-file</code>=<var>file</var></dt> 
<dd>When the <code>-M</code> option is also specified, perform passwd queries using <var>file</var> instead of the system passwd database.</dd> 
<dt><code>-p</code>, <code>--prune-matches</code></dt> 
<dd>When the <code>-m</code> option is also specified, <code>cvtsudoers</code> will prune out non-matching users, groups, and hosts from matching entries.</dd> 
<dt><code>-P</code> <var>padding</var>, <code>--padding</code>=<var>padding</var></dt> 
<dd>When generating LDIF output, construct the initial sudoOrder value by concatenating <var>order_start</var> and <var>increment</var>, padding the <var>increment</var> with zeros until it consists of <var>padding</var> digits. For example, if <var>order_start</var> is 1027, <var>padding</var> is 3, and <var>increment</var> is 1, the value of sudoOrder for the first entry will be 1027000, followed by 1027001, 1027002, etc. If the number of sudoRole entries is larger than the padding would allow, <code>cvtsudoers</code> will exit with an error. By default, no padding is performed.</dd> 
<dt><code>-s</code> <var>sections</var>, <code>--suppress</code>=<var>sections</var></dt> 
<dd>Suppress the output of specific <var>sections</var> of the security policy. One or more section names may be specified, separated by a comma (‘<code>,</code>’). The supported section name are: <b>defaults</b>, <b>aliases</b> and <b>privileges</b> (which may be shortened to <b>privs</b>).</dd> 
<dt><code>-V</code>, <code>--version</code></dt> 
<dd>Print the <code>cvtsudoers</code> and <i>sudoers</i> grammar versions and exit.</dd>
</dl> <h3>Merging multiple files</h3>
<p>When multiple input files are specified, <code>cvtsudoers</code> will attempt to merge them into a single policy file. It is assumed that user and group names are consistent among the policy files to be merged. For example, user “bob” on one host is the same as user “bob” on another host.</p>
<p>When merging policy files, it is possible to prefix the input file name with a host name, separated by a colon (‘<code>:</code>’). When the files are merged, the host name will be used to restrict the policy rules to that specific host where possible.</p>
<p>The merging process is performed as follows:</p>
<ul> <li>Each input file is parsed into internal sudoers data structures.</li> <li>Aliases are merged and renamed as necessary to avoid conflicts. In the event of a conflict, the first alias found is left as-is and subsequent aliases of the same name are renamed with a numeric suffix separated with a underscore (‘<code>_</code>’). For example, if there are two different aliases named <code>SERVERS</code>, the first will be left as-is and the second will be renamed <code>SERVERS_1</code>. References to the renamed alias are also updated in the policy file. Duplicate aliases (those with identical contents) are pruned.</li> <li>Defaults settings are merged and duplicates are removed. If there are conflicts in the Defaults settings, a warning is emitted for each conflict. If a host name is specified with the input file, <code>cvtsudoers</code> will change the global Defaults settings in that file to be host-specific. A warning is emitted for command, user, or runas-specific Defaults settings which cannot be made host-specific.</li> <li>Per-user rules are merged and duplicates are removed. If a host name is specified with the input file, <code>cvtsudoers</code> will change rules that specify a host name of <b>ALL</b> to the host name associated with the policy file being merged. The merging of rules is currently fairly simplistic but will be improved in a later release.</li>
</ul>
<p>It is possible to merge policy files with differing formats.</p> <h3>The cvtsudoers.conf file</h3>
<p>Options in the form “keyword = value” may also be specified in a configuration file, /etc/cvtsudoers.conf by default. The following keywords are recognized:</p>
<dl> 
<dt><b>defaults =</b> <var>deftypes</var></dt> 
<dd>See the description of the <code>-d</code> command line option.</dd> 
<dt><b>expand_aliases =</b> <var>yes</var> | <var>no</var></dt> 
<dd>See the description of the <code>-e</code> command line option.</dd> 
<dt><b>group_file =</b> <var>file</var></dt> 
<dd>See the description of the <code>--group-file</code> command line option.</dd> 
<dt><b>input_format =</b> <var>ldif</var> | <var>sudoers</var></dt> 
<dd>See the description of the <code>-i</code> command line option.</dd> 
<dt><b>match =</b> <var>filter</var></dt> 
<dd>See the description of the <code>-m</code> command line option.</dd> 
<dt><b>match_local =</b> <var>yes</var> | <var>no</var></dt> 
<dd>See the description of the <code>-M</code> command line option.</dd> 
<dt><b>order_increment =</b> <var>increment</var></dt> 
<dd>See the description of the <code>-I</code> command line option.</dd> 
<dt><b>order_start =</b> <var>start_point</var></dt> 
<dd>See the description of the <code>-O</code> command line option.</dd> 
<dt><b>output_format =</b> <var>csv</var> | <var>json</var> | <var>ldif</var> | <var>sudoers</var></dt> 
<dd>See the description of the <code>-f</code> command line option.</dd> 
<dt><b>padding =</b> <var>padding</var></dt> 
<dd>See the description of the <code>-P</code> command line option.</dd> 
<dt><b>passwd_file =</b> <var>file</var></dt> 
<dd>See the description of the <code>--passwd-file</code> command line option.</dd> 
<dt><b>prune_matches =</b> <var>yes</var> | <var>no</var></dt> 
<dd>See the description of the <code>-p</code> command line option.</dd> 
<dt><b>sudoers_base =</b> <var>dn</var></dt> 
<dd>See the description of the <code>-b</code> command line option.</dd> 
<dt><b>suppress =</b> <var>sections</var></dt> 
<dd>See the description of the <code>-s</code> command line option.</dd>
</dl>
<p>Options on the command line will override values from the configuration file.</p> <h3>JSON output format</h3>
<p>The <i>sudoers</i> JSON format may contain any of the following top-level objects:</p>
<dl> 
<dt>Defaults</dt> 
<dd>An array of objects, each containing an <i>Options</i> array and an optional <i>Binding</i> array. <p>The <i>Options</i> array consists of one or more objects, each containing a “name:value” pair that corresponds to a <i>sudoers</i> <i>Defaults</i> setting. <i>Options</i> that operate on a list will also include an <i>operation</i> entry in the object, with a value of “list_assign” for ‘<code>=</code>’, “list_add” for ‘<code>+=</code>’, or “list_remove” for ‘<code>-=</code>’.</p> <p>The optional <i>Binding</i> array consists of one or more objects, each containing a “name:value” pair and an optional <i>negated</i> entry, which will negate any comparison performed with the object. If a <i>Binding</i> is present, the setting will only take effect if one of the specified <i>command</i>, <i>hostname</i>, <i>netgroup</i>, <i>networkaddr</i>, <i>nonunixgid</i>, <i>nonunixgroup</i>, <i>usergid</i>, <i>usergroup</i>, <i>userid</i>, <i>username</i>, or alias entries match.</p> <p>For example, the following <i>sudoers</i> entry:</p> <pre>Defaults@somehost set_home, env_keep += DISPLAY</pre> <p>converts to:</p> <pre>&quot;Defaults&quot;: [
    {
        &quot;Binding&quot;: [
            { &quot;hostname&quot;: &quot;somehost&quot; }
        ],
        &quot;Options&quot;: [
            { &quot;set_home&quot;: true },
            {
                &quot;operation&quot;: &quot;list_add&quot;,
                &quot;env_keep&quot;: [
                    &quot;DISPLAY&quot;
                ]
            }
        ]
    }
]</pre> </dd> 
<dt>User_Aliases</dt> 
<dd>A JSON object containing one or more <i>sudoers</i> <i>User_Alias</i> entries where each named alias has as its value an array containing one or more objects. Each object contains a “name:value” pair and an optional <i>negated</i> entry, which will negate any comparison performed with the object. The name may be one of <i>netgroup</i>, <i>nonunixgid</i>, <i>nonunixgroup</i>, <i>useralias</i>, <i>usergid</i>, <i>usergroup</i>, <i>userid</i>, or <i>username</i>. <p>For example, the following <i>sudoers</i> entry:</p> <pre>User_Alias SYSADMIN = will, %wheel, +admin</pre> <p>converts to:</p> <pre>&quot;User_Aliases&quot;: {
    &quot;SYSADMIN&quot;: [
        { &quot;username&quot;: &quot;will&quot; },
        { &quot;usergroup&quot;: &quot;wheel&quot; },
        { &quot;netgroup&quot;: &quot;admin&quot; }
    ]
}</pre> </dd> 
<dt>Runas_Aliases</dt> 
<dd>A JSON object containing one or more <i>sudoers</i> <i>Runas_Alias</i> entries, where each named alias has as its value an array containing one or more objects. Each object contains a “name:value” pair and an optional <i>negated</i> entry, which will negate any comparison performed with the object. The name may be one of <i>netgroup</i>, <i>nonunixgid</i>, <i>nonunixgroup</i>, <i>runasalias</i>, <i>usergid</i>, <i>usergroup</i>, <i>userid</i>, or <i>username</i>. <p>For example, the following <i>sudoers</i> entry:</p> <pre>Runas_Alias DB = oracle, sybase : OP = root, operator</pre> <p>converts to:</p> <pre>&quot;Runas_Aliases&quot;: {
    &quot;DB&quot;: [
        { &quot;username&quot;: &quot;oracle&quot; },
        { &quot;username&quot;: &quot;sybase&quot; }
    ],
    &quot;OP&quot;: [
        { &quot;username&quot;: &quot;root&quot; },
        { &quot;username&quot;: &quot;operator&quot; }
    ]
}</pre> </dd> 
<dt>Host_Aliases</dt> 
<dd>A JSON object containing one or more <i>sudoers</i> <i>Host_Alias</i> entries where each named alias has as its value an array containing one or more objects. Each object contains a “name:value” pair and an optional <i>negated</i> entry, which will negate any comparison performed with the object. The name may be one of <i>hostalias</i>, <i>hostname</i>, <i>netgroup</i>, or <i>networkaddr</i>. <p>For example, the following <i>sudoers</i> entries:</p> <pre>Host_Alias DORMNET = 128.138.243.0, 128.138.204.0/24
Host_Alias SERVERS = boulder, refuge</pre> <p>convert to:</p> <pre>&quot;Host_Aliases&quot;: {
    &quot;DORMNET&quot;: [
        { &quot;networkaddr&quot;: &quot;128.138.243.0&quot; },
        { &quot;networkaddr&quot;: &quot;128.138.204.0/24&quot; }
    ],
    &quot;SERVERS&quot;: [
        { &quot;hostname&quot;: &quot;boulder&quot; },
        { &quot;hostname&quot;: &quot;refuge&quot; }
    ]
}</pre> </dd> 
<dt>Cmnd_Aliases</dt> 
<dd>A JSON object containing one or more <i>sudoers</i> <i>Cmnd_Alias</i> entries where each named alias has as its value an array containing one or more objects. Each object contains a “name:value” pair and an optional <i>negated</i> entry, which will negate any comparison performed with the object. The name may be either another <i>cmndalias</i> or a <i>command</i>. For example, the following <i>sudoers</i> entries: <pre>Cmnd_Alias SHELLS = /bin/bash, /bin/csh, /bin/sh, /bin/zsh
Cmnd_Alias VIPW = /usr/bin/chpass, /usr/bin/chfn, /usr/bin/chsh, \
                  /usr/bin/passwd, /usr/sbin/vigr, /usr/sbin/vipw</pre> <p>convert to:</p> <pre>&quot;Cmnd_Aliases&quot;: {
    &quot;SHELLS&quot;: [
        { &quot;command&quot;: &quot;/bin/bash&quot; },
        { &quot;command&quot;: &quot;/bin/csh&quot; },
        { &quot;command&quot;: &quot;/bin/sh&quot; },
        { &quot;command&quot;: &quot;/bin/zsh&quot; }
    ],
    &quot;VIPW&quot;: [
        { &quot;command&quot;: &quot;/usr/bin/chpass&quot; },
        { &quot;command&quot;: &quot;/usr/bin/chfn&quot; },
        { &quot;command&quot;: &quot;/usr/bin/chsh&quot; },
        { &quot;command&quot;: &quot;/usr/bin/passwd&quot; },
        { &quot;command&quot;: &quot;/usr/sbin/vigr&quot; },
        { &quot;command&quot;: &quot;/usr/sbin/vipw&quot; }
    ]
}</pre> </dd> 
<dt>User_Specs</dt> 
<dd>A JSON array containing one or more objects, each representing a <i>sudoers</i> User_Spec. Each object in the <i>User_Specs</i> array should contain a <i>User_List</i> array, a <i>Host_List</i> array and a <i>Cmnd_Specs</i> array. <p>A <i>User_List</i> consists of one or more objects. Each object contains a “name:value” pair and an optional <i>negated</i> entry, which will negate any comparison performed with the object. The name may be one of <i>netgroup</i>, <i>nonunixgid</i>, <i>nonunixgroup</i>, <i>useralias</i>, <i>usergid</i>, <i>usergroup</i>, <i>userid</i>, or <i>username</i>. If <i>username</i> is set to the special value <b>ALL</b>, it will match any user.</p> <p>A <i>Host_List</i> consists of one or more objects. Each object contains a “name:value” pair and an optional <i>negated</i> entry, which will negate any comparison performed with the object. The name may be one of <i>hostalias</i>, <i>hostname</i>, <i>netgroup</i>, or <i>networkaddr</i>. If <i>hostname</i> is set to the special value <b>ALL</b>, it will match any host.</p> <p>The <i>Cmnd_Specs</i> array consists of one or more JSON objects describing a command that may be run. Each <i>Cmnd_Specs</i> is made up of a <i>Commands</i> array, an optional <i>runasusers</i> array, an optional <i>runasgroups</i> array, and an optional <i>Options</i> array.</p> <p>The <i>Commands</i> array consists of one or more objects containing “name:value” pair elements. The following names and values are supported:</p> <dl> 
<dt>command</dt> 
<dd>A string containing the command to run. The special value <b>ALL</b> it will match any command.</dd> 
<dt>negated</dt> 
<dd>A boolean value that, if true, will negate any comparison performed with the object.</dd> 
<dt>sha224</dt> 
<dd>One or more SHA224 digests for the <i>command</i> in string form. Multiple digests of the same type are stored as an array.</dd> 
<dt>sha256</dt> 
<dd>One or more SHA256 digests for the <i>command</i> in string form. Multiple digests of the same type are stored as an array.</dd> 
<dt>sha384</dt> 
<dd>One or more SHA384 digests for the <i>command</i> in string form. Multiple digests of the same type are stored as an array.</dd> 
<dt>sha512</dt> 
<dd>One or more SHA512 digests for the <i>command</i> in string form. Multiple digests of the same type are stored as an array.</dd> </dl> <p>The <i>runasusers</i> array consists of objects describing users the command may be run as. Each object contains a “name:value” pair and an optional <i>negated</i> entry, which will negate any comparison performed with the object. The name may be one of <i>netgroup</i>, <i>nonunixgid</i>, <i>nonunixgroup</i>, <i>runasalias</i>, <i>usergid</i>, <i>usergroup</i>, <i>userid</i>, or <i>username</i>. If <i>username</i> is set to the special value <b>ALL</b>, it will match any user. If <i>username</i> is set to the empty string “”, it will match the invoking user.</p> <p>The <i>runasgroups</i> array consists of objects describing groups the command may be run as. Each object contains a “name:value” pair and an optional <i>negated</i> entry, which will negate any comparison performed with the object. The name may be one of <i>runasalias</i>, <i>usergid</i>, or <i>usergroup</i>. If <i>usergroup</i> is set to the special value <b>ALL</b>, it will match any group.</p> <p>The <i>Options</i> array is of the same format as the one in the <i>Defaults</i> object. Any <i>Tag_Spec</i> entries in <i>sudoers</i> are converted to <i>Options</i>. A user with “sudo ALL” privileges will automatically have the <i>setenv</i> option enabled to match the implicit behavior provided by <i>sudoers</i>.</p> <p>For example, the following <i>sudoers</i> entry:</p> <pre>millert ALL = (ALL : ALL) NOPASSWD: ALL, !/usr/bin/id</pre> <p>converts to:</p> <pre>&quot;User_Specs&quot;: [
    {
        &quot;User_List&quot;: [
            { &quot;username&quot;: &quot;millert&quot; }
        ],
        &quot;Host_List&quot;: [
            { &quot;hostname&quot;: &quot;ALL&quot; }
        ],
        &quot;Cmnd_Specs&quot;: [
            {
                &quot;runasusers&quot;: [
                    { &quot;username&quot;: &quot;ALL&quot; }
                ],
                &quot;runasgroups&quot;: [
                    { &quot;usergroup&quot;: &quot;ALL&quot; }
                ],
                &quot;Options&quot;: [
                    { &quot;authenticate&quot;: false },
                    { &quot;setenv&quot;: true }
                ],
                &quot;Commands&quot;: [
                    { &quot;command&quot;: &quot;ALL&quot; },
                    {
                        &quot;command&quot;: &quot;/usr/bin/id&quot;,
                        &quot;negated&quot;: true
                    }
                ]
            }
        ]
    }
]</pre> </dd>
</dl> <h3>CSV output format</h3>
<p>CSV (comma-separated value) files are often used by spreadsheets and report generators. For CSV output, <code>cvtsudoers</code> double quotes strings that contain commas. For each literal double quote character present inside the string, two double quotes are output. This method of quoting commas is compatible with most spreadsheet programs.</p>
<p>There are three possible sections in <code>cvtsudoers</code>'s CSV output, each separated by a blank line:</p>
<dl> 
<dt>defaults</dt> 
<dd>This section includes any <i>Defaults</i> settings in <i>sudoers</i>. The <i>defaults</i> section begins with the following heading: <pre>defaults_type,binding,name,operator,value</pre> <p>The fields are as follows:</p> <dl> 
<dt>defaults_type</dt> 
<dd>The type of <i>Defaults</i> setting; one of <i>defaults</i>, <i>defaults_command</i>, <i>defaults_host</i>, <i>defaults_runas</i>, or <i>defaults_user</i>.</dd> 
<dt>binding</dt> 
<dd>For <i>defaults_command</i>, <i>defaults_host</i>, <i>defaults_runas</i>, and <i>defaults_user</i> this is the value that must match for the setting to be applied.</dd> 
<dt>name</dt> 
<dd>The name of the <i>Defaults</i> setting.</dd> 
<dt>operator</dt> 
<dd>The operator determines how the value is applied to the setting. It may be either ‘<code>=</code>’ (assignment), ‘<code>+=</code>’ (append), or ‘<code>-=</code>’ (remove).</dd> 
<dt>value</dt> 
<dd>The setting's value, usually a string or, for settings used in a boolean context, <i>true</i> or <i>false</i>.</dd> </dl> </dd> 
<dt>aliases</dt> 
<dd>This section includes any <i>Cmnd_Alias</i> <i>Host_Alias</i>, <i>Runas_Alias</i>, or <i>User_Alias</i>, entries from <i>sudoers</i>. The <i>aliases</i> section begins with the following heading: <pre>alias_type,alias_name,members</pre> <p>The fields are as follows:</p> <dl> 
<dt>alias_type</dt> 
<dd>The type of alias; one of <i>Cmnd_Alias</i>, <i>Host_Alias</i>, <i>Runas_Alias</i>, or <i>User_Alias</i>.</dd> 
<dt>alias_name</dt> 
<dd>The name of the alias; a string starting with an upper-case letter that consists of upper-case letters, digits, or underscores.</dd> 
<dt>members</dt> 
<dd>A comma-separated list of members belonging to the alias. Due to the use of commas, <i>members</i> is surrounded by double quotes if it contains more than one member.</dd> </dl> </dd> 
<dt>rules</dt> 
<dd>This section includes the <i>sudoers</i> rules that grant privileges. The <i>rules</i> section begins with the following heading: <pre>rule,user,host,runusers,rungroups,options,command</pre> <p>The fields are as follows:</p> <dl> 
<dt>rule</dt> 
<dd>This field indicates a <i>sudoers</i> <i>rule</i> entry.</dd> 
<dt>user</dt> 
<dd>The user the rule applies to. This may also be a Unix group (preceded by a ‘<code>%</code>’ character), a non-Unix group (preceded by ‘<code>%:</code>’) or a netgroup (preceded by a ‘<code>+</code>’ character) or a <i>User_Alias</i>. If set to the special value <b>ALL</b>, it will match any user.</dd> 
<dt>host</dt> 
<dd>The host the rule applies to. This may also be a netgroup (preceded by a ‘<code>+</code>’ character) or a <i>Host_Alias</i>. If set to the special value <b>ALL</b>, it will match any host.</dd> 
<dt>runusers</dt> 
<dd>An optional comma-separated list of users (or <i>Runas_Alias</i>es) the command may be run as. If it contains more than one member, the value is surrounded by double quotes. If set to the special value <b>ALL</b>, it will match any user. If empty, the root user is assumed.</dd> 
<dt>rungroups</dt> 
<dd>An optional comma-separated list of groups (or <i>Runas_Alias</i>es) the command may be run as. If it contains more than one member, the value is surrounded by double quotes. If set to the special value <b>ALL</b>, it will match any group. If empty, the <i>runuser</i>'s group is used.</dd> 
<dt>options</dt> 
<dd>An optional list of <i>Defaults</i> settings to apply to the command. Any <i>Tag_Spec</i> entries in <i>sudoers</i> are converted to <i>options</i>.</dd> 
<dt>commands</dt> 
<dd>A list of commands, with optional arguments, that the user is allowed to run. If set to the special value <b>ALL</b>, it will match any command.</dd> </dl> <p>For example, the following <i>sudoers</i> entry:</p> <pre>millert ALL = (ALL : ALL) NOPASSWD: ALL, !/usr/bin/id</pre> <p>converts to:</p> <pre>rule,millert,ALL,ALL,ALL,&quot;!authenticate&quot;,&quot;ALL,!/usr/bin/id&quot;</pre> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/cvtsudoers.conf</dt> 
<dd>default configuration for cvtsudoers</dd>
</dl> <h2>EXAMPLES</h2>
<p>Convert /etc/sudoers to LDIF (LDAP Data Interchange Format) where the ldap.conf file uses a <i>sudoers_base</i> of my-domain,dc=com, storing the result in sudoers.ldif:</p> <pre>$ cvtsudoers -b ou=SUDOers,dc=my-domain,dc=com -o sudoers.ldif \
             /etc/sudoers</pre> <p>Convert /etc/sudoers to JSON format, storing the result in sudoers.json:</p> <pre>$ cvtsudoers -f json -o sudoers.json /etc/sudoers</pre> <p>Parse /etc/sudoers and display only rules that match user <i>ambrose</i> on host <i>hastur</i>:</p> <pre>$ cvtsudoers -f sudoers -m user=ambrose,host=hastur /etc/sudoers</pre> <p>Same as above, but expand aliases and prune out any non-matching users and hosts from the expanded entries.</p> <pre>$ cvtsudoers -ep -f sudoers -m user=ambrose,host=hastur /etc/sudoers</pre> <p>Convert sudoers.ldif from LDIF to traditional <i>sudoers</i> format:</p> <pre>$ cvtsudoers -i ldif -f sudoers -o sudoers.new sudoers.ldif</pre> <p>Merge a global <i>sudoers</i> file with two host-specific policy files from the hosts “xyzzy” and “plugh”:</p> <pre>$ cvtsudoers -f sudoers -o sudoers.merged sudoers \
    xyzzy:sudoers.xyzzy plugh:sudoers.plugh</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-sudoers/">sudoers</a>(5), sudoers.ldap(5), <a href="/docs/linux/man/8-sudo/">sudo</a>(8)</p> <h2>AUTHORS</h2>
<p>Many people have worked on <code>sudo</code> over the years; this version consists of code written primarily by:</p>
<p>Todd C. Miller</p>
<p>See the CONTRIBUTORS.md file in the <code>sudo</code> distribution (https://www.sudo.ws/about/contributors/) for an exhaustive list of people who have contributed to <code>sudo</code>.</p> <h2>BUGS</h2>
<p>If you believe you have found a bug in <code>cvtsudoers</code>, you can either file a bug report in the sudo bug database, https://bugzilla.sudo.ws/, or open an issue at https://github.com/sudo-project/sudo/issues. If you would prefer to use email, messages may be sent to the sudo-workers mailing list, https://www.sudo.ws/mailman/listinfo/sudo-workers (public) or &lt;sudo@sudo.ws&gt; (private).</p>
<p>Please do not report security vulnerabilities through public GitHub issues, Bugzilla or mailing lists. Instead, report them via email to &lt;Todd.Miller@sudo.ws&gt;. You may encrypt your message with PGP if you would like, using the key found at https://www.sudo.ws/dist/PGPKEYS.</p> <h2>SUPPORT</h2>
<p>Limited free support is available via the sudo-users mailing list, see https://www.sudo.ws/mailman/listinfo/sudo-users to subscribe or search the archives.</p> <h2>DISCLAIMER</h2>
<p><code>cvtsudoers</code> is provided “AS IS” and any express or implied warranties, including, but not limited to, the implied warranties of merchantability and fitness for a particular purpose are disclaimed. See the LICENSE.md file distributed with <code>sudo</code> or https://www.sudo.ws/about/license/ for complete details.</p>

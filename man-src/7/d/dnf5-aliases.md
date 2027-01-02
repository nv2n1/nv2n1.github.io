---
title: "dnf5-aliases(7)"
name: "dnf5-aliases"
section: "7"
letter: "d"
url: "/docs/linux/man/7-dnf5-aliases/"
description: "dnf5-aliases – Aliases for command line arguments"
---

<p>dnf5-aliases – Aliases for command line arguments</p> <h2>DESCRIPTION</h2>
<p>It is possible to define custom aliases which can be then used as dnf commands or options to abbreviate longer command and option sequences.</p>
<p>The aliases can be configured in the TOML format and the configuration files are loaded from these drop-in directories:</p> <ul> <li><b>/usr/share/dnf5/aliases.d/</b></li> <li><b>/etc/dnf/dnf5-aliases.d/</b></li> <li><b>$XDG_CONFIG_HOME/dnf5/aliases.d/</b></li>
</ul>
<h3>Syntax:</h3>
<p>The configuration file must begin with the <b>version</b> attribute set to a required version, for example:</p> 
<pre>version = '1.1'
</pre>
<p>Each alias is defined in a separate section, using <b>key = value</b> pairs, for example:</p> 
<pre>['in']
type = 'command'
attached_command = 'install'
descr.C = &quot;Alias for 'install'&quot;
descr.cs_CZ = &quot;Alias pro 'install'&quot;
</pre>
<p>The section name uniquely identifies the alias. It is in a form of a path, i.e. one or more strings separated by dots, which defines the scope of the alias. For example, string &quot;group.list.in&quot; would identify an alias usable only within the scope of the group list subcommand.</p>
<p>There are the following types of aliases:</p> <ul> <li>command</li> <li>cloned_named_arg</li> <li>named_arg</li> <li>group</li>
</ul>
<h3>Type: command</h3>
<p>The <b>command</b> alias defines an alias for a command.</p> <dl> 
<dt><b>Keys:</b></dt> 

</dl> <ul> <li><b>type</b> - Must have value <b>command</b>.</li> <li><b>attached_command</b> - Path to a command for which this alias is defined.</li> <li><b>descr.&lt;locale&gt;</b> – Description that will be shown in help. <b>descr.C</b> is used if a description for the appropriate locale is not found. Added in config file version 1.1.</li> <li><b>descr</b> – Description that will be shown in help. Deprecated in version 1.1, but remains backward compatible. Does not support locales.</li> <li><b>group_id</b> - A group this alias is part of if any.</li> <li><b>complete</b> - Whether bash autocompletion should be used for this alias, default is false.</li> <li><b>required_values</b> - Values (positional arguments) consumed by the command alias. The format is an array of tables; each must include either <i>value_help.&lt;locale&gt;</i> for the active locale or <i>value_help.C</i>, and may optionally include <i>descr.&lt;locale&gt;</i>. The default is an empty array. Added in config file version 1.1.</li> <li><b>attached_named_args</b> - Options that will be used with the command. The format is an array of tables, each of which must contain an <b>id_path</b> key to specify the path to an option, and may contain also a <b>value</b> key to specify the value of the option. The <b>value</b> can contain <b>${index}</b> placeholders, which are replaced by values consumed by the command alias (as defined by <b>required_values</b>). Command arguments start at index 1. Index 0 refers to the command alias itself. If no <b>value</b> key is provided, an empty string will be passed to named arguments that expect a value.</li>
</ul>
<p>The required keys are <b>type</b>, and <b>attached_command</b>.</p> <dl> 
<dt><b>Examples:</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Alias <b>grouplist</b> for <b>group list</b>:</dd>
</dl> 
<pre>['grouplist']
type = 'command'
attached_command = 'group.list'
descr.C = &quot;Alias for 'group list'&quot;
descr.cs_CZ = &quot;Alias pro 'group list'&quot;
</pre>
<dl> 
<dt>•</dt> 
<dd>Alias <b>group.ls</b> for <b>group list</b>:</dd>
</dl> 
<pre>['group.ls']
type = 'command'
attached_command = 'group.list'
descr.C = &quot;Alias for 'group list'&quot;
descr.cs_CZ = &quot;Alias pro 'group list'&quot;
complete = true
</pre>
<dl> 
<dt>•</dt> 
<dd>Alias <b>list-fedora-all</b> for <b>--repo=fedora list --showduplicates</b>:</dd>
</dl> 
<pre>['list-fedora-all']
type = 'command'
attached_command = 'list'
descr.C = &quot;Alias for '--repo=fedora list --showduplicates'&quot;
descr.cs_CZ = &quot;Alias pro '--repo=fedora list --showduplicates'&quot;
complete = true
attached_named_args = [
    { id_path = 'repo', value = 'fedora' },
    { id_path = 'list.showduplicates' }
]
</pre>
<dl> 
<dt>•</dt> 
<dd>Alias <b>whatrequires</b> for <b>repoquery --installed --whatrequires=&lt;requires_first_argument&gt;</b>:</dd>
</dl> 
<pre>['whatrequires']
type = 'command'
attached_command = 'repoquery'
descr = 'Alias for &quot;repoquery --installed --whatrequires=&lt;whatrequires_first_argument&gt;&quot;'
complete = true
[[whatrequires.required_values]]
value_help.C = 'CAPABILITY,...'
descr.C = 'Limit to packages that require any of &lt;capabilities&gt;.'
descr.cs_CZ = 'Omezí se na balíčky vyžadující něco z &lt;capabilities&gt;.'
[[whatrequires.attached_named_args]]
id_path = 'repoquery.installed'
[[whatrequires.attached_named_args]]
id_path = 'repoquery.whatrequires'
value='${1}'
</pre>
<h3>Type: cloned_named_arg</h3>
<p>The <b>cloned_named_arg</b> alias defines another name for a given option.</p> <dl> 
<dt><b>Keys:</b></dt> 

</dl> <ul> <li><b>type</b> - Must have value <b>cloned_named_arg</b>.</li> <li><b>long_name</b> - Name of the alias option.</li> <li><b>short_name</b> - One-letter shortcut of the name.</li> <li><b>source</b> - Path to the option for which this alias is defined.</li> <li><b>group_id</b> - A group this alias is part of if any.</li> <li><b>complete</b> - Whether bash autocompletion should be used for this alias, default is false.</li>
</ul>
<p>The required keys are <b>type</b>, either <b>long_name</b> or <b>short_name</b>, and <b>source</b>.</p> <dl> 
<dt><b>Examples:</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Alias <b>--nobest</b> for <b>--no-best</b>:</dd>
</dl> 
<pre>['nobest']
type = 'cloned_named_arg'
long_name = 'nobest'
source = 'no-best'
</pre>
<dl> 
<dt>•</dt> 
<dd>Alias <b>repoquery --list</b> or <b>repoquery -l</b> for <b>repoquery --files</b>:</dd>
</dl> 
<pre>['repoquery.list']
type = 'cloned_named_arg'
long_name = 'list'
short_name = 'l'
source = 'repoquery.files'
</pre>
<h3>Type: named_arg</h3>
<p>The <b>named_arg</b> defines an alias that can replace multiple options and can define a value for each.</p> <dl> 
<dt><b>Keys:</b></dt> 

</dl> <ul> <li><b>type</b> - Must have value <b>named_arg</b>.</li> <li><b>long_name</b> - Name of the alias option.</li> <li><b>short_name</b> - One-letter shortcut of the name.</li> <li><b>descr.&lt;locale&gt;</b> – Description that will be shown in help. <b>descr.C</b> is used if a description for the appropriate locale is not found. Added in config file version 1.1.</li> <li><b>descr</b> – Description that will be shown in help. Deprecated in version 1.1, but remains backward compatible. Does not support locales.</li> <li><b>has_value</b> - Whether the option requires a value. The value is then substituted for <b>${}</b> strings in the values of <b>attached_named_args</b>. Default is false.</li> <li><b>value_help.&lt;locale&gt;</b> - The string shown in help for the value (e.g. <b>CONFIG_FILE_PATH</b> for <b>--config=CONFIG_FILE_PATH</b>). <b>value_help.C</b> is used if a string for the appropriate locale is not found. Added in config file version 1.1.</li> <li><b>value_help</b> - The string shown in help for the value (e.g. <b>CONFIG_FILE_PATH</b> for <b>--config=CONFIG_FILE_PATH</b>). Deprecated in version 1.1, but remains backward compatible. Does not support locales.</li> <li><b>const_value</b> - Default constant value (specified only if the alias does not have a value on the command line). The value is then substituted for <b>${}</b> strings in the values of <b>attached_named_args</b>.</li> <li><b>group_id</b> - A group this alias is part of if any.</li> <li><b>complete</b> - Whether bash autocompletion should be used for this alias, default is false.</li> <li><b>attached_named_args</b> - Options that will be used. The format is an array of inline tables, each of which must contain an <b>id_path</b> key to specify the path to an option, and may contain also a <b>value</b> key to specify the value of the option.</li>
</ul>
<p>The required keys are <b>type</b>, and either <b>long_name</b> or <b>short_name</b>.</p> <dl> 
<dt><b>Examples:</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Alias <b>list --all-available</b> for <b>list --showduplicates --available</b>:</dd>
</dl> 
<pre>['list.all-available']
type = 'named_arg'
long_name = 'all-available'
attached_named_args = [
    { id_path = 'list.showduplicates' },
    { id_path = 'list.available' }
]
</pre>
<dl> 
<dt>•</dt> 
<dd>Alias <b>download --dest=DESTDIR</b> for <b>download --destdir=DESTDIR</b>:</dd>
</dl> 
<pre>['download.dest']
type = 'named_arg'
long_name = 'dest'
has_value = true
value_help.C = 'DESTDIR'
attached_named_args = [
    { id_path = 'download.destdir' }
]
</pre>
<dl> 
<dt>•</dt> 
<dd>Alias <b>--settsflags=TS_FLAGS</b> for <b>--setopt=tsflags=TS_FLAGS</b>:</dd>
</dl> 
<pre>['settsflags']
type = 'named_arg'
long_name = 'settsflags'
descr.C = 'Set transaction flags'
descr.cs_CZ = 'Nastavit parametry transakce'
has_value = true
value_help.C = 'TS_FLAGS'
attached_named_args = [
 { id_path = 'setopt', value = 'tsflags=${}' }
]
</pre>
<h3>Type: group</h3>
<p>The <b>group</b> defines a group for multiple commands or options.</p> <dl> 
<dt><b>Required keys:</b></dt> 

</dl> <ul> <li><b>type</b> - Must have value <b>group</b>.</li> <li><b>header.&lt;locale&gt;</b> – The header of the group as will be shown in help. <b>header.C</b> is used if a header for the appropriate locale is not found. Added in config file version 1.1.</li> <li><b>header</b> - The header of the group as will be shown in help. Deprecated in version 1.1, but remains backward compatible. Does not support locales.</li>
</ul>
<p>The required keys are <b>type</b> and <b>header</b>.</p>
<p>The aliases are added to the group using the <b>group_id</b> key in their respective sections.</p> <dl> 
<dt><b>Examples:</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Group <b>query-aliases</b> for subcommand <b>repo</b> containing aliases <b>repo.ls</b> and <b>repo.if</b>:</dd>
</dl> 
<pre>['repo.query-aliases']
type = 'group'
header.C = 'Query Aliases:'
header.cs_CZ = 'Zkratky pro dotazy:'
['repo.ls']
type = 'command'
attached_command = 'repo.list'
descr.C = &quot;Alias for 'repo list'&quot;
descr.cs_CZ = &quot;Alias pro 'repo list'&quot;
group_id = 'query-aliases'
['repo.if']
type = 'command'
attached_command = 'repo.info'
descr.C = &quot;Alias for 'repo info'&quot;
descr.cs_CZ = &quot;Alias pro 'repo info'&quot;
group_id = 'query-aliases'
</pre>
<h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>

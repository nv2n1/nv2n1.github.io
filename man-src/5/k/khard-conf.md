---
title: "khard.conf(5)"
name: "khard-conf"
section: "5"
letter: "k"
url: "/docs/linux/man/5-khard-conf/"
description: "khard.conf – configuration file for khard"
---

<p>khard.conf – configuration file for khard</p> <h2>SUMMARY</h2>
<p>The config file for <b>khard</b> is a plain text file with an ini-like syntax. Many options have a corresponding command line option. The only mandatory section in the config file is the definition of the available address books.</p> <h2>LOCATION</h2>
<p>The file is looked up at <b>$XDG_CONFIG_HOME/khard/khard.conf</b>. If the environment variable <b>$XDG_CONFIG_HOME</b> is unset <b>~/.config/</b> is used in its stead.</p>
<p>The location can be changed with the environment variable <b>$KHARD_CONFIG</b> or the command line option <b>-c</b> (which takes precedence).</p> <h2>SYNTAX</h2>
<p>The syntax of the config file is ini-style dialect. It is parsed with the configobj library. The precise definition of the corresponding ini syntax can be found at &lt;https://configobj.readthedocs.io/en/latest/configobj.html#the-config-file-format&gt; .</p>
<p>It supports sections marked with square brackets and nested sections with more square brackets. Each section contains several keys with values delimited by equal signs. The values are typed and type checked.</p> <h2>OPTIONS</h2>
<p>The config file consists of these four sections:</p> <dl> 
<dt><b>addressbooks</b></dt> 
<dd>This section describes the addressbooks that are known to <b>khard</b>. It contains several subsections, but at least one. Each subsection can have an arbitrary title and <b>must</b> have a <i>path</i> key and may have a <i>type</i> key. The optional <i>type</i> can be either <b>discover</b> or <b>vdir</b> (which is the default). A subsection with type <b>vdir</b> describes a single addressbook. In this case the title of the subsection is the name of the addressbook as it is referenced in khard. With a type of <b>discover</b> the subsection might describes several addressbooks which are discover by globbing. The name of each addressbook will be the basename of the folder found via globbing. The <i>path</i> key contains the path to the folder containing the vCard files for that addressbook. The <i>path</i> value supports environment variables and tilde prefixes. When using the <b>discover</b> type, it also supports globbing (for the exact syntax see <pre>:module:`glob`</pre> ). <b>khard</b> expects the vCard files to hold only one VCARD record each and end in a <b>.vcf</b> extension.</dd> 
<dt><b>general</b></dt> 
<dd>This section allows one to configure some general features about khard. The following keys are available in this section:</dd>
</dl> <ul> <li><i>debug</i>: a boolean indication whether the logging level should be set to <i>debug</i> by default (same effect as the <b>--debug</b> option on the command line)</li> <li><i>default_action</i>: the default action/subcommand to use if the first non option argument does not match any of the available subcommands</li> <li><i>editor</i>: the text editor to use to edit address book entries, if not given <b>$EDITOR</b> will be used</li> <li><i>merge_editor</i>: a command used to merge two cards interactively, if not given, <b>$MERGE_EDITOR</b> will be used</li>
</ul>
<dl> 
<dt><b>contact table</b></dt> 
<dd>This section is used to configure the behaviour of different output listings of khard. The following keys are available:</dd>
</dl> <ul> <li><i>display</i>: which part of the name to use in listings; this can be one of <b>first_name</b>, <b>last_name</b> or <b>formatted_name</b></li> <li><i>group_by_addressbook</i>: whether or not to group contacts by address book in listings</li> <li><i>localize_dates</i>: whether to localize dates or to use ISO date formats</li> <li><i>preferred_email_address_type</i>: labels of email addresses to prefer</li> <li><i>preferred_phone_number_type</i>: labels of telephone numbers to prefer</li> <li><i>reverse</i>: whether to reverse the order of contact listings or not</li> <li><i>show_nicknames</i>: whether to show nick names</li> <li><i>show_uids</i>: whether to show uids</li> <li><i>show_kinds</i>: whether to show kinds</li> <li><i>sort</i>: field by which to sort contact listings</li>
</ul>
<dl> 
<dt><b>vcard</b></dt> 

</dl> <ul> <li><i>private_objects</i>: a list of strings, these are the names of private vCard fields (starting with <b>X-</b>) that will be loaded and displayed by khard</li> <li><i>search_in_source_files</i>: whether to search in the vCard files before parsing them in order to speed up searches</li> <li><i>skip_unparsable</i>: whether to skip unparsable vCards, otherwise khard exits on the first unparsable card it encounters</li> <li><i>preferred_version</i>: the preferred vCard version to use for new cards</li>
</ul>
<h2>EXAMPLE</h2>
<p>This is the <b>example config file</b>:</p> 
<pre># example configuration file for khard version &gt; 0.14.0
# place it under ~/.config/khard/khard.conf
# This file is parsed by the configobj library.  The syntax is described at
# https://configobj.readthedocs.io/en/latest/configobj.html#the-config-file-format
[addressbooks]
[[family]]
path = ~/.contacts/family/
[[friends]]
path = ~/.contacts/friends/
[[work]]
path = ~/.work/**/client-*-contacts/
type = discover
[general]
debug = no
default_action = list
# These are either strings or comma seperated lists
editor = vim, -i, NONE
merge_editor = vimdiff
[contact table]
# display names by first or last name: first_name / last_name / formatted_name
display = first_name
# group by address book: yes / no
group_by_addressbook = no
# reverse table ordering: yes / no
reverse = no
# append nicknames to name column: yes / no
show_nicknames = no
# show uid table column: yes / no
show_uids = yes
# show kind table column: yes / no
show_kinds = no
# sort by first or last name: first_name / last_name / formatted_name
sort = last_name
# localize dates: yes / no
localize_dates = yes
# set a comma separated list of preferred phone number types in descending priority
# or nothing for non-filtered alphabetical order
preferred_phone_number_type = pref, cell, home
# set a comma separated list of preferred email address types in descending priority
# or nothing for non-filtered alphabetical order
preferred_email_address_type = pref, work, home
[vcard]
# extend contacts with your own private objects
# these objects are stored with a leading &quot;X-&quot; before the object name in the vcard files
# every object label may only contain letters, digits and the - character
# example:
#   private_objects = Jabber, Skype, Twitter
# default: ,  (the empty list)
private_objects = Jabber, Skype, Twitter
# preferred vcard version: 3.0 / 4.0
preferred_version = 3.0
# Look into source vcf files to speed up search queries: yes / no
search_in_source_files = no
# skip unparsable vcard files: yes / no
skip_unparsable = no
</pre>
<h2>Copyright</h2>
<p>2020, Eric Scheibler</p>

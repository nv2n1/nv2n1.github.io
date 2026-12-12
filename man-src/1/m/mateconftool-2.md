---

title: "mateconftool-2(1)"
name: "mateconftool-2"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mateconftool-2/"
description: "mateconftool-2 – MATE configuration tool"
---

<p> mateconftool-2 &#8211; MATE configuration tool</p>
<h2>SYNOPSIS</h2>
<p> <code>mateconftool-2</code> [-?] [-?|&#8211;help] [--usage] [-s|&#8211;set] [-g|&#8211;get] [--set-schema] [-u|&#8211;unset] [--recursive-unset] [-a|&#8211;all-entries] [--all-dirs] [--dump] [--load=STRING] [-R|&#8211;recursive-list] [--dir-exists=STRING] [--shutdown] [-p|&#8211;ping] [--spawn] [-t|&#8211;type int|bool|float|string|list|pair] [-T|&#8211;get-type] [--get-list-size] [--get-list-element] [--list-type=int|bool|float|string] [--car-type=int|bool|float|string] [--cdr-type=int|bool|float|string] [--short-desc=DESCRIPTION] [--long-desc=DESCRIPTION] [--owner=OWNER] [--install-schema-file=FILENAME] [--config-source=SOURCE] [--direct] [--makefile-install-rule] [--makefile-uninstall-rule] [--break-key] [--break-directory] [--short-docs] [--long-docs] [--get-schema-name] [--apply-schema] [--unapply-schema] [--get-default-source] [-v|&#8211;version]</p>
<h2>DESCRIPTION</h2>
<p> Each preference in the MateConf repository is expressed as a key-value pair. A MateConf preference key is an element in the MateConf repository that corresponds to an application prefer-ence. Preference keys typically have simple values such as strings, integers, or lists of strings and integers. The default key-value pairs are installed on the system, and are known as schemas. mateconftool-2 is the command-line interface tool that enables you to set the values of keys, display the values of keys, and install schemas from schema definition files when you install an application. The MateConf preference keys are stored and managed by the MateConf daemon (mateconfd-2). These keys are cached in memory, and saved to disk in XML format when appropriate.</p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-s</code>, <code>--set</code></dt>
<dd> Set a key to a value and sync. Use with <code>--type</code>.</dd>
<dt><code>-g</code>, <code>--get</code></dt>
<dd> Print the value of a key to standard output.</dd>
<dt><code>-u</code>, <code>--unset</code></dt>
<dd> Unset the keys on the command line.</dd>
<dt><code>--recursive-unset</code></dt>
<dd> Recursively unset all keys at or below the key/directory names on the command line.</dd>
<dt><code>-a</code>, <code>--all-entries</code></dt>
<dd> Print all key/value pairs in a directory.</dd>
<dt><code>--all-dirs</code></dt>
<dd> Print all subdirectories in a directory.</dd>
<dt><code>-R</code>, <code>--recursive-list</code></dt>
<dd> Print all subdirectories and entries under a dir, recursively.</dd>
<dt><code>--dir-exists</code>=<i>STRING</i></dt>
<dd> Return 0 if the directory exists, 2 if it does not.</dd>
<dt><code>-t</code>, <code>--type</code>=<i>int</i>|bool|float|string|list|pair</dt>
<dd> Specify the type of the value being set, or the type of the value a schema describes. Unique abbreviations are allowed.</dd>
<dt><code>--list-type</code>=<i>int</i>|bool|float|string</dt>
<dd> Specify the type of the list value being set, or the type of the value a schema describes. Unique abbreviations are allowed.</dd>
<dt><code>--car-type</code>=<i>int</i>|bool|float|string</dt>
<dd> Specify the type of the car pair value being set, or the type of the value a schema describes. Unique abbreviations are allowed.</dd>
<dt><code>--cdr-type</code>=<i>int</i>|bool|float|string</dt>
<dd> Specify the type of the cdr pair value being set, or the type of the value a schema describes. Unique abbreviations are allowed.</dd>
<dt><code>--short-desc</code>=<i>DESCRIPTION</i></dt>
<dd> Specify a short half-line description to go in a schema.</dd>
<dt><code>--long-desc</code>=<i>DESCRIPTION</i></dt>
<dd> Specify a several-line description to go in a schema.</dd>
<dt><code>--owner</code>=<i>OWNER</i></dt>
<dd> Specify the owner of a schema.</dd>
<dt><code>--install-schema-file</code>=<i>FILENAME</i></dt>
<dd> Specify a schema file to be installed</dd>
<dt><code>--config-source</code>=<i>SOURCE</i></dt>
<dd> Specify a configuration source to use rather than the default path</dd>
<dt><code>--direct</code></dt>
<dd> Access the config database directly, bypassing server. Requires that mateconfd is not running.</dd>
<dt><code>--set-schema</code></dt>
<dd> Set a schema and sync. Use with <code>--short-desc</code>, <code>--long-desc</code>, <code>--owner</code>, and <code>--type</code>.</dd>
<dt><code>--makefile-install-rule</code></dt>
<dd> Properly installs schema files on the command line into the database. MATECONF_CONFIG_SOURCE environment variable should be set to a non-default config source or set to the empty string to use the default.</dd>
<dt><code>--break-key</code></dt>
<dd> Torture-test an application by setting and unsetting a bunch of values of different types for keys on the command line.</dd>
<dt><code>--break-directory</code></dt>
<dd> Torture-test an application by setting and unsetting a bunch of keys inside the directories on the command line.</dd>
<dt><code>--short-docs</code></dt>
<dd> Get the short doc string for a key</dd>
<dt><code>--long-docs</code></dt>
<dd> Get the long doc string for a key</dd>
<dt><code>--get-schema-name</code></dt>
<dd> Get the name of the schema applied to this key</dd>
<dt><code>--apply-schema</code></dt>
<dd> Specify the schema name followed by the key to apply the schema name to</dd>
<dt><code>--unapply-schema</code></dt>
<dd> Remove any schema name applied to the given keys</dd>
<dt><code>--get-default-source</code></dt>
<dd> Get the name of the default source.</dd>
<dt><code>--shutdown</code></dt>
<dd> Shut down mateconfd. <code>Don&#8217;t use this option without good reason.</code></dd>
<dt><code>-p</code>, <code>--ping</code></dt>
<dd> Return 0 if mateconfd is running, 2 if not.</dd>
<dt><code>--spawn</code></dt>
<dd> Launch the config server (mateconfd). (Normally happens automatically when needed.)</dd>
<dt><code>-v</code>, <code>--version</code></dt>
<dd> Print version</dd></dl>
<p> Help options</p>
<dl>
<dt>-?, <code>--help</code></dt>
<dd> Show the help message.</dd>
<dt><code>--usage</code></dt>
<dd> Display brief usage message.</dd></dl>
<h2>EXAMPLES</h2>
<p> Display the path to the current desktop wallpaper.</p>
<dl>
<dd> mateconftool-2 --get /desktop/mate/background/picture_filename</dd></dl>
<p> Change the widget font to &quot;Serif 12&quot;</p>
<dl>
<dd> mateconftool-2 --type string --set /desktop/mate/interface/font_name &quot;Serif 12&quot;</dd></dl>
<h2>AUTHOR</h2>
<p> <code>MateConf</code> was written by Havoc Pennington &lt;hp [at] redhat.com&gt;.</p>
<h2>SEE ALSO</h2>
<p> The MateConf web site, <i><a rel="nofollow" href="http://www.gnome.org/projects/mateconf/.">http://www.gnome.org/projects/mateconf/.</a> </p>
<p> </i></p>

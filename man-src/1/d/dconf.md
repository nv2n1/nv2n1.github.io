---

title: "dconf(1)"
name: "dconf"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dconf/"
description: "dconf – Simple tool for manipulating a dconf database"
---

<p>dconf – Simple tool for manipulating a dconf database</p> <h2>SYNOPSIS</h2>
<p>dconf read [-d] KEY</p><p>dconf list DIR</p><p>dconf write KEY VALUE</p><p>dconf reset [-f] PATH</p><p>dconf compile OUTPUT KEYFILEDIR</p><p>dconf update [DBDIR]</p><p>dconf watch PATH</p><p>dconf dump DIR</p><p>dconf load [-f] DIR</p><p>dconf help [COMMAND]</p><h2>DESCRIPTION</h2>
<p>The <b>dconf</b> program can perform various operations on a dconf database, such as reading or writing individual values or entire directories. This tool operates on dconf directly, without using gsettings schema information. Therefore, it cannot perform type and consistency checks on values. The <b><a href="/docs/linux/man/1-gsettings/">gsettings</a></b>(1) utility is an alternative if such checks are needed.</p>
<p>The <i>DIR</i> arguments must be directory paths (starting and ending with '/'), the <i>KEY</i> arguments must be key paths (starting, but not ending with '/') and the <i>PATH</i> arguments can be either directory or key paths.</p>
<p>The <i>OUTPUT</i> argument must the location to write a (binary) dconf database to and the <i>KEYFILEDIR</i> argument must be a .d directory containing keyfiles.</p>
<p><i>VALUE</i> arguments must be in GVariant format, so e.g. a string must include explicit quotes: &quot;'foo'&quot;. This format is also used when printing out values.</p>
<p>Note that dconf needs a D-Bus session bus connection to write changes to the dconf database.</p> <h2>COMMANDS</h2>
<p><b>read</b></p>
<p>Read the value of a key. Use <b>-d</b> to print the default value rather than the user-set value.</p>
<p><b>list</b></p>
<p>List the sub-keys and sub-directories of a directory.</p>
<p><b>write</b></p>
<p>Write a new value to a key.</p>
<p><b>reset</b></p>
<p>Reset a key or an entire directory. For directories, <b>-f</b> must be specified.</p>
<p><b>compile</b></p>
<p>Compile a binary database from keyfiles.</p><p>The result is always in little-endian byte order, so it can be safely installed in 'share'. If it is used on a big endian machine, dconf will automatically byteswap the contents on read.</p> <p><b>update</b></p>
<p>Update the system dconf databases.</p>
<p><b>watch</b></p>
<p>Watch a key or directory for changes.</p>
<p><b>dump</b></p>
<p>Dump an entire subpath to stdout. The output is in a keyfile-like format, with values in GVariant syntax.</p>
<p><b>load</b></p>
<p>Populate a subpath from stdin. The expected format is the same as produced by <b>dump</b>. Attempting to change non-writable keys cancels the load command. To ignore changes to non-writable keys instead, use <b>-f</b>.</p>
<p><b>help</b></p>
<p>Display help and exit. If <i>COMMAND</i> is given, display help for this command.</p> <h2>ENVIRONMENT</h2>
<p><b>DCONF_PROFILE</b></p>
<p>This environment variable determines which dconf profile to use. See <b><a href="/docs/linux/man/7-dconf/">dconf</a></b>(7).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-dconf/">dconf</a></b>(7), <b><a href="/docs/linux/man/1-gsettings/">gsettings</a></b>(1), <b><a href="/docs/linux/man/1-dconf-editor/">dconf-editor</a></b>(1)</p>

---

title: "gsettings(1)"
name: "gsettings"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gsettings/"
description: "gsettings – GSettings configuration tool"
---

<p>gsettings - GSettings configuration tool</p> <h2>SYNOPSIS</h2>
<pre><code>gsettings get SCHEMA*[:*PATH] KEY
gsettings monitor SCHEMA*[:*PATH] KEY
gsettings writable SCHEMA*[:*PATH] KEY
gsettings range SCHEMA*[:*PATH] KEY
gsettings describe SCHEMA*[:*PATH] KEY
gsettings set SCHEMA*[:*PATH] KEY VALUE
gsettings reset SCHEMA*[:*PATH] KEY
gsettings reset-recursively SCHEMA*[:*PATH]
gsettings list-schemas [--print-paths]
gsettings list-relocatable-schemas
gsettings list-keys SCHEMA*[:*PATH]
gsettings list-children SCHEMA*[:*PATH]
gsettings list-recursively [SCHEMA*[:*PATH]]
gsettings help [COMMAND]</code></pre><h2>DESCRIPTION</h2>
<p><b>gsettings</b> offers a simple commandline interface to <b>GSettings</b>. It lets you get, set or monitor an individual key for changes.</p>
<p>The <b>SCHEMA</b> and <b>KEY</b> arguments are required for most commands to specify the schema ID and the name of the key to operate on. The schema ID may optionally have a <b>:PATH</b> suffix. Specifying the path is only needed if the schema does not have a fixed path.</p>
<p>When setting a key, you also need specify a <b>VALUE</b>. The format for the value is that of a serialized <b>GVariant</b>, so e.g. a string must include explicit quotes: <b>'foo'</b>. This format is also used when printing out values.</p>
<p>Note that <b>gsettings</b> needs a D-Bus session bus connection to write changes to the dconf database.</p> <h2>COMMANDS</h2>
<p><b>get</b></p> <p>Gets the value of <b>KEY</b>. The value is printed out as a serialized <b>GVariant</b>.</p><p><b>monitor</b></p> <p>Monitors <b>KEY</b> for changes and prints the changed values. If no <b>KEY</b> is specified, all keys in the schema are monitored. Monitoring will continue until the process is terminated.</p><p><b>writable</b></p> <p>Finds out whether <b>KEY</b> is writable.</p><p><b>range</b></p> <p>Queries the range of valid values for <b>KEY</b>.</p><p><b>describe</b></p> <p>Queries the description of valid values for <b>KEY</b>.</p><p><b>set</b></p> <p>Sets the value of <b>KEY</b> to <b>VALUE</b>. The value is specified as a serialized <b>GVariant</b>.</p><p><b>reset</b></p> <p>Resets <b>KEY</b> to its default value.</p><p><b>reset-recursively</b></p> <p>Reset all keys under the given <b>SCHEMA</b>.</p><p><b>list-schemas</b></p> <p>Lists the installed, non-relocatable schemas. See <b>list-relocatable-schemas</b> if you are interested in relocatable schemas. If <b>--print-paths</b> is given, the path where each schema is mapped is also printed.</p><p><b>list-relocatable-schemas</b></p> <p>Lists the installed, relocatable schemas. See <b>list-schemas</b> if you are interested in non-relocatable schemas.</p><p><b>list-keys</b></p> <p>Lists the keys in <b>SCHEMA</b>.</p><p><b>list-children</b></p> <p>Lists the children of <b>SCHEMA</b>.</p><p><b>list-recursively</b></p> <p>Lists keys and values, recursively. If no <b>SCHEMA</b> is given, list keys in all schemas.</p><p><b>help</b></p> <p>Prints help and exits.</p>

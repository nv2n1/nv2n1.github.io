---

title: "gnome-extensions(1)"
name: "gnome-extensions"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnome-extensions/"
description: "gnome-extensions – Command line tool for managing GNOME extensions"
---

<p>gnome-extensions - Command line tool for managing GNOME extensions</p> <h2>SYNOPSIS</h2>
<pre><code>gnome-extensions help [COMMAND]
gnome-extensions version
gnome-extensions enable UUID
gnome-extensions disable UUID
gnome-extensions reset UUID
gnome-extensions info UUID
gnome-extensions show UUID
gnome-extensions list [OPTION...]
gnome-extensions prefs UUID
gnome-extensions create [OPTION...]
gnome-extensions pack [OPTION...]
gnome-extensions install [OPTION...] PACK
gnome-extensions uninstall UUID
gnome-extensions upload [OPTION...] PACK...</code></pre><h2>DESCRIPTION</h2>
<p><b>gnome-extensions</b> is a utility that makes some common GNOME extensions operations available on the command line.</p> <h2>COMMON OPTIONS</h2>
<p>All commands except for <b>help</b> and <b>version</b> handle the following options:</p>
<p><b>--quiet</b>, <b>-q</b></p> <p>Do not print error messages</p><h2>COMMANDS</h2>
<p><b>help</b> [<i>COMMAND</i>]</p> <p>Displays a short synopsis of the available commands or provides detailed help on a specific command.</p><p><b>version</b></p> <p>Prints the program version.</p><p><b>enable</b> <i>UUID</i></p> <p>Enables the extension identified by <i>UUID</i>.</p><p>The command will not detect any errors from the extension itself, use the <b>info</b> command to confirm that the extension state is <i>ACTIVE</i>.</p>
<p>If the extension is already enabled, the command will do nothing.</p>
<p><b>disable</b> <i>UUID</i></p> <p>Disables the extension identified by <i>UUID</i>.</p><p>If the extension is not enabled, the command will do nothing.</p>
<p><b>reset</b> <i>UUID</i></p> <p>Reset the extension identified by <i>UUID</i>.</p><p>The extension will be disabled in GNOME, but may be enabled by other sessions like GNOME Classic.</p>
<p><b>info</b> <i>UUID</i></p> <p>Show details of the extension identified by <i>UUID</i>, including name, description and state.</p><p><b>show</b> <i>UUID</i></p> <p>Synonym of info.</p><p><b>list</b> [<i>OPTION</i>...]</p> <p>Displays a list of installed extensions.</p><p><b>Options</b></p> <p><b>--user</b></p>
<p>Include extensions installed in the user's <b>$HOME</b></p><p><b>--system</b></p> <p>Include extensions installed in the system</p><p><b>--enabled</b></p> <p>Include enabled extensions</p><p><b>--disabled</b></p> <p>Include disabled extensions</p><p><b>--active</b></p> <p>Only include extensions in active state</p><p><b>--inactive</b></p> <p>Only include extensions in inactive state</p><p><b>--prefs</b></p> <p>Only include extensions with preferences</p><p><b>--updates</b></p> <p>Only include extensions with pending updates</p><p><b>-d</b>, <b>--details</b></p> <p>Show some extra information for each extension</p><p><b>prefs</b> <i>UUID</i></p> <p>Open the preference dialog of the extension identified by <i>UUID</i>.</p><p><b>create</b> [<i>OPTION</i>...]</p> <p>Creates a new extension from a template.</p><p><b>Options</b></p> <p><b>--name</b>=<i>NAME</i></p>
<p>Set the user-visible name in the extension's metadata to <i>NAME</i></p><p><b>--description</b>=<i>DESC</i></p> <p>Set the description in the extension's metadata to <i>DESC</i></p><p><b>--uuid</b>=<i>UUID</i></p> <p>Set the unique extension ID in the metadata to <i>UUID</i></p><p><b>--gettext-domain</b>=<i>DOMAIN</i></p> <p>Set the gettext domain used by the extension</p><p><b>--settings-schema</b>=<i>SCHEMA</i></p> <p>Set the GSettings schema used by the extension</p><p><b>--template</b>=<i>TEMPLATE</i></p> <p>Use <i>TEMPLATE</i> as base for the new extension</p><p><b>--prefs</b></p> <p>Include a prefs.js template</p><p><b>-i</b>, <b>--interactive</b></p> <p>Prompt for any extension metadata that hasn't been provided on the command line</p><p><b>pack</b> [<i>OPTION</i>...] [<i>SOURCE-DIRECTORY</i>]</p> <p>Creates an extension bundle that is suitable for publishing.</p><p>The bundle will always include the required files extension.js and metadata.json, as well as any of the optional stylesheet.css, stylesheet-dark.css, stylesheet-light.css or prefs.js if found. Each additional source that should be included must be specified with <b>--extra-source</b>.</p>
<p>If the extension includes one or more GSettings schemas, they can either be placed in a schemas/ folder to be picked up automatically, or be specified with <b>--schema</b>.</p>
<p>Similarily, translations are included automatically when they are located in a po/ folder, otherwise the <b>--podir</b> option can be used to point to the correct directory. If no gettext domain is provided on the command line, the value of the <b>gettext-domain</b> metadata field is used if it exists, and the extension UUID if not.</p>
<p>All files are searched in <i>SOURCE-DIRECTORY</i> if specified, or the current directory otherwise.</p>
<p><b>Options</b></p> <p><b>--extra-source</b>=<i>FILE</i></p>
<p>Additional source to include in the bundle</p><p><b>--schema</b>=<i>SCHEMA</i></p> <p>A GSettings schema that should be included</p><p><b>--podir</b>=<i>PODIR</i></p> <p>A directory with translations that should be compiled and included</p><p><b>--gettext-domain</b>=<i>DOMAIN</i></p> <p>The gettext domain to use for translations</p><p><b>-f</b>, <b>--force</b></p> <p>Overwrite an existing pack</p><p><b>-o</b>, <b>--out-dir</b>=<i>DIRECTORY</i></p> <p>The directory where the pack should be created</p><p><b>install</b> [<i>OPTION</i>...] <i>PACK</i></p> <p>Installs an extension from the bundle <i>PACK</i>.</p><p>The command unpacks the extension files and moves them to the expected location in the user's <b>$HOME</b>, so that it will be loaded in the next session.</p>
<p>It is mainly intended for testing, not as a replacement for the extension website. As extensions have privileged access to the user's session, it is advised to never load extensions from untrusted sources without carefully reviewing their content.</p>
<p><b>Options</b></p> <p><b>--force</b></p>
<p>Override an existing extension</p><p><b>uninstall</b> <i>UUID</i></p> <p>Uninstalls the extension identified by <i>UUID</i>.</p><p><b>upload</b> [<i>OPTION</i>...] <i>PACK</i>...</p> <p>Upload one or more extension packs to &lt;https://extensions.gnome.org&gt;.</p><p>If login credentials are required, they can be entered interactively when prompted. This is generally preferred over the <b>--password</b> or <b>--password-file</b> options, which risk exposing the password in logs, the environment or filesystem (depending on how it was provided).</p>
<p><b>Options</b></p> <p><b>--accept-tos</b></p>
<p>Accept the terms of service at &lt;https://extensions.gnome.org/upload/&gt;</p><p><b>--user</b>=<i>USER</i></p> <p>Username to log into &lt;https://extensions.gnome.org&gt;</p><p><b>--password</b>=<i>PASSWORD</i></p> <p>Password to log into &lt;https://extensions.gnome.org&gt;</p><p><b>--password-file</b>=<i>FILE</i></p> <p>File to read &lt;https://extensions.gnome.org&gt; password from</p><h2>EXIT STATUS</h2>
<p>On success 0 is returned, a non-zero failure code otherwise.</p> <h2>BUGS</h2>
<p>The tool is part of the gnome-shell project, and bugs should be reported in its issue tracker at &lt;https://gitlab.gnome.org/GNOME/gnome-shell/issues&gt;.</p>

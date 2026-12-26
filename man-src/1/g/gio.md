---

title: "gio(1)"
name: "gio"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gio/"
description: "gio – GIO commandline tool"
---

<p>gio - GIO commandline tool</p> <h2>SYNOPSIS</h2>
<pre><code>gio help [COMMAND]
gio version
gio cat LOCATION…
gio copy [OPTION…] SOURCE… DESTINATION
gio info [OPTION…] LOCATION…
gio launch DESKTOP-FILE [FILE-ARG…]
gio list [OPTION…] [LOCATION…]
gio mime MIME-TYPE [HANDLER]
gio mkdir [OPTION…] LOCATION…
gio monitor [OPTION…] [LOCATION…]
gio mount [OPTION…] [LOCATION…]
gio move [OPTION…] SOURCE… DESTINATION
gio open LOCATION…
gio rename LOCATION NAME
gio remove [OPTION…] LOCATION…
gio save [OPTION…] DESTINATION
gio set [OPTION…] LOCATION ATTRIBUTE VALUE…
gio trash [OPTION…] [LOCATION…]
gio tree [OPTION…] [LOCATION…]</code></pre><h2>DESCRIPTION</h2>
<p><b>gio</b> is a utility that makes many of the GIO features available from the commandline. In doing so, it provides commands that are similar to traditional utilities, but let you use GIO locations instead of local files: for example you can use something like <b>smb://server/resource/file.txt</b> as a location.</p>
<p>Plain filenames which contain a colon will be interpreted as URIs with an unknown protocol. To avoid this, prefix them with a path such as <b>./</b>, or with the <b>file:</b> protocol.</p>
<p>Volumes, drives and mounts are limited to the ones which are considered interesting to the user, such as removable drives. System mounts will not be shown, meaning the output from <b>gio mount</b> is not equivalent to the output from tools like <b>fdisk</b>, and <b>gio monitor --mounts</b> will only list events relevant to selected mounts.</p> <h2>COMMANDS</h2>
<p><b>help</b> <i>COMMAND</i></p> <p>Displays a short synopsis of the available commands or provides detailed help on a specific command.</p><p><b>version</b></p> <p>Prints the GLib version to which <b>gio</b> belongs.</p><p><b>cat</b> <i>LOCATION</i>…</p> <p>Concatenates the given files and prints them to the standard output.</p><p>The <b>cat</b> command works just like the traditional <b>cat</b> utility.</p>
<p>Mote: just pipe through <b>cat</b> if you need its formatting options like <b>-n</b>, <b>-T</b> or other.</p>
<p><b>copy</b> [<i>OPTION</i>…] <i>SOURCE</i>… <i>DESTINATION</i></p> <p>Copies one or more files from <b>SOURCE</b> to <b>DESTINATION</b>. If more than one source is specified, the destination must be a directory.</p><p>The <b>copy</b> command is similar to the traditional <b>cp</b> utility.</p>
<p><b>Options</b></p>
<p><b>-T</b>, <b>--no-target-directory</b></p> <p>Don’t copy into <b>DESTINATION</b> even if it is a directory.</p><p><b>-p</b>, <b>--progress</b></p> <p>Show progress.</p><p><b>-i</b>, <b>--interactive</b></p> <p>Prompt for confirmation before overwriting files.</p><p><b>--preserve</b></p> <p>Preserve all attributes of copied files.</p><p><b>-b</b>, <b>--backup</b></p> <p>Create backups of existing destination files.</p><p><b>-P</b>, <b>--no-dereference</b></p> <p>Never follow symbolic links.</p><p><b>--default-permissions</b></p> <p>Use the default permissions of the current process for the destination file, rather than copying the permissions of the source file.</p><p><b>info</b> [<i>OPTION</i>…] <i>LOCATION</i>…</p> <p>Shows information about the given locations.</p><p>The <b>info</b> command is similar to the traditional <b>ls</b> utility.</p>
<p><b>Options</b></p>
<p><b>-w</b>, <b>--query-writable</b></p> <p>List writable attributes.</p><p><b>-f</b>, <b>--filesystem</b></p> <p>Show information about the filesystem that the given locations reside on.</p><p><b>-a</b>, <b>--attributes=&lt;ATTRIBUTES&gt;</b></p> <p>The attributes to get.</p><p>Attributes can be specified with their GIO name, e.g. <b>standard::icon</b>, or just by namespace, e.g. <b>unix</b>, or by <b>*</b>, which matches all attributes. Several attributes or groups of attributes can be specified, separated by commas.</p>
<p>By default, all attributes are listed.</p>
<p><b>-n</b>, <b>--nofollow-symlinks</b></p> <p>Don’t follow symbolic links.</p><p><b>launch</b> <i>DESKTOP-FILE</i> [<i>FILE-ARG</i>…]</p> <p>Launch a desktop file from any location given.</p><p>The <b>launch</b> command extends the behavior of the <b>open</b> command by allowing any desktop file to be launched, not only those registered as file handlers.</p>
<p><b>list</b> [<i>OPTION</i>…] [<i>LOCATION</i>…]</p> <p>Lists the contents of the given locations. If no location is given, the contents of the current directory are shown.</p><p>The <b>list</b> command is similar to the traditional <b>ls</b> utility.</p>
<p><b>Options</b></p>
<p><b>-a</b>, <b>--attributes=&lt;ATTRIBUTES&gt;</b></p> <p>The attributes to get.</p><p>Attributes can be specified with their GIO name, e.g. <b>standard::icon</b>, or just by namespace, e.g. <b>unix</b>, or by <b>*</b>, which matches all attributes. Several attributes or groups of attributes can be specified, separated by commas.</p>
<p>By default, all attributes are listed.</p>
<p><b>-h</b>, <b>--hidden</b></p> <p>Show hidden files.</p><p><b>-l</b>, <b>--long</b></p> <p>Use a long listing format.</p><p><b>-n</b>, <b>--nofollow-symlinks</b></p> <p>Don’t follow symbolic links.</p><p><b>-d</b>, <b>--print-display-names</b></p> <p>Print display names.</p><p><b>-u</b>, <b>--print-uris</b></p> <p>Print full URIs.</p><p><b>mime</b> <i>MIME-TYPE</i> [<i>HANDLER</i>]</p> <p>If no handler is given, the <b>mime</b> command lists the registered and recommended applications for the MIME type. If a handler is given, it is set as the default handler for the MIME type.</p><p>Handlers must be specified by their desktop file name, including the extension. Example: <b>org.gnome.gedit.desktop</b>.</p>
<p><b>mkdir</b> [<i>OPTION</i>…] <i>LOCATION</i>…</p> <p>Creates directories.</p><p>The <b>mkdir</b> command is similar to the traditional <b>mkdir</b> utility.</p>
<p><b>Options</b></p>
<p><b>-p</b>, <b>--parent</b></p> <p>Create parent directories when necessary.</p><p><b>monitor</b> [<i>OPTION</i>…] [<i>LOCATION</i>…]</p> <p>Monitors files or directories for changes, such as creation deletion, content and attribute changes, and mount and unmount operations affecting the monitored locations.</p><p>The <b>monitor</b> command uses the GIO file monitoring APIs to do its job. GIO has different implementations for different platforms. The most common implementation on Linux uses inotify.</p>
<p><b>Options</b></p>
<p><b>-d</b>, <b>--dir=&lt;LOCATION&gt;</b></p> <p>Monitor the given location as a directory. Normally, the file type is used to determine whether to monitor as a file or as a directory.</p><p><b>-f</b>, <b>--file=&lt;LOCATION&gt;</b></p> <p>Monitor the given location as a file. Normally, the file type is used to determine whether to monitor as a file or as a directory.</p><p><b>-D</b>, <b>--direct=&lt;LOCATION&gt;</b></p> <p>Monitor the file directly. This allows changes made via hardlinks to be captured.</p><p><b>-s</b>, <b>--silent=&lt;LOCATION&gt;</b></p> <p>Monitor the file directly, but don’t report changes.</p><p><b>-n</b>, <b>--no-moves</b></p> <p>Report moves and renames as simple deleted/created events.</p><p><b>-m</b>, <b>--mounts</b></p> <p>Watch for mount events.</p><p><b>mount</b> [<i>OPTION</i>…] [<i>LOCATION</i>…]</p> <p>Provides commandline access to various aspects of GIO’s mounting functionality.</p><p>Mounting refers to the traditional concept of arranging multiple file systems and devices in a single tree, rooted at <b>/</b>. Classical mounting happens in the kernel and is controlled by the mount utility. GIO expands this concept by introducing mount daemons that can make file systems available to GIO applications without kernel involvement.</p>
<p>GIO mounts can require authentication, and the <b>mount</b> command may ask for user IDs, passwords, and so on, when required.</p>
<p><b>Options</b></p>
<p><b>-m</b>, <b>--mountable</b></p> <p>Mount as mountable.</p><p><b>-d</b>, <b>--device=&lt;ID&gt;</b></p> <p>Mount volume with device file, or other identifier.</p><p><b>-u</b>, <b>--unmount</b></p> <p>Unmount the location.</p><p><b>-e</b>, <b>--eject</b></p> <p>Eject the location.</p><p><b>-t</b>, <b>--stop=&lt;DEVICE&gt;</b></p> <p>Stop drive with device file.</p><p><b>-s</b>, <b>--unmount-scheme=&lt;SCHEME&gt;</b></p> <p>Unmount all mounts with the given scheme.</p><p><b>-f</b>, <b>--force</b></p> <p>Ignore outstanding file operations when unmounting or ejecting.</p><p><b>-a</b>, <b>--anonymous</b></p> <p>Use an anonymous user when authenticating.</p><p><b>-l</b>, <b>--list</b></p> <p>List all GIO mounts.</p><p><b>-o</b>, <b>--monitor</b></p> <p>Monitor mount-related events.</p><p><b>-i</b>, <b>--detail</b></p> <p>Show extra information.</p><p><b>--tcrypt-pim</b></p> <p>The numeric PIM when unlocking a VeraCrypt volume.</p><p><b>--tcrypt-hidden</b></p> <p>Mount a TCRYPT hidden volume.</p><p><b>--tcrypt-system</b></p> <p>Mount a TCRYPT system volume.</p><p><b>move</b> [<i>OPTION</i>…] <i>SOURCE</i>… <i>DESTINATION</i></p> <p>Moves one or more files from <b>SOURCE</b> to <b>DESTINATION</b>. If more than one source is specified, the destination must be a directory.</p><p>The <b>move</b> command is similar to the traditional <b>mv</b> utility.</p>
<p><b>Options</b></p>
<p><b>-T</b>, <b>--no-target-directory</b></p> <p>Don’t copy into <b>DESTINATION</b> even if it is a directory.</p><p><b>-p</b>, <b>--progress</b></p> <p>Show progress.</p><p><b>-i</b>, <b>--interactive</b></p> <p>Prompt for confirmation before overwriting files.</p><p><b>-b</b>, <b>--backup</b></p> <p>Create backups of existing destination files.</p><p><b>-C</b>, <b>--no-copy-fallback</b></p> <p>Don’t use copy and delete fallback.</p><p><b>open</b> <i>LOCATION</i>…</p> <p>Opens files with the default application that is registered to handle files of this type.</p><p>GIO obtains this information from the shared-mime-info database, with per-user overrides stored in <b>$XDG_DATA_HOME/applications/mimeapps.list</b>.</p>
<p>The <b>mime</b> command can be used to change the default handler for a MIME type.</p>
<p>Environment variables will not be set on the application, as it may be an existing process which is activated to handle the new file.</p>
<p><b>rename</b> <i>LOCATION</i> <i>NAME</i></p> <p>Renames a file.</p><p>The <b>rename</b> command is similar to the traditional <b>rename</b> utility.</p>
<p><b>remove</b> [<i>OPTION</i>…] <i>LOCATION</i>…</p> <p>Deletes each given file.</p><p>This command removes files irreversibly. If you want a reversible way to remove files, see the <b>trash</b> command.</p>
<p>Note that not all URI schemes that are supported by GIO may allow deletion of files.</p>
<p>The <b>remove</b> command is similar to the traditional <b>rm</b> utility.</p>
<p><b>Options</b></p>
<p><b>-f</b>, <b>--force</b></p> <p>Ignore non-existent and non-deletable files.</p><p><b>save</b> [<i>OPTION</i>…] <i>DESTINATION</i></p> <p>Reads from standard input and saves the data to the given location.</p><p>This is similar to just redirecting output to a file using traditional shell syntax, but the <b>save</b> command allows saving to location that GIO can write to.</p>
<p><b>Options</b></p>
<p><b>-b</b>, <b>--backup</b></p> <p>Back up existing destination files.</p><p><b>-c</b>, <b>--create</b></p> <p>Only create the destination if it doesn’t exist yet.</p><p><b>-a</b>, <b>--append</b></p> <p>Append to the end of the file.</p><p><b>-p</b>, <b>--private</b></p> <p>When creating, restrict access to the current user.</p><p><b>-u</b>, <b>--unlink</b></p> <p>When replacing, replace as if the destination did not exist.</p><p><b>-v</b>, <b>--print-etag</b></p> <p>Print the new ETag in the end.</p><p><b>-e</b>, <b>--etag=&lt;ETAG&gt;</b></p> <p>The ETag of the file that is overwritten.</p><p><b>set</b> [<i>OPTION</i>…] <i>LOCATION</i> <i>ATTRIBUTE</i> <i>VALUE</i>…</p> <p>Sets a file attribute on a file.</p><p>File attributes can be specified with their GIO name, e.g <b>standard::icon</b>. Note that not all GIO file attributes are writable. Use the <b>--query-writable</b> option of the <b>info</b> command to list writable file attributes.</p>
<p>If the <b>TYPE</b> is unset, <b>VALUE</b> does not have to be specified. If the <b>TYPE</b> is <b>stringv</b>, multiple values can be given.</p>
<p><b>Options</b></p>
<p><b>-t</b>, <b>--type=&lt;TYPE&gt;</b></p> <p>Specifies the type of the attribute. Supported types are <b>string</b>, <b>stringv</b>, <b>bytestring</b>, <b>boolean</b>, <b>uint32</b>, <b>int32</b>, <b>uint64</b>, <b>int64</b> and <b>unset</b>.</p><p>If the type is not specified, <b>string</b> is assumed.</p>
<p><b>-d</b>, <b>--delete</b></p> <p>Unsets an attribute (same as setting its type to <b>unset</b>).</p><p><b>-n</b>, <b>--nofollow-symlinks</b></p> <p>Don’t follow symbolic links.</p><p><b>trash</b> [<i>OPTION</i>…] [<i>LOCATION</i>…]</p> <p>Sends files or directories to the ‘Trashcan’ or restore them from ‘Trashcan’. This can be a different folder depending on where the file is located, and not all file systems support this concept. In the common case that the file lives inside a user’s home directory, the trash folder is <b>$XDG_DATA_HOME/Trash</b>.</p><p>Note that moving files to the trash does not free up space on the file system until the ‘Trashcan’ is emptied. If you are interested in deleting a file irreversibly, see the <b>remove</b> command.</p>
<p>Inspecting and emptying the ‘Trashcan’ is normally supported by graphical file managers such as Nautilus, but you can also see the trash with the command: <b>gio trash --list</b> or <b>gio list trash://</b>.</p>
<p><b>Options</b></p>
<p><b>-f</b>, <b>--force</b></p> <p>Ignore non-existent and non-deletable files.</p><p><b>--empty</b></p> <p>Empty the trash.</p><p><b>--list</b></p> <p>List files in the trash with their original locations.</p><p><b>--restore</b></p> <p>Restore a file from trash to its original location. A URI beginning with <b>trash://</b> is expected here. If the original directory doesn’t exist, it will be recreated.</p><p><b>tree</b> [<i>OPTION</i>…] [<i>LOCATION</i>…]</p> <p>Lists the contents of the given locations recursively, in a tree-like format. If no location is given, it defaults to the current directory.</p><p>The <b>tree</b> command is similar to the traditional <b>tree</b> utility.</p>
<p><b>Options</b></p>
<p><b>-h</b>, <b>--hidden</b></p> <p>Show hidden files.</p><p><b>-l</b>, <b>--follow-symlinks</b></p> <p>Follow symbolic links.</p><h2>EXIT STATUS</h2>
<p>On success, <b>0</b> is returned, a non-zero failure code otherwise.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-cat/">cat</a>(1) &lt;man:<a href="/docs/linux/man/1-cat/">cat</a>(1)&gt;, <a href="/docs/linux/man/1-cp/">cp</a>(1) &lt;man:<a href="/docs/linux/man/1-cp/">cp</a>(1)&gt;, <a href="/docs/linux/man/1-ls/">ls</a>(1) &lt;man:<a href="/docs/linux/man/1-ls/">ls</a>(1)&gt;, <a href="/docs/linux/man/1-mkdir/">mkdir</a>(1) &lt;man:<a href="/docs/linux/man/1-mkdir/">mkdir</a>(1)&gt;, <a href="/docs/linux/man/1-mv/">mv</a>(1) &lt;man:<a href="/docs/linux/man/1-mv/">mv</a>(1)&gt;, <a href="/docs/linux/man/1-rm/">rm</a>(1) &lt;man:<a href="/docs/linux/man/1-rm/">rm</a>(1)&gt;, <a href="/docs/linux/man/1-tree/">tree</a>(1) &lt;man:<a href="/docs/linux/man/1-tree/">tree</a>(1)&gt;</p>

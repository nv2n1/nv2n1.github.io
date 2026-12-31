---

title: "yapet(1)"
name: "yapet"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yapet/"
description: "yapet – text based password manager"
---

<p>yapet – text based password manager</p> <h2>SYNOPSIS</h2>
<p>yapet [[-c] | [-h] | [-V] [[-i] | [-r rcfile]] [[-s] | [-S]] [-t sec]] [filename] v == DESCRIPTION</p><p>yapet provides a text user interface for storing passwords and associated information (referred to as password records) in files encrypted on disk. A password record is comprised of a record name, host name, user name, password, and comment. A master password is required to encrypt/decrypt the password records in a given file. yapet does not impose a limit of password records per file.</p><p>Files created by yapet always have the suffix .pet. Also, if a file is loaded using the command line, yapet appends the suffix .pet to the filename unless the filename includes this suffix already. By default, yapet refuses to load files not having a file mode of 0600. This behavior can be changed by providing the -s option when starting yapet or using a configuration file (see <a href="/docs/linux/man/5-yapet_config/">yapet_config</a>(5), and OPTIONS).</p><p>After loading a file, the record name of each password record is displayed in a list. Existing password records can be opened by selecting them and pressing Enter. By default, existing password records are opened in read-only mode to avoid accidental changes. Pressing Ctrl+r toggles between read-only and edit mode.</p><p>On terminals supporting colors, the password is hidden if the password record dialog is in read-only mode. The password can be made visible, by either going to edit mode (Ctrl+r), or by pressing Ctrl+t.</p><p>yapet relies on OpenSSL for encryption and decryption of password records. Starting with YAPET 2.0 the cipher used is AES-256. YAPET 2.0 will read and write pre YAPET 2.0 files. Pre YAPET 2.0 files are converted to YAPET 2.0 files when changing the master password. Once converted, the files can no longer be read by pre YAPET 2.0 versions.</p><p>Other features of yapet are:</p><p>•Screen lock after a certain amount of inactivity when password file is loaded (see also <a href="/docs/linux/man/5-yapet_config/">yapet_config</a>(5) and OPTIONS).</p><p>•Password records opened in read-only mode (default) hide the password. Toggling into edit mode reveals the password (see Password Record Dialog Keys).</p><p>•Import of CSV files (see <a href="/docs/linux/man/1-csv2yapet/">csv2yapet</a>(1)).</p><p>•Export of YAPET files to CSV files (see <a href="/docs/linux/man/1-yapet2csv/">yapet2csv</a>(1)).</p><p>•Integrated password generator.</p><h3>Main Window Function Keys</h3><p>Following function keys are recognized in the main window:</p><p>h</p><p>Show an overview of the function keys.</p><p>Enter</p><p>Open the currently selected password record.</p><p>s</p><p>Save changes to currently loaded file.</p><p>r</p><p>Open a file.</p><p>e</p><p>Create a new, empty file.</p><p>l</p><p>Lock the screen immediately. Takes only effect if a file is loaded.</p><p>a</p><p>Add a new password record.</p><p>d</p><p>Delete the currently selected password record.</p><p>o</p><p>Change the sort order of the password record list.</p><p>/</p><p>Search for a password record. The search is only performed on the Name of the password record. Other password record fields won’t be searched.</p><p>n</p><p>Search for the next occurrence of a previous search initiated by /.</p><p>c</p><p>Change the master password of the currently loaded yapet file.</p><p>i</p><p>Show various information about yapet and the loaded file, if any.</p><p>Ctrl+l</p><p>Redraw the entire screen.</p><p>g</p><p>Open the password generator.</p><p>q</p><p>Quit yapet.</p><h3>Cursor Movement Keys</h3><p>Cursor movement, whether in clear text or password fields, is accomplished by using the following keys:</p><p>Left,Ctrl+b</p><p>Moves the cursor one character to the left.</p><p>Right, Ctrl+f</p><p>Moves the cursor one character to the right.</p><p>Home, Ctrl+a</p><p>Moves the cursor to the beginning of the input field.</p><p>End, Ctrl+e</p><p>Moves the cursor to the end of the input field.</p><p>Backspace</p><p>Delete the character left of the cursor.</p><p>Delete, Ctrl+d</p><p>Delete the character under the cursor.</p><p>Ctrl+k</p><p>Delete all characters under and right of the cursor.</p><p>Ctrl+u</p><p>Delete all characters left of the cursor.</p><p>Enter, Tab</p><p>Focus the next widget.</p><p>Shift+Tab</p><p>Focus the previous widget.</p><h3>Password Record Dialog Keys</h3><p>Following function keys are recognized in the password record dialog, besides cursor movement keys (see Cursor Movement Keys):</p><p>Ctrl+r</p><p>Toggle the password record dialog between read-only and edit mode. In read-only mode, yapet hides the password (only supported on color terminals).</p><p>Ctrl+t</p><p>Toggle between hiding and showing the password, without setting the password record dialog to edit mode (only supported on color terminals). Has no effect if the password record dialog is in edit mode.</p><h2>OPTIONS</h2>
<p>The following options are supported:</p>
<p><b>-c</b></p>
<p>Show copyright information.</p>
<p><b>-h</b></p>
<p>Print help text.</p>
<p><b>-i</b></p>
<p>Do not read the configuration file.</p>
<p><b>-r</b> <i>rcfile</i></p>
<p>Read the configuration file specified by <i>rcfile</i>. If this option is not given, the default configuration file read is <i>$HOME/.yapet</i> unless <b>-i</b> is specified.</p>
<p><b>-s</b></p>
<p>Disable the check for the owner and file mode when loading files. Without this option, <b>yapet</b> checks password files for having the same owner as the user running <b>yapet</b> and verifies that the file mode is strictly 0600. If one of these conditions are not met, <b>yapet</b> refuses to load the file.
<br/>
Providing this options disables those checks and <b>yapet</b> will load files with owners other than the process owner of <b>yapet</b> and file modes different from 0600. New files saved while this option is active will have the file mode set according to <b><a href="/docs/linux/man/2-umask/">umask</a></b>(2).</p>
<p><b>-S</b></p>
<p>Enable the check for the owner and file mode when loading files. This option makes <b>yapet</b> to load password files having the owner set to the process owner of <b>yapet</b> and the file mode strictly set to 0600 only. If one of these conditions are not met, <b>yapet</b> refuses to load the file.
<br/>
New files saved while this option is active will have the file mode set to 0600. This is the default mode.</p>
<p><b>-t</b> <i>sec</i></p>
<p>Set the timeout until the screen is locked to <i>sec</i> seconds. The minimum time allowed is 10 seconds. If a smaller value is provided, the timeout will be set to 10 seconds.</p><p>Default: 10 min.</p> <p><b>-V</b></p>
<p>Show version of <b>yapet</b>.</p>
<p><i>filename</i></p>
<p>The file to open upon invocation of <b>yapet</b>. If the file does not exist, <b>yapet</b> asks whether it should be created. Files created by <b>yapet</b> always have the suffix <i>.pet</i>.</p> <h2>FILES</h2>
<p><i>$HOME/.yapet</i></p>
<p>The per-user configuration file. If existing, options are read from this file but can be overridden by the command line options. Processing of this file can be disabled by invoking <b>yapet</b> with the <b>-i</b> option. Refer to the <b><a href="/docs/linux/man/5-yapet_config/">yapet_config</a></b>(5) for an explanation of the per-user configuration file.</p> <h2>ENVIRONMENT</h2>
<p><b>LC_MESSAGES</b></p>
<p>Displaying messages in the specified language. Currently only German is supported besides English.</p> <h2>BUGS</h2>
<p>Please report bugs to <i></i> &lt;https://github.com/RafaelOstertag/yapet/issues&gt;.</p> <h2>AUTHORS</h2>
<p>Rafael Ostertag <i></i> &lt;rafi@guengel.ch&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-yapet_config/">yapet_config</a></b>(5), <b><a href="/docs/linux/man/5-yapet_colors/">yapet_colors</a></b>(5), <b><a href="/docs/linux/man/1-yapet2csv/">yapet2csv</a></b>(1), <b><a href="/docs/linux/man/1-csv2yapet/">csv2yapet</a></b>(1)</p>

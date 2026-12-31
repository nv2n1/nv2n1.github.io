---

title: "zenity(1)"
name: "zenity"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zenity/"
description: "zenity – manual page for zenity 4.2.2"
---

<p>zenity – manual page for zenity 4.2.2</p> <h2>DESCRIPTION</h2>
<p><b>zenity</b> is a program that will display GTK+ dialogs, and return (either in the return code, or on standard output) the users input. This allows you to present information, and ask for information from the user, from all manner of shell scripts.</p>
<p>For example, <b>zenity --question</b> will return either 0, 1 or 5, depending on whether the user pressed <i>OK</i>, <i>Cancel</i> or timeout has been reached. <b>zenity --entry</b> will output on standard output what the user typed into the text entry field.</p>
<p>Comprehensive documentation is also available in the GNOME Help Browser.</p> <h3>Usage:</h3>
<dl> 
 
<dd>zenity [OPTION???]</dd>
</dl> <h3>Help Options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options</dd> 
<dt><b>--help-general</b></dt> 
<dd>Show general options</dd> 
<dt><b>--help-calendar</b></dt> 
<dd>Show calendar options</dd> 
<dt><b>--help-entry</b></dt> 
<dd>Show text entry options</dd> 
<dt><b>--help-error</b></dt> 
<dd>Show error options</dd> 
<dt><b>--help-info</b></dt> 
<dd>Show info options</dd> 
<dt><b>--help-file-selection</b></dt> 
<dd>Show file selection options</dd> 
<dt><b>--help-list</b></dt> 
<dd>Show list options</dd> 
<dt><b>--help-notification</b></dt> 
<dd>Show notification options</dd> 
<dt><b>--help-progress</b></dt> 
<dd>Show progress options</dd> 
<dt><b>--help-question</b></dt> 
<dd>Show question options</dd> 
<dt><b>--help-warning</b></dt> 
<dd>Show warning options</dd> 
<dt><b>--help-scale</b></dt> 
<dd>Show scale options</dd> 
<dt><b>--help-text-info</b></dt> 
<dd>Show text information options</dd> 
<dt><b>--help-color-selection</b></dt> 
<dd>Show color selection options</dd> 
<dt><b>--help-password</b></dt> 
<dd>Show password dialog options</dd> 
<dt><b>--help-forms</b></dt> 
<dd>Show forms dialog options</dd> 
<dt><b>--help-misc</b></dt> 
<dd>Show miscellaneous options</dd>
</dl>
<p>General options</p>
<dl> 
<dt><b>--title</b>=<i>TITLE</i></dt> 
<dd>Set the dialog title</dd> 
<dt><b>--width</b>=<i>WIDTH</i></dt> 
<dd>Set the width</dd> 
<dt><b>--height</b>=<i>HEIGHT</i></dt> 
<dd>Set the height</dd> 
<dt><b>--timeout</b>=<i>TIMEOUT</i></dt> 
<dd>Set dialog timeout in seconds</dd> 
<dt><b>--ok-label</b>=<i>TEXT</i></dt> 
<dd>Set the label of the OK button</dd> 
<dt><b>--cancel-label</b>=<i>TEXT</i></dt> 
<dd>Set the label of the Cancel button</dd> 
<dt><b>--extra-button</b>=<i>TEXT</i></dt> 
<dd>Add an extra button</dd> 
<dt><b>--modal</b></dt> 
<dd>Set the modal hint</dd> 
<dt><b>--attach</b>=<i>WINDOW</i></dt> 
<dd>DEPRECATED; does nothing</dd>
</dl>
<p>Calendar options</p>
<dl> 
<dt><b>--text</b>=<i>TEXT</i></dt> 
<dd>Set the dialog text</dd> 
<dt><b>--day</b>=<i>DAY</i></dt> 
<dd>Set the calendar day</dd> 
<dt><b>--month</b>=<i>MONTH</i></dt> 
<dd>Set the calendar month</dd> 
<dt><b>--year</b>=<i>YEAR</i></dt> 
<dd>Set the calendar year</dd> 
<dt><b>--date-format</b>=<i>PATTERN</i></dt> 
<dd>Set the format for the returned date</dd>
</dl>
<p>Text entry options</p>
<dl> 
<dt><b>--text</b>=<i>TEXT</i></dt> 
<dd>Set the dialog text</dd> 
<dt><b>--entry-text</b>=<i>TEXT</i></dt> 
<dd>Set the entry text</dd> 
<dt><b>--hide-text</b></dt> 
<dd>Hide the entry text</dd>
</dl>
<p>Error options</p>
<dl> 
<dt><b>--text</b>=<i>TEXT</i></dt> 
<dd>Set the dialog text</dd> 
<dt><b>--icon</b>=<i>ICON-NAME</i></dt> 
<dd>Set the icon name</dd> 
<dt><b>--no-wrap</b></dt> 
<dd>Do not enable text wrapping</dd> 
<dt><b>--no-markup</b></dt> 
<dd>Do not enable Pango markup</dd> 
<dt><b>--ellipsize</b></dt> 
<dd>Enable ellipsizing in the dialog text. This fixes the high window size with long texts</dd>
</dl>
<p>Info options</p>
<dl> 
<dt><b>--text</b>=<i>TEXT</i></dt> 
<dd>Set the dialog text</dd> 
<dt><b>--icon</b>=<i>ICON-NAME</i></dt> 
<dd>Set the icon name</dd> 
<dt><b>--no-wrap</b></dt> 
<dd>Do not enable text wrapping</dd> 
<dt><b>--no-markup</b></dt> 
<dd>Do not enable Pango markup</dd> 
<dt><b>--ellipsize</b></dt> 
<dd>Enable ellipsizing in the dialog text. This fixes the high window size with long texts</dd>
</dl>
<p>File selection options</p>
<dl> 
<dt><b>--filename</b>=<i>FILENAME</i></dt> 
<dd>Set the filename</dd> 
<dt><b>--multiple</b></dt> 
<dd>Allow multiple files to be selected</dd> 
<dt><b>--directory</b></dt> 
<dd>Activate directory-only selection</dd> 
<dt><b>--save</b></dt> 
<dd>Activate save mode</dd> 
<dt><b>--separator</b>=<i>SEPARATOR</i></dt> 
<dd>Set output separator character</dd> 
<dt><b>--file-filter</b>=<i>NAME</i> | PATTERN1 PATTERN2 ...</dt> 
<dd>Set a filename filter</dd> 
<dt><b>--confirm-overwrite</b></dt> 
<dd>DEPRECATED; does nothing</dd>
</dl>
<p>List options</p>
<dl> 
<dt><b>--text</b>=<i>TEXT</i></dt> 
<dd>Set the dialog text</dd> 
<dt><b>--column</b>=<i>COLUMN</i></dt> 
<dd>Set the column header</dd> 
<dt><b>--checklist</b></dt> 
<dd>Use check boxes for the first column</dd> 
<dt><b>--radiolist</b></dt> 
<dd>Use radio buttons for the first column</dd> 
<dt><b>--imagelist</b></dt> 
<dd>Use an image for the first column</dd> 
<dt><b>--separator</b>=<i>SEPARATOR</i></dt> 
<dd>Set output separator character</dd> 
<dt><b>--multiple</b></dt> 
<dd>Allow multiple rows to be selected</dd> 
<dt><b>--editable</b></dt> 
<dd>Allow changes to text</dd> 
<dt><b>--print-column</b>=<i>NUMBER</i></dt> 
<dd>Print a specific column (Default is 1. 'ALL' can be used to print all columns)</dd> 
<dt><b>--hide-column</b>=<i>NUMBER</i></dt> 
<dd>Hide a specific column</dd> 
<dt><b>--hide-header</b></dt> 
<dd>Hide the column headers</dd> 
<dt><b>--mid-search</b></dt> 
<dd>DEPRECATED; does nothing</dd>
</dl>
<p>Notification options</p>
<dl> 
<dt><b>--text</b>=<i>TEXT</i></dt> 
<dd>Set the notification text</dd> 
<dt><b>--icon</b>=<i>ICON-NAME</i></dt> 
<dd>Set the icon name</dd> 
<dt><b>--listen</b></dt> 
<dd>Listen for commands on stdin</dd> 
<dt><b>--hint</b>=<i>TEXT</i></dt> 
<dd>DEPRECATED; does nothing</dd>
</dl>
<p>Progress options</p>
<dl> 
<dt><b>--text</b>=<i>TEXT</i></dt> 
<dd>Set the dialog text</dd> 
<dt><b>--percentage</b>=<i>PERCENTAGE</i></dt> 
<dd>Set initial percentage</dd> 
<dt><b>--pulsate</b></dt> 
<dd>Pulsate progress bar</dd> 
<dt><b>--auto-close</b></dt> 
<dd>Dismiss the dialog when 100% has been reached</dd> 
<dt><b>--auto-kill</b></dt> 
<dd>Kill parent process if Cancel button is pressed</dd> 
<dt><b>--no-cancel</b></dt> 
<dd>Hide Cancel button</dd> 
<dt><b>--time-remaining</b></dt> 
<dd>Estimate when progress will reach 100%</dd>
</dl>
<p>Question options</p>
<dl> 
<dt><b>--text</b>=<i>TEXT</i></dt> 
<dd>Set the dialog text</dd> 
<dt><b>--icon</b>=<i>ICON-NAME</i></dt> 
<dd>Set the icon name</dd> 
<dt><b>--no-wrap</b></dt> 
<dd>Do not enable text wrapping</dd> 
<dt><b>--no-markup</b></dt> 
<dd>Do not enable Pango markup</dd> 
<dt><b>--default-cancel</b></dt> 
<dd>Give Cancel button focus by default</dd> 
<dt><b>--ellipsize</b></dt> 
<dd>Enable ellipsizing in the dialog text. This fixes the high window size with long texts</dd> 
<dt><b>--switch</b></dt> 
<dd>Suppress OK and Cancel buttons</dd>
</dl>
<p>Warning options</p>
<dl> 
<dt><b>--text</b>=<i>TEXT</i></dt> 
<dd>Set the dialog text</dd> 
<dt><b>--icon</b>=<i>ICON-NAME</i></dt> 
<dd>Set the icon name</dd> 
<dt><b>--no-wrap</b></dt> 
<dd>Do not enable text wrapping</dd> 
<dt><b>--no-markup</b></dt> 
<dd>Do not enable Pango markup</dd> 
<dt><b>--ellipsize</b></dt> 
<dd>Enable ellipsizing in the dialog text. This fixes the high window size with long texts</dd>
</dl>
<p>Scale options</p>
<dl> 
<dt><b>--text</b>=<i>TEXT</i></dt> 
<dd>Set the dialog text</dd> 
<dt><b>--value</b>=<i>VALUE</i></dt> 
<dd>Set initial value</dd> 
<dt><b>--min-value</b>=<i>VALUE</i></dt> 
<dd>Set minimum value</dd> 
<dt><b>--max-value</b>=<i>VALUE</i></dt> 
<dd>Set maximum value</dd> 
<dt><b>--step</b>=<i>VALUE</i></dt> 
<dd>Set step size</dd> 
<dt><b>--print-partial</b></dt> 
<dd>Print partial values</dd> 
<dt><b>--hide-value</b></dt> 
<dd>Hide value</dd>
</dl>
<p>Text information options</p>
<dl> 
<dt><b>--filename</b>=<i>FILENAME</i></dt> 
<dd>Open file</dd> 
<dt><b>--editable</b></dt> 
<dd>Allow changes to text</dd> 
<dt><b>--font</b>=<i>TEXT</i></dt> 
<dd>Set the text font</dd> 
<dt><b>--checkbox</b>=<i>TEXT</i></dt> 
<dd>Enable an I read and agree checkbox</dd> 
<dt><b>--auto-scroll</b></dt> 
<dd>Auto scroll the text to the end. Only when text is captured from stdin</dd>
</dl>
<p>Color selection options</p>
<dl> 
<dt><b>--color</b>=<i>VALUE</i></dt> 
<dd>Set the color</dd> 
<dt><b>--show-palette</b></dt> 
<dd>Show the palette</dd>
</dl>
<p>Password dialog options</p>
<dl> 
<dt><b>--username</b></dt> 
<dd>Display the username option</dd>
</dl>
<p>Forms dialog options</p>
<dl> 
<dt><b>--add-entry</b>=<i>Field</i> name</dt> 
<dd>Add a new Entry in forms dialog</dd> 
<dt><b>--add-password</b>=<i>Field</i> name</dt> 
<dd>Add a new Password Entry in forms dialog</dd> 
<dt><b>--add-multiline-entry</b>=<i>Field</i> name</dt> 
<dd>Add a new multi-line entry in forms dialog (Since: 4.2)</dd> 
<dt><b>--add-calendar</b>=<i>Calendar</i> field name</dt> 
<dd>Add a new Calendar in forms dialog</dd> 
<dt><b>--add-list</b>=<i>List</i> field and header name</dt> 
<dd>Add a new List in forms dialog</dd> 
<dt><b>--list-values</b>=<i>List</i> of values separated by |</dt> 
<dd>List of values for List</dd> 
<dt><b>--column-values</b>=<i>List</i> of values separated by |</dt> 
<dd>List of values for columns</dd> 
<dt><b>--add-combo</b>=<i>Combo</i> box field name</dt> 
<dd>Add a new combo box in forms dialog</dd> 
<dt><b>--combo-values</b>=<i>List</i> of values separated by |</dt> 
<dd>List of values for combo box</dd> 
<dt><b>--show-header</b></dt> 
<dd>Show the columns header</dd> 
<dt><b>--text</b>=<i>TEXT</i></dt> 
<dd>Set the dialog text</dd> 
<dt><b>--separator</b>=<i>SEPARATOR</i></dt> 
<dd>Set output separator character</dd> 
<dt><b>--forms-date-format</b>=<i>PATTERN</i></dt> 
<dd>Set the format for the returned date</dd>
</dl>
<p>Miscellaneous options</p>
<dl> 
<dt><b>--about</b></dt> 
<dd>About zenity</dd> 
<dt><b>--version</b></dt> 
<dd>Print version</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt><b>--calendar</b></dt> 
<dd>Display calendar dialog</dd> 
<dt><b>--entry</b></dt> 
<dd>Display text entry dialog</dd> 
<dt><b>--error</b></dt> 
<dd>Display error dialog</dd> 
<dt><b>--info</b></dt> 
<dd>Display info dialog</dd> 
<dt><b>--file-selection</b></dt> 
<dd>Display file selection dialog</dd> 
<dt><b>--list</b></dt> 
<dd>Display list dialog</dd> 
<dt><b>--notification</b></dt> 
<dd>Display notification</dd> 
<dt><b>--progress</b></dt> 
<dd>Display progress indication dialog</dd> 
<dt><b>--question</b></dt> 
<dd>Display question dialog</dd> 
<dt><b>--warning</b></dt> 
<dd>Display warning dialog</dd> 
<dt><b>--scale</b></dt> 
<dd>Display scale dialog</dd> 
<dt><b>--text-info</b></dt> 
<dd>Display text information dialog</dd> 
<dt><b>--color-selection</b></dt> 
<dd>Display color selection dialog</dd> 
<dt><b>--password</b></dt> 
<dd>Display password dialog</dd> 
<dt><b>--forms</b></dt> 
<dd>Display forms dialog</dd>
</dl> <h2>EXAMPLES</h2>
<p>Display a file selector with the title <i>Select a file to</i> <i>remove</i>. The file selected is returned on standard output.</p>
<dl> 
 
<dd>zenity --title=&quot;Select a file to remove&quot; --file-selection</dd>
</dl>
<p>Display a text entry dialog with the title <i>Select Host</i> and the text <i>Select the host you would like to flood-ping</i>. The entered text is returned on standard output.</p>
<dl> 
 
<dd>zenity --title &quot;Select Host&quot; --entry --text &quot;Select the host you would like to flood-ping&quot;</dd>
</dl>
<p>Display a dialog, asking <i>Microsoft Windows has been found! Would</i> <i>you like to remove it?</i>. The return code will be 0 (true in shell) if <i>OK</i> is selected, and 1 (false) if <i>Cancel</i> is selected.</p>
<dl> 
 
<dd>zenity --question --title &quot;Alert&quot; --text &quot;Microsoft Windows has been found! Would you like to remove it?&quot;</dd>
</dl>
<p>Show the search results in a list dialog with the title <i>Search Results</i> and the text <i>Finding all header files...</i>.</p>
<dl> 
 
<dd>find . -name '*.h' | zenity --list --title &quot;Search Results&quot; --text &quot;Finding all header files..&quot; --column &quot;Files&quot;</dd>
</dl>
<p>Show a passive notification</p>
<dl> 
 
<dd>zenity --notification --icon=software-update-available --text &quot;System update necessary!&quot;</dd>
</dl>
<p>Display a weekly shopping list in a check list dialog with <i>Apples</i> and <i>Oranges</i> pre selected</p>
<dl> 
 
<dd>zenity --list --checklist --column &quot;Buy&quot; --column &quot;Item&quot; TRUE Apples TRUE Oranges FALSE Pears FALSE Toothpaste</dd>
</dl>
<p>Display a progress dialog while searching for all the postscript files in your home directory</p>
<p>find $HOME -name '*.ps' | zenity --progress --pulsate</p> <h2>AUTHOR</h2>
<p><b>Zenity</b> was originally written by Glynn Foster &lt;glynn.foster@sun.com&gt;. It has since been maintained by a number of contributors since then.</p>
<p>This manual page was originally written by Ross Burton &lt;ross@burtonini.com&gt;. It currently contains portions which are automatically generated, and other portions written by its original author.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dialog/">dialog</a></b>(1)</p>

---

title: "yad(1)"
name: "yad"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yad/"
description: "yad – display GTK+ dialogs from shell scripts or command-line"
---

<p>yad – display GTK+ dialogs from shell scripts or command-line</p>
 <h2>SYNOPSIS</h2>
<pre><code>yad [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>YAD</b> is a program that will display GTK+ dialogs, and return (either in the return code or on standard output) the users input. This allows you to present information, and ask for information from the user, from all manner of shell scripts.</p>
<p><b>YAD</b> is the fork of <b>Zenity</b> program.</p>
 <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (`-').</p>
 <h3>Dialog options</h3>
<dl> 
<dt><b>--app</b></dt> 
<dd>Display application selection dialog.</dd> 
<dt><b>--calendar</b></dt> 
<dd>Display calendar dialog.</dd> 
<dt><b>--color</b></dt> 
<dd>Display color selection dialog.</dd> 
<dt><b>--dnd</b></dt> 
<dd>Display drag-and-drop box.</dd> 
<dt><b>--entry</b></dt> 
<dd>Display text entry dialog.</dd> 
<dt><b>--icons</b></dt> 
<dd>Display box with shortcut icons.</dd> 
<dt><b>--file</b></dt> 
<dd>Display file selection dialog.</dd> 
<dt><b>--font</b></dt> 
<dd>Display font selection dialog.</dd> 
<dt><b>--form</b></dt> 
<dd>Display form dialog</dd> 
<dt><b>--html</b></dt> 
<dd>Display HTML dialog</dd> 
<dt><b>--list</b></dt> 
<dd>Display list dialog</dd> 
<dt><b>--multi-progress</b></dt> 
<dd>Display multi progress bars dialog.</dd> 
<dt><b>--notebook</b></dt> 
<dd>Display notebook dialog.</dd> 
<dt><b>--notification</b></dt> 
<dd>Display notification icon.</dd> 
<dt><b>--print</b></dt> 
<dd>Display print dialog.</dd> 
<dt><b>--progress</b></dt> 
<dd>Display progress indication dialog.</dd> 
<dt><b>--text-info</b></dt> 
<dd>Display text information dialog.</dd> 
<dt><b>--scale</b></dt> 
<dd>Display scale dialog.  </dd>
</dl> <h3>General options</h3>
<dl> 
<dt><b>--title=<i>TITLE</i></b></dt> 
<dd>Set the dialog title.</dd> 
<dt><b>--window-icon=<i>ICON</i></b></dt> 
<dd>Set the window icon.</dd> 
<dt><b>--width=<i>WIDTH</i></b></dt> 
<dd>Set the dialog window width.</dd> 
<dt><b>--height=<i>HEIGHT</i></b></dt> 
<dd>Set the dialog window height.</dd> 
<dt><b>--posx=<i>NUMBER</i></b></dt> 
<dd>Set the X position of dialog window. <i>NUMBER</i> can be negative.</dd> 
<dt><b>--posy=<i>NUMBER</i></b></dt> 
<dd>Set the Y position of dialog window. <i>NUMBER</i> can be negative.</dd> 
<dt><b>--geometry=<i>WIDTHxHEIGHT+X+Y</i></b></dt> 
<dd>Use standard X Window geometry notation for placing dialog. When this option is used, <i>width</i>, <i>height</i>, <i>posx</i>, <i>posy</i>, <i>mouse</i> and <i>center</i> options are ignored.</dd> 
<dt><b>--timeout=<i>TIMEOUT</i></b></dt> 
<dd>Set the dialog timeout in seconds.</dd> 
<dt><b>--timeout-indicator=<i>POSITION</i></b></dt> 
<dd>Show timeout indicator in given position. Positions are <i>top</i>, <i>bottom</i>, <i>left</i> or <i>right</i>. Style of indicator may be set through the users CSS styles.</dd> 
<dt><b>--kill-parent=<i>[SIGNAL]</i></b></dt> 
<dd>Send SIGNAL to parent process. Default value of SIGNAL is a SIGTERM. SIGNAL may be specified by it's number or symbolic name with or without SIG prefix. See <a href="/docs/linux/man/7-signal/">signal</a>(7) for details about signals.</dd> 
<dt><b>--print-xid=<i>[FILENAME]</i></b></dt> 
<dd>Output X Window ID of a yad's window to the specified file or stderr.</dd> 
<dt><b>--plug=<i>KEY</i></b></dt> 
<dd>Run dialog in plug mode for swallow as a notebook tab. See <i>NOTEBOOK</i> section for more.</dd> 
<dt><b>--tabnum=<i>NUMBER</i></b></dt> 
<dd>Set the tab number for plugged dialog. See <i>NOTEBOOK</i> section for more.</dd> 
<dt><b>--text=<i>STRING</i></b></dt> 
<dd>Set the dialog text.</dd> 
<dt><b>--text-align=<i>TYPE</i></b></dt> 
<dd>Set type of dialog text justification. <i>TYPE</i> may be <i>left</i>, <i>right</i>, <i>center</i> or <i>fill</i>.</dd> 
<dt><b>--image=<i>IMAGE</i></b></dt> 
<dd>Set the dialog image which appears on the left side of dialog. <i>IMAGE</i> might be file name or icon name from current icon theme.</dd> 
<dt><b>--icon-theme=<i>THEME</i></b></dt> 
<dd>Use specified GTK icon theme instead of default.</dd> 
<dt><b>--keep-icon-size</b></dt> 
<dd>Don't scale icons. This option affects icons outside icon theme.</dd> 
<dt><b>--expander=<i>[TEXT]</i></b></dt> 
<dd>Hide main widget with expander. <i>TEXT</i> is an optional argument with expander's label.</dd> 
<dt><b>--button=<i>BUTTON:ID</i></b></dt> 
<dd>Add the dialog button. May be used multiple times. <i>ID</i> is an exit code or a command. <i>BUTTON</i> may be a yad stock item name for predefined buttons (like yad-close or yad-ok) or text in a form <i>LABEL[!ICON[!TOOLTIP]]</i> where `!' is an item separator. Full list of stock items may be found in section STOCK ITEMS<i>.</i> <i>If no buttons specified </i><i>OK</i><i> and </i><i>Cancel</i><i> buttons used. See </i><b>EXIT STATUS</b><i> section for more.</i> <i>If </i><i>ID</i><i> have a non-numeric value it treats as a command and click on such button doesn't close the dialog.</i></dd> 
<dt><b>--no-buttons</b></dt> 
<dd>Don't show buttons.</dd> 
<dt><b>--buttons-layout=<i>TYPE</i></b></dt> 
<dd>Set buttons layout type. Possible types are: <i>spread</i>, <i>edge</i>, <i>start</i>, <i>end</i> or <i>center</i>. Default is <i>end</i>.</dd> 
<dt><b>--no-markup</b></dt> 
<dd>Don't use pango markup in dialog's text.</dd> 
<dt><b>--no-escape</b></dt> 
<dd>Don't close dialog if <i>Escape</i> was pressed.</dd> 
<dt><b>--escape-ok</b></dt> 
<dd><i>Escape</i> acts like pressing <i>OK</i> button.</dd> 
<dt><b>--always-print-result</b></dt> 
<dd>Print result for any of the return codes. This option doesn't work if timeout was reached or <i>Escape</i> was pressed.</dd> 
<dt><b>--use-interp=<i>[INTERP]</i></b></dt> 
<dd>All commands runs unter specified interpreter. Default is <i>bash -c '%s'</i>. This option can reduse quoting in commands. If <i>%s</i> is specified, it will be replaced by the command. Otherwise command will be appended to the end of command line.</dd> 
<dt><b>--uri-handler=<i>CMD</i></b></dt> 
<dd>Use <i>CMD</i> as uri handler. By default yad uses <i>open-command</i> parameter from settings. URI replace <i>%s</i> in command string or adds as a last part of command line.</dd> 
<dt><b>--borders=<i>NUM</i></b></dt> 
<dd>Set dialog window borders.</dd> 
<dt><b>--sticky</b></dt> 
<dd>Make window visible on all desktops.</dd> 
<dt><b>--fixed</b></dt> 
<dd>Make window fixed width and height.</dd> 
<dt><b>--center</b></dt> 
<dd>Place window on center of screen.</dd> 
<dt><b>--mouse</b></dt> 
<dd>Place window under mouse position.</dd> 
<dt><b>--on-top</b></dt> 
<dd>Place window over other windows.</dd> 
<dt><b>--undecorated</b></dt> 
<dd>Make window undecorated (remove title and window borders).</dd> 
<dt><b>--skip-taskbar</b></dt> 
<dd>Don't show window in taskbar and pager.</dd> 
<dt><b>--maximized</b></dt> 
<dd>Run dialog window maximized.</dd> 
<dt><b>--fullscreen</b></dt> 
<dd>Run dialog in fullscreen mode. This option may not work on all window managers.</dd> 
<dt><b>--splash</b></dt> 
<dd>Open window with &quot;splashscreen&quot; window hints. For details see description of <i>_NET_WM_WINDOW_TYPE_SPLASH</i> in EWMH specification. The behavior of dialog with this option is HIGHLY DEPENDS on settings of your window manager.</dd> 
<dt><b>--no-focus</b></dt> 
<dd>Dialog window never take focus.</dd> 
<dt><b>--close-on-unfocus</b></dt> 
<dd>Close the dialog window when it loose the focus.</dd> 
<dt><b>--selectable-labels</b></dt> 
<dd>If set, user can select dialog's text and copy it to clipboard. This option also affects on label fields in form dialog.</dd> 
<dt><b>--image-path=<i>PATH</i></b></dt> 
<dd>Add specified path to the standard list of directories for looking for icons. This option can be used multiple times.</dd> 
<dt><b>--rest=<i>FILENAME</i></b></dt> 
<dd>Read extra arguments from given file instead of command line. Each line of a file treats as a single argument.</dd> 
<dt><b>--response=<i>NUMBER</i></b></dt> 
<dd>Set default exit code to <i>NUMBER</i> instead of <i>0</i>.</dd> 
<dt><b>--gtkrc=<i>FILENAME</i></b></dt> 
<dd>Read and parse additional GTK+ CSS styles from given file.</dd> 
<dt><b>--hscroll-policy=<i>TYPE</i></b></dt> 
<dd>Set the policy type for horizontal scrollbars. <i>TYPE</i> can be one of the <i>auto</i>, <i>always</i> or <i>never</i>. Default is <i>auto</i>.</dd> 
<dt><b>--vscroll-policy=<i>TYPE</i></b></dt> 
<dd>Set the policy type for vertical scrollbars. <i>TYPE</i> can be one of the <i>auto</i>, <i>always</i> or <i>never</i>. Default is <i>auto</i>.</dd> 
<dt><b>--enable-spell</b></dt> 
<dd>Enable spell checking in textview widgets</dd> 
<dt><b>--spell-lang=<i>LANGUAGE</i></b></dt> 
<dd>Set spell checking language to <i>LANGUAGE</i>. By default language guesses from current locale. Use option <i>--show-langs</i> for get list of all possible languages.</dd> 
<dt><b>--bool-fmt=<i>TYPE</i></b></dt> 
<dd>Set the output type of boolean values to <i>TYPE</i>. Possible types are <i>T</i>, <i>t</i>, <i>Y</i>, <i>y</i>, <i>O</i>, <i>o</i> and <i>1</i>. <br/> <i>T</i> and <i>t</i> - for <i>true/false</i> pair in appropriate case. <br/> <i>Y</i> and <i>y</i> - for <i>yes/no</i> pair in appropriate case. <br/> <i>O</i> and <i>o</i> - for <i>on/off</i> pair in appropriate case. <br/> <i>1</i> - for <i>1/0</i> pair.  </dd>
</dl> <h3>Application selection options</h3>
<dl> 
<dt><b>--enable-fallback</b></dt> 
<dd>Show fallback applications. <b>--enable-other</b> Show other applications. <b>--enable-all</b> Show all available applications. <b>--extened</b> Shown extended information about choosen application. By default only executable is shown. In extended form the output fields are name, display name, description, icon and executable. <p>Additional argument for application dialog is a mime-type. If mime-type is not specified <i>text/plain</i> will be used.</p>  </dd>
</dl> <h3>Calendar options</h3>
<dl> 
<dt><b>--day=<i>NUMBER</i></b></dt> 
<dd>Set the calendar day.</dd> 
<dt><b>--month=<i>NUMBER</i></b></dt> 
<dd>Set the calendar month.</dd> 
<dt><b>--year=<i>NUMBER</i></b></dt> 
<dd>Set the calendar year.</dd> 
<dt><b>--date-format=<i>PATTERN</i></b></dt> 
<dd>Set the format for the returned date. By default is `%x'. See <i><a href="/docs/linux/man/3-strftime/">strftime</a>(3)</i> for more details.</dd> 
<dt><b>--show-weeks</b></dt> 
<dd>Show the week numbers at the left side of calendar.</dd> 
<dt><b>--details=<i>FILENAME</i></b></dt> 
<dd>Read days description from <i>FILENAME</i>.</dd>
</dl>
<p>File with days details must be in following format:</p>
<dl> 
 
<dd>&lt;date&gt; &lt;description&gt;</dd>
</dl>
<p><i>date</i> field is date in format, specified with <i>--date-format</i> option. <i>description</i> is a string with date details, which may include Pango markup.</p>
 <h3>Color selection options</h3>
<dl> 
<dt><b>--init-color=<i>COLOR</i></b></dt> 
<dd>Set initial color value.</dd> 
<dt><b>--gtk-palette</b></dt> 
<dd>Show system palette inside color dialog. For GTK+3 builds this option shows palette instead of color editor.</dd> 
<dt><b>--alpha</b></dt> 
<dd>Add opacity to output color string.</dd> 
<dt><b>--palette=<i>[FILENAME]</i></b></dt> 
<dd>Show palette and set predefined colors from given filename. By default yad use file <i>/etc/X11/rgb.txt</i>.</dd> 
<dt><b>--expand-palette</b></dt> 
<dd>Expander for list of user-defined colors will be initially opened.</dd> 
<dt><b>--mode=<i>MODE</i></b></dt> 
<dd>Set output color mode. Possible values are <i>hex</i> or <i>rgb</i>. Default is <i>hex</i>. HEX mode looks like <i>#rrggbbaa</i>, RGB mode - <i>rgba(r, g, b, a)</i>. In RGBA mode opacity have values from 0.0 to 1.0.  </dd>
</dl> <h3>Drag-and-Drop box options</h3>
<dl> 
<dt><b>--tooltip</b></dt> 
<dd>Use dialog text as a tooltip for Drag-and-Drop box.</dd> 
<dt><b>--command=<i>CMD</i></b></dt> 
<dd>Run command when data received. Data strings pass to command as an argument or replace <i>%s</i> modifier in a command. By default data just prints to stdout.</dd> 
<dt><b>--exit-on-drop=<i>NUMBER</i></b></dt> 
<dd>Exit after <i>NUMBER</i> of drops was reached. 0 means infinite number of drops, this is the default.  </dd>
</dl> <h3>Text entry options</h3>
<dl> 
<dt><b>--entry-label=<i>STRING</i></b></dt> 
<dd>Set the entry label text.</dd> 
<dt><b>--entry-text=<i>STRING</i></b></dt> 
<dd>Set the initial entry text or default item in combo-box.</dd> 
<dt><b>--hide-text</b></dt> 
<dd>Hide the entry text.</dd> 
<dt><b>--completion</b></dt> 
<dd>Use completion instead of combo-box.</dd> 
<dt><b>--complete=<i>TYPE</i></b></dt> 
<dd>Use specific type for extended completion. <i>TYPE</i> can be <i>any</i> for match any of typed words, <i>all</i> for match all of typed words or <i>regex</i> when typed text treats as regular expression.</dd> 
<dt><b>--editable</b></dt> 
<dd>Allow make changes to text in combo-box.</dd> 
<dt><b>--numeric</b></dt> 
<dd>Use spin button instead of text entry. Additional parameters in command line treats as minimum and maximum values, step value and precisions (in that order). All this values are optional. Default range is from 0 to 65535 with step 1.</dd> 
<dt><b>--float-precision=<i>NUMBER</i></b></dt> 
<dd>Set precision of floating point numbers. By default precision is three digits after point.</dd> 
<dt><b>--licon=<i>IMAGE</i></b></dt> 
<dd>Set an icon on a left side of entry.</dd> 
<dt><b>--licon-action=<i>CMD</i></b></dt> 
<dd>Specify a command which will be run when the left icon clicked. Output of command will be set as entry text.</dd> 
<dt><b>--ricon=<i>IMAGE</i></b></dt> 
<dd>Set an icon on a right side of entry.</dd> 
<dt><b>--ricon-action=<i>CMD</i></b></dt> 
<dd>Specify a command which will be run when the right icon clicked. Output of command will be set as entry text.</dd> 
<dt><b>--num-output</b></dt> 
<dd>Output index of active element instead of text for combo-box entry.</dd>
</dl>
<p>Any extra data specified in command line adds as an items of combo-box entry, except of numeric mode.</p>
<p>If icon specified and icon action is not given, click on icon just clear the entry. Numeric fields will ignore the icons.</p>
 <h3>Iconbox options</h3>
<dl> 
<dt><b>--read-dir=<i>PATH</i></b></dt> 
<dd>Read .desktop files from specified directory.</dd> 
<dt><b>--monitor</b></dt> 
<dd>Watch for changes in directory and automatically update content of iconbox.</dd> 
<dt><b>--generic</b></dt> 
<dd>Use field GenericName instead of Name for shortcut label.</dd> 
<dt><b>--sort-by-name</b></dt> 
<dd>Use field Name instead of filename for sorting items.</dd> 
<dt><b>--descend</b></dt> 
<dd>Sort items in descending order. If data reads from stdin this option is useless without <i>--sort-by-name</i>.</dd> 
<dt><b>--listen</b></dt> 
<dd>Read data from stdin. Data must be in order - <i>Name</i>, <i>Tooltip</i>, <i>Icon</i>, <i>Command</i>, <i>InTerm</i> separated by newline. <i>InTerm</i> is a case insensitive boolean constant (<i>TRUE</i> or <i>FALSE</i>). Sending <i>FormFeed</i> character clears iconbox.</dd> 
<dt><b>--item-width</b></dt> 
<dd>Set items width.</dd> 
<dt><b>--icon-size</b></dt> 
<dd>Force using specified icon size. This option doesn't work in compact mode.</dd> 
<dt><b>--compact</b></dt> 
<dd>Use compact mode. Icon and name of each item is placed in a single row.</dd> 
<dt><b>--single-click</b></dt> 
<dd>Activate items by single mouse click. This option may not works properly in case of compact mode.</dd> 
<dt><b>--term</b></dt> 
<dd>Pattern for terminal. By default use `xterm -e %s' where %s replaced by the command.</dd>
</dl>
<p>If both directory and stdin specified, content of iconbox will be read from directory.</p>
 <h3>File selection options</h3>
<dl> 
<dt><b>--filename=<i>FILENAME</i></b></dt> 
<dd>Set the filename.</dd> 
<dt><b>--multiple</b></dt> 
<dd>Allow selection of multiple filenames in file selection dialog.</dd> 
<dt><b>--directory</b></dt> 
<dd>Activate directory-only selection.</dd> 
<dt><b>--save</b></dt> 
<dd>Activate save mode.</dd> 
<dt><b>--separator=<i>STRING</i></b></dt> 
<dd>Specify separator character when returning multiple filenames.</dd> 
<dt><b>--confirm-overwrite=<i>[TEXT]</i></b></dt> 
<dd>Confirm file selection if filename already exists. Optional argument is a text for confirmation dialog.</dd> 
<dt><b>--quoted-output</b></dt> 
<dd>Output values will be shell-style quoted.  </dd>
</dl> <h3>Font selection options</h3>
<dl> 
<dt><b>--fontname=<i>FONTNAME</i></b></dt> 
<dd>Set the initial font. <i>FONTNAME</i> is a string with font representation in the form <i>&quot;[FAMILY-LIST] [STYLE-OPTIONS] [SIZE]&quot;</i>.</dd> 
<dt><b>--preview</b></dt> 
<dd>Set the preview text.</dd> 
<dt><b>--separate-output</b></dt> 
<dd>Separate output of selected font description.</dd> 
<dt><b>--separator=<i>STRING</i></b></dt> 
<dd>Set output separator character. Default is `|'.</dd> 
<dt><b>--quoted-output</b></dt> 
<dd>Output data will be in shell-style quotes.  </dd>
</dl> <h3>Form options</h3>
<dl> 
<dt><b>--field=<i>LABEL[!TOOLTIP][:TYPE]</i></b></dt> 
<dd>Add field to form. Type may be <i>H</i>, <i>RO</i>, <i>NUM</i>, <i>CHK</i>, <i>CB</i>, <i>CBE</i>, <i>CE</i>, <i>FL</i>, <i>SFL</i>, <i>DIR</i>, <i>CDIR</i>, <i>FN</i>, <i>MFL</i>, <i>MDIR</i>, <i>DT</i>, <i>SCL</i>, <i>APP</i>, <i>CLR</i>, <i>BTN</i>, <i>FBTN</i>, <i>LBL</i> or <i>TXT</i>. <br/> <b>H</b> - hidden field type. All characters are displayed as the invisible char. <br/> <b>RO</b> - field is in read-only mode. <br/> <b>NUM</b> - field is a numeric. Initial value format for this field is <i>VALUE[!RANGE[!STEP![PREC]]]</i>, where <i>RANGE</i> must be in form <i>MIN..MAX</i>. `!' is a default item separator. <i>PREC</i> is a precision for decimals. <br/> <b>CHK</b> - checkbox field. Initial value is a case insensitive boolean constant (<i>TRUE</i> or <i>FALSE</i>). <br/> <b>CB</b> - combo-box field. Initial value is a list <i>VAL1!VAL2!...</i>. The separator is the same as in <i>NUM</i> field. Value started with `^' threats as default for combo-box. <br/> <b>CBE</b> - editable combo-box field. Initial value same as for combo-box. <br/> <b>CE</b> - entry with completion. Initial value same as for combo-box. <br/> <b>FL</b> - file selection button. <br/> <b>SFL</b> - field for create file. <br/> <b>DIR</b> - directory selection button. <br/> <b>CDIR</b> - field for create folder. <br/> <b>FN</b> - font selection button. Initial value same as in font dialog. <br/> <b>MFL</b> - select multiple files. Value of this field is a list of files separated by <i>item-separator</i>. <br/> <b>MDIR</b> - select multiple folders. Value of this field is a list of folders separated by <i>item-separator</i>. <br/> <b>DT</b> - date field. <br/> <b>SCL</b> - scale field. Value of this field in a range 0..100. <br/> <b>APP</b> - application selection button. Input value for this field is mime-type. Output value - executable for selected application. <br/> <b>CLR</b> - color selection button. Output values for this field generates in the same manner as for color dialog. <br/> <b>BTN</b> - button field. Label may be in form text in a form <i>LABEL[!ICON[!TOOLTIP]]</i> where `!' is an item separator. <i>LABEL</i> is a text of button label or yad stock id. <i>ICON</i> is a buttons icon (stock id or file name). <i>TOOLTIP</i> is an optional text for popup help string. Initial value is a command which is running when button is clicked. A special sympols <i>%N</i> in command are replaced by value of field <i>N</i>. If command starts with <i>@</i>, the output of command will be parsed and lines started with number and colon will be treats as a new field values. A quoting style for value when <i>sh -c</i> is used - a single quotes around command and double quotes around -c argument <br/> <b>FBTN</b> - same as button field, but with full relief of a button. <br/> <b>LINK</b> - link button field. <br/> <b>LBL</b> - text label. If field name is empty, horizontal separator line will be shown. <br/> <b>TXT</b> - multiline text entry. This field is always occupy all of form width. <p>Without type field will be a simple text entry.</p> </dd> 
<dt><b>--align=<i>TYPE</i></b></dt> 
<dd>Set alignment of field labels. Possible types are <i>left</i>, <i>center</i> or <i>right</i>. Default is left.</dd> 
<dt><b>--columns=<i>NUMBER</i></b></dt> 
<dd>Set number of columns in form. Fields will be placed from top to bottom.</dd> 
<dt><b>--separator=<i>STRING</i></b></dt> 
<dd>Set output separator character. Default is `|'.</dd> 
<dt><b>--focus-field=<i>NUMBER</i></b></dt> 
<dd>Set focused field.</dd> 
<dt><b>--cycle-read</b></dt> 
<dd>Cycled reading of stdin data. Sending FormFeed character clears the form. This symbol may be sent as <i>echo -e '\f'</i>.</dd> 
<dt><b>--item-separator=<i>STRING</i></b></dt> 
<dd>Set separator character for combo-box or scale values. Default is `!'.</dd> 
<dt><b>--date-format=<i>PATTERN</i></b></dt> 
<dd>Set the format for the date fields (same as in calendar dialog).</dd> 
<dt><b>--float-precision=<i>NUMBER</i></b></dt> 
<dd>Set precision of floating point numbers. By default precision is three digits after point.</dd> 
<dt><b>--complete=<i>TYPE</i></b></dt> 
<dd>Use specific type for extended completion. <i>TYPE</i> can be <i>any</i> for match any of typed words, <i>all</i> for match all of typed words or <i>regex</i> when typed text treats as regular expression.</dd> 
<dt><b>--scroll</b></dt> 
<dd>Make form scrollable.</dd> 
<dt><b>--quoted-output</b></dt> 
<dd>Output values will be in shell-style quotes.</dd> 
<dt><b>--output-by-row</b></dt> 
<dd>Output field values row by row if several columns is specified.</dd> 
<dt><b>--num-output</b></dt> 
<dd>Output index of active element instead of text for combo-box fields.</dd>
</dl>
<p>Additional data in command line interprets as a default values for form fields. A special value <i>@disabled@</i> makes corresponding field inactive. If no extra arguments specified in a command line, data will be readed from stdin, one value per line. Cycled reading means that for <i>N</i> fields <i>N+1</i> value will replace the first field. Empty values are skipped when reading from stdin.</p>
 <h3>HTML options</h3>
<dl> 
<dt><b>--uri=<i>URI</i></b></dt> 
<dd>Open specified location. <i>URI</i> can be a filename or internet address. If <i>URI</i> is not an existing file and protocol is not specified a prefix <i>http://</i> will be added to <i>URI</i>.</dd> 
<dt><b>--browser</b></dt> 
<dd>Turn on browser mode. In this mode all clicked links will be opened in html widget and command <i>Open</i> will be added to context menu.</dd> 
<dt><b>--print-uri</b></dt> 
<dd>Print clicked links to standard output. By default clicked links opens with <i>xdg-open</i>.</dd> 
<dt><b>--mime=<i>MIME</i></b></dt> 
<dd>Set mime type of data passed to standard input to <i>MIME</i>. Default is <i>text/html</i>.</dd> 
<dt><b>--encodintg=<i>ENCODING</i></b></dt> 
<dd>Set encoding of data passed to standard input to <i>ENCODING</i>. Default is <i>UTF-8</i>.</dd> 
<dt><b>--uri-handler=<i>CMD</i></b></dt> 
<dd>Set external handler for clicked uri. <i>%s</i> will be replaced by activated uri. Return code of the <i>CMD</i> must be <i>0</i> for keep working, <i>1</i> for ignoring uri and <i>2</i> for downloading uri. This option works only in browser mode. There are two environment variables available in handler - <i>YAD_HTML_BUTTON</i> with value of pressed mouse button and <i>YAD_HTML_STATE</i> with value of bitmask with the the state of the modifier keys.</dd> 
<dt><b>--user-agent=<i>STRING</i></b></dt> 
<dd>Set user agent string. Default is <i>YAD-Webkit (@VERSION@)</i></dd> 
<dt><b>--user-style=<i>URI</i></b></dt> 
<dd>Set path or uri to custom user styles. Path to local file can be an absolute file name or uri with <i>file://</i> prefix.</dd>
</dl>
<p>When dialog wors in browser mode additional data in command line interprets as <i>URI</i>.</p>
 <h3>List options</h3>
<dl> 
<dt><b>--column=<i>STRING[:TYPE]</i></b></dt> 
<dd>Set the column header. Types are <i>TEXT</i>, <i>NUM</i>, <i>SZ</i>, <i>FLT</i>, <i>CHK</i>, <i>RD</i>, <i>BAR</i>, <i>IMG</i>, <i>HD</i> or <i>TIP</i>. <i>TEXT</i> type is default. Use <i>NUM</i> for integers and <i>FLT</i> for double values. <i>TIP</i> is used for define tooltip column. <i>SZ</i> size column type. Works exactly like <i>NUM</i> column but shows human readable sizes instead of numbers. <i>CHK</i> (checkboxes) and <i>RD</i> (radio toggle) are a boolean columns. <i>BAR</i> is a progress bar column. Value must be between <i>0</i> and <i>100</i>. If value is outside is range it will be croped to neares legal value. <i>HD</i> type means a hidden column. Such columns are not displayes in the list, only in output. <i>IMG</i> may be path to image or icon name from currnet GTK+ icon theme. Size of icons may be set in gtk config file at GTK_ICON_SIZE_MENU position of gtk-icon-sizes. Image field prints as empty value. <p>Special column names <i>@fore@</i>, <i>@back@</i> and <i>@font@</i> sets corresponding rows attributes. Values of those columns don't show in results.</p> <p>Column title can be specified in form <i>name!tooltip</i> and Pango markup can be used in <i>name</i> and <i>tooltip</i> parts.</p> </dd> 
<dt><b>--tree</b></dt> 
<dd>Enbale tree mode. In this mode extra data in form <i>ROW_ID[:PARENT_ID]</i> must be passed to yad before each row. See <b>EXAMPLES</b> for details.</dd> 
<dt><b>--checklist</b></dt> 
<dd>Use check boxes for the first column. Output checked rows instead of selected rows. Disable multiple selection.</dd> 
<dt><b>--radiolist</b></dt> 
<dd>Same as <i>--checklist</i> but with a radio toggle for the first column.</dd> 
<dt><b>--separator=<i>STRING</i></b></dt> 
<dd>Set output separator characters.</dd> 
<dt><b>--multiple</b></dt> 
<dd>Allow multiple rows to be selected.</dd> 
<dt><b>--editable</b></dt> 
<dd>Allow changes to text.</dd> 
<dt><b>--editable-cols=<i>LIST</i></b></dt> 
<dd>Set the list of editable columns. <i>LIST</i> must be a string of numbers separated by comma.</dd> 
<dt><b>--no-headers</b></dt> 
<dd>Do not show column headers.</dd> 
<dt><b>--no-click</b></dt> 
<dd>Disable sorting of column content by clicking on its header.</dd> 
<dt><b>--no-rules-hint</b></dt> 
<dd>Don't draw even and odd rows by a different colors. This option depends on your current gtk theme and may not work.</dd> 
<dt><b>--grid-lines=<i>TYPE</i></b></dt> 
<dd>Draw grid lines of type <i>TYPE</i> in list dialog. <i>TYPE</i> can be one of the <i>hor[izontal]</i>, <i>vert[ical]</i> of <i>both</i>.</dd> 
<dt><b>--no-selection</b></dt> 
<dd>Disable selection in list.</dd> 
<dt><b>--print-all</b></dt> 
<dd>Print all data from the list.</dd> 
<dt><b>--print-column=<i>NUMBER</i></b></dt> 
<dd>Specify what column will be printed to standard output. <i>0</i> may be used to print all columns (this is default).</dd> 
<dt><b>--hide-column=<i>NUMBER</i></b></dt> 
<dd>Hide a specific column.</dd> 
<dt><b>--expand-column=<i>NUMBER</i></b></dt> 
<dd>Set the column expandable by default. <i>0</i> sets all columns expandable.</dd> 
<dt><b>--search-column=<i>NUMBER</i></b></dt> 
<dd>Set the quick search column. <i>0</i> mean to disable searching. By default search mades on first column.</dd> 
<dt><b>--tooltip-column=<i>NUMBER</i></b></dt> 
<dd>Set the column with popup tooltips.</dd> 
<dt><b>--sep-column=<i>NUMBER</i></b></dt> 
<dd>Set the row separator column. If the cell value from this column equal to specified row separator value such row will be draw as separator. Separator value must be set.</dd> 
<dt><b>--sep-value=<i>TEXT</i></b></dt> 
<dd>Set the <i>TEXT</i> as a row separator value. This feature highly depends on your current GTK+ theme and may not work properly.</dd> 
<dt><b>--limit=<i>NUMBER</i></b></dt> 
<dd>Set the number of rows in list dialog. Will be shown only the last <i>NUMBER</i> rows. This option will take effect only when data reading from stdin.</dd> 
<dt><b>--wrap-width=<i>NUMBER</i></b></dt> 
<dd>Set the width of column before wrapping to <i>NUMBER</i>.</dd> 
<dt><b>--wrap-cols=<i>LIST</i></b></dt> 
<dd>Set the list of wrapped columns. <i>LIST</i> must be a string of numbers separated by comma.</dd> 
<dt><b>--ellipsize=<i>TYPE</i></b></dt> 
<dd>Set ellipsize mode for text columns. <i>TYPE</i> may be <i>NONE</i>, <i>START</i>, <i>MIDDLE</i> or <i>END</i>.</dd> 
<dt><b>--ellipsize-cols=<i>LIST</i></b></dt> 
<dd>Set the list of ellipsized columns. <i>LIST</i> must be a string of numbers separated by comma.</dd> 
<dt><b>--dclick-action=<i>CMD</i></b></dt> 
<dd>Set the <i>CMD</i> as a double-click command. When user double-clicked on row, <i>CMD</i> will be launched with values of all columns as an arguments. By default double-click selects row and act as <i>OK</i> button for simple lists, set the checkbox if <i>--checklist</i> specified and do nothing when list run with <i>--multiple</i> option. When double-click specified <i>Enter</i> acts as a double-click and <i>Ctrl+Enter</i> acts as an <i>OK</i> button. <i>CMD</i> may contain a special character `%s' for setting a position for arguments. By default arguments will be concatenated to the end of <i>CMD</i>. If <i>CMD</i> starts with <i>@</i>, its output will replace values of current row. This option doesn't work with <i>--editable</i>.</dd> 
<dt><b>--select-action=<i>CMD</i></b></dt> 
<dd>Set the <i>CMD</i> as a action when selection is changed. <i>CMD</i> will be launched with values of all columns as an arguments. <i>CMD</i> may contain a special character `%s' for setting a position for arguments. By default arguments will be concatenated to the end of <i>CMD</i>. This option doesn't work with <i>--multiple</i>.</dd> 
<dt><b>--row-action=<i>CMD</i></b></dt> 
<dd>Set the <i>CMD</i> as a action when the row is added, modified or removed. First argument for the command is the name of action (<i>add</i>, <i>edit</i> or <i>del</i>). The rest of command line is data from selected row. Output of this command sets the new row values.</dd> 
<dt><b>--tree-expanded</b></dt> 
<dd>Expand all tree nodes at startup.</dd> 
<dt><b>--regex-search</b></dt> 
<dd>Use regular expressions in search for text fields.</dd> 
<dt><b>--listen</b></dt> 
<dd>Listen data from stdin even if command-line values was specified.</dd> 
<dt><b>--quoted-output</b></dt> 
<dd>Output values will be shell-style quoted.</dd> 
<dt><b>--float-precision=<i>NUMBER</i></b></dt> 
<dd>Set precision of floating point numbers. By default precision is three digits after point.</dd> 
<dt><b>--add-on-top</b></dt> 
<dd>Add new records at the top of the list.</dd> 
<dt><b>--tail</b></dt> 
<dd>Autoscroll to the end of the list when a new row will be added.</dd> 
<dt><b>--iec-format</b></dt> 
<dd>Use IEC (base 1024) units with for size values. With this option values will have suffixes KiB, MiB, GiB.</dd> 
<dt>Sending FormFeed character to list clears it. This symbol may be sent as <i>echo -e '\f'</i>.</dt> 
 
<dt><b>--simple-tips</b></dt> 
<dd>Don't use markup in tooltips even if text has a valid markup.</dd> 
<dt><b>--header-tips</b></dt> 
<dd>Use header name as a fallback tooltip text.  </dd>
</dl> <h3>Notebook options</h3>
<dl> 
<dt><b>--key=<i>KEY</i></b></dt> 
<dd>Set the key of the children.</dd> 
<dt><b>--tab=<i>TEXT</i></b></dt> 
<dd>Add tab with specified label to notebook. <i>TEXT</i> may be in a form <i>LABEL[!ICON[!TOOLTIP]]</i> where `!' is an item separator.</dd> 
<dt><b>--tab-pos=<i>TYPE</i></b></dt> 
<dd>Set the tabs position. Value may be <i>top</i>, <i>bottom</i>, <i>left</i>, or <i>right</i>. Default is <i>top</i>.</dd> 
<dt><b>--tab-borders=<i>NUMBER</i></b></dt> 
<dd>Set the borders width around widget in tabs.</dd> 
<dt><b>--active-tab=<i>NUMBER</i></b></dt> 
<dd>Set active tab.</dd> 
<dt><b>--expand</b></dt> 
<dd>Expand all tabs to full width of a dialog window.</dd>
</dl>
<p>See <b>NOTEBOOK and PANED</b> section for more about notebook dialog.</p>
 <h3>Notification options</h3>
<dl> 
<dt><b>--command=<i>CMD</i></b></dt> 
<dd>Set the command running when clicked on the icon. Default action is <i>quit</i> if <i>--listen</i> not specified.</dd> 
<dt><b>--listen</b></dt> 
<dd>Listen for commands on stdin. See <b>NOTIFICATION</b> section.</dd> 
<dt><b>--separator=<i>STRING</i></b></dt> 
<dd>Set separator character for menu values. Default is <i>|</i>.</dd> 
<dt><b>--item-separator=<i>STRING</i></b></dt> 
<dd>Set separator character for menu items. Default is <i>!</i>.</dd> 
<dt><b>--menu=<i>STRING</i></b></dt> 
<dd>Set initial menu for right-click.</dd> 
<dt><b>--no-middle</b></dt> 
<dd>Disable exit on middle click.</dd> 
<dt><b>--hidden</b></dt> 
<dd>Doesn't show icon at startup.</dd> 
<dt><b>--icon-size=<i>SIZE</i></b></dt> 
<dd>Set notification icon size to <i>SIZE</i>. This option doesn't works for themed icons.</dd>
</dl>
<p>See <b>NOTIFICATION</b> section for more about separators.</p>
 <h3>Paned options</h3>
<dl> 
<dt><b>--key=<i>KEY</i></b></dt> 
<dd>Set the key of the children.</dd> 
<dt><b>--orient=<i>TYPE</i></b></dt> 
<dd>Set orientation of panes inside dialog. <i>TYPE</i> may be in <i>hor[izontal]</i> or <i>vert[ical]</i>.</dd> 
<dt><b>--splitter=<i>POS</i></b></dt> 
<dd>Set the initial splitter position.</dd>
</dl>
<p>See <b>NOTEBOOK and PANED</b> section for more about paned dialog.</p>
 <h3>Picture options</h3>
<dl> 
<dt><b>--size=<i>VALUE</i></b></dt> 
<dd>Set initial size of picture. Available values are <i>fit</i> for fitting image in window or <i>orig</i> for show picture in original size.</dd> 
<dt><b>--inc=NUMBER</b></dt> 
<dd>Set increment value for scaling image.</dd> 
<dt><b>--filename=<i>FILENAME</i></b></dt> 
<dd>Set picture filename.</dd>
</dl>
<p>Some actions on a picture like scaling or rotating available from popup menu. Those actions can be made only on static images.</p>
 <h3>Print options</h3>
<dl> 
<dt><b>--type=<i>TYPE</i></b></dt> 
<dd>Set source file type. <i>TYPE</i> may be a <i>TEXT</i> for text files, <i>IMAGE</i> for image files or <i>RAW</i> for files in postscript or pdf formats.</dd> 
<dt><b>--filename=<i>FILENAME</i></b></dt> 
<dd>Set name or path to the source file.</dd> 
<dt><b>--headers</b></dt> 
<dd>Add headers to the top of page with filename and page number. This option doesn't work for <i>RAW</i> type.</dd> 
<dt><b>--add-preview</b></dt> 
<dd>Add <i>Preview</i> button to the print dialog. This option doesn't work for <i>RAW</i> type.</dd> 
<dt><b>--fontname=<i>FONTNAME</i></b></dt> 
<dd>Set the font for printing text. <i>FONTNAME</i> is a string with font representation in the form <i>&quot;[FAMILY-LIST] [STYLE-OPTIONS] [SIZE]&quot;</i>. This option works only for <i>TEXT</i> type.  </dd>
</dl> <h3>Progress options</h3>
<p>When the --progress option is used, yad reads lines of progress data from stdin. When the lines begin with <i>#</i> the text after <i>#</i> is displayed in the progress bar label. Numeric values treats like a persents for progress bar.</p>
<dl> 
<dt><b>--bar=<i>LABEL[:TYPE]</i></b></dt> 
<dd>Add progress bar. <i>LABEL</i> is a text label for progress bar. <i>TYPE</i> is a progress bar type. Types are: <i>NORM</i> for normal progress bar, <i>RTL</i> for inverted progress bar and <i>PULSE</i> for pulsate progress bar. If no bars specified, the progress dialog works in <i>single-bar</i> mode.</dd> 
<dt><b>--vertical</b></dt> 
<dd>Set vertical orientation of progress bars.</dd> 
<dt><b>--align=<i>TYPE</i></b></dt> 
<dd>Set alignment of bar labels. Possible types are <i>left</i>, <i>center</i> or <i>right</i>. Default is left.</dd> 
<dt><b>--progress-text=<i>TEXT</i></b></dt> 
<dd>Set the label of progress bar to <i>TEXT</i>. This option works only in <i>single-bar</i> mode.</dd> 
<dt><b>--hide-text</b></dt> 
<dd>Hide text in progress bars.</dd> 
<dt><b>--rtl</b></dt> 
<dd>Set Right-To-Left progress bar direction. This option works only in <i>single-bar</i> mode.</dd> 
<dt><b>--auto-close</b></dt> 
<dd>Close dialog when 100% has been reached.</dd> 
<dt><b>--auto-kill</b></dt> 
<dd>Kill parent process if cancel button is pressed.</dd> 
<dt><b>--pulsate</b></dt> 
<dd>Pulsate progress bar. This option works only in <i>single-bar</i> mode.</dd> 
<dt><b>--enable-log<i>[=TEXT]</i></b></dt> 
<dd>Show log window. This window gathers all of lines from stdin, started from <i>#</i> instead of setting appropriate progress text. Optional argument <i>TEXT</i> is a text label for window expander.</dd> 
<dt><b>--log-on-top</b></dt> 
<dd>Place log window above progress bars.</dd> 
<dt><b>--log-expanded</b></dt> 
<dd>Start with expanded log window.</dd> 
<dt><b>--log-height</b></dt> 
<dd>Set the height of log window.</dd>
</dl>
<p>Initial values for bars sets as an extra arguments. Each lines with progress data passed to stdin must be started from <i>N:</i> where <i>N</i> is a number of progress bar. In a <i>single-bar</i> mode <i>N:</i> is not needed.</p>
 <h3>Text info options</h3>
<dl> 
<dt><b>--filename=<i>FILENAME</i></b></dt> 
<dd>Open specified file.</dd> 
<dt><b>--editable</b></dt> 
<dd>Allow changes to text.</dd> 
<dt><b>--wrap</b></dt> 
<dd>Enable text wrapping.</dd> 
<dt><b>--formatted</b></dt> 
<dd>Enable Pango markup. This option doesn't work with <i>--editable</i> option.</dd> 
<dt><b>--justify=<i>TYPE</i></b></dt> 
<dd>Set justification. <i>TYPE</i> may be <i>left</i>, <i>right</i>, <i>center</i> or <i>fill</i>. Default is <i>left</i>.</dd> 
<dt><b>--margins=<i>NUMBER</i></b></dt> 
<dd>Set text margins to <i>NUMBER</i>.</dd> 
<dt><b>--tail</b></dt> 
<dd>Autoscroll to end when new text appears. Works only when text is read from stdin.</dd> 
<dt><b>--show-cursor</b></dt> 
<dd>Show cursor in read-only mode.</dd> 
<dt><b>--show-uri</b></dt> 
<dd>Make links in text clickable. Links opens with <i>xdg-open</i> command.</dd> 
<dt><b>--fore=<i>COLOR</i></b></dt> 
<dd>Set default color for text.</dd> 
<dt><b>--back=<i>COLOR</i></b></dt> 
<dd>Set default color for background.</dd> 
<dt><b>--uri-color=<i>COLOR</i></b></dt> 
<dd>Set color for links. Default is <i>blue</i>.</dd> 
<dt><b>--lang=LANGUAGE</b></dt> 
<dd>Highlight syntax for specified <i>LANGUAGE</i>. This option works only if yad builds with gtksourceview.</dd> 
<dt><b>--theme=THEME</b></dt> 
<dd>Set used theme to <i>THEME</i>. This option works only if yad builds with gtksourceview. Use option <i>--show-themes</i> for get list of all available themes.</dd> 
<dt><b>--listen</b></dt> 
<dd>Listen data from stdin even if filename was specified. <p>If <i>fontname</i> option is specified for text dialog, the description of font must be in CSS style (not in a Pango style). Sending FormFeed character to text dialog clears it. This symbol may be sent as <i>echo -e '\f'</i>. Pressing <i>Ctrl+S</i> popups the search entry in text dialog.</p>  </dd>
</dl> <h3>Scale options</h3>
<dl> 
<dt><b>--value=<i>VALUE</i></b></dt> 
<dd>Set initial value.</dd> 
<dt><b>--min-value=<i>VALUE</i></b></dt> 
<dd>Set minimum value.</dd> 
<dt><b>--max-value=<i>VALUE</i></b></dt> 
<dd>Set maximum value.</dd> 
<dt><b>--step=<i>VALUE</i></b></dt> 
<dd>Set step size.</dd> 
<dt><b>--enforce-step</b></dt> 
<dd>Only allow values in step increments.</dd> 
<dt><b>--page=<i>VALUE</i></b></dt> 
<dd>Set paging size. By default page value is STEP*10.</dd> 
<dt><b>--print-partial</b></dt> 
<dd>Print partial values.</dd> 
<dt><b>--hide-value</b></dt> 
<dd>Hide value.</dd> 
<dt><b>--vertical</b></dt> 
<dd>Show vertical scale.</dd> 
<dt><b>--invert</b></dt> 
<dd>Invert scale direction.</dd> 
<dt><b>--inc-buttons</b></dt> 
<dd>Show buttons on edges of a scale for increasing or decreasing scale value.</dd> 
<dt><b>--mark=<i>[NAME]:VALUE</i></b></dt> 
<dd>Add a mark to scale. May be used multiple times. <i>NAME</i> is an optional arguments for set label to mark.  </dd>
</dl> <h3>File filters options</h3>
<dl> 
<dt><b>--file-filter=<i>NAME | PATTERN1 PATTERN2 ...</i></b></dt> 
<dd>Add a filename filter. <i>NAME</i> is a displayed filter name, <i>PATTERN</i> is a shell-style filename pattern (for example *.txt). This option may be used multiple times.</dd> 
<dt><b>--mime-filter=<i>NAME | MIME1 MIME2 ...</i></b></dt> 
<dd>Add a mime-type filter. <i>NAME</i> is a displayed filter name, <i>PATTERN</i> is a name of mime type (for example text/plain). This option may be used multiple times.</dd> 
<dt><b>--image-filter=<i>[NAME]</i></b></dt> 
<dd>Add filter for images supported by gdk-pixbuf library. <i>NAME</i> in as optional name for this filter.</dd> 
<dt>This options applies to all of yad's file chooser dialogs.</dt> 

</dl> <h3>File preview options</h3>
<dl> 
<dt><b>--add-preview</b></dt> 
<dd>Add preview widget. Preview images loads from normal (default) or large thumbnails according to XDG Thumbnails specification v0.8.0 (http://standards.freedesktop.org/thumbnail-spec/latest/) or creates by yad for image files and saves as normal or large thumbnails.</dd> 
<dt><b>--large-preview</b></dt> 
<dd>Use large previews by default. This option can be permanently turned on through yad settings.</dd> 
<dt>This options applies to all of yad's file chooser dialogs.</dt> 
 
<dt><b>NOTE:</b> YAD doesn't check mtime for thumbnailed images and doesn't updates preview if origial file was changed after thumbnail was created.</dt> 

</dl> <h3>Miscellaneous options</h3>
<dl> 
<dt><b>-?, --help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>--about</b></dt> 
<dd>Display an about dialog.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version of program.</dd> 
<dt><b>--show-langs</b></dt> 
<dd>Show list of possible languages for spell checking. Available only if yad builds with <i>GtkSpell</i> support.</dd> 
<dt><b>--show-themes</b></dt> 
<dd>Show list of possible GtkSourceView themes. Available only if yad builds with <i>GtkSourceView</i> support.  </dd>
</dl>
<p>Also the standard GTK+ options are accepted.</p>
 <h2>NOTEBOOK and PANED</h2>
<p>Notebook is a complex dialog which swallow other dialogs in his tabs. Dialogs identifies by unique key (integer) and must be runs in a special plug mode (--plug option). Following example runs notebook dialog with two tabs, first has a simple text and second is an entry dialog.</p>

<pre>#! /bin/sh

yad --plug=12345 --tabnum=1 --text=&quot;first tab with text&quot; &amp;&gt; res1 &amp;
yad --plug=12345 --tabnum=2 --text=&quot;second tab&quot; --entry &amp;&gt; res2 &amp;
yad --notebook --key=12345 --tab=&quot;Tab 1&quot; --tab=&quot;Tab 2&quot;</pre>
<p>NOTE: The order of output results for tabs is undefined!</p>
<p>Paned works in a same manner as a notebook with one restriction - only first and secong plug dialogs will be swallowed to panes.</p>
 <h2>NOTIFICATION</h2>
<p>Allows commands to be sent to yad in the form <b>command:args</b>. Possible commands are <i>icon</i>, <i>tooltip</i>, <i>visible</i>, <i>action</i>, <i>menu</i> and <i>quit</i>.</p>
<dl> 
<dt><b>icon:ICONNAME</b></dt> 
<dd>Set notification icon to ICONNAME.</dd> 
<dt><b>tooltip:STRING</b></dt> 
<dd>Set notification tooltip.</dd> 
<dt><b>visible:[true|false|blink]</b></dt> 
<dd>Set notification icon to visible, invisible or blinking states.</dd> 
<dt><b>action:COMMAND</b></dt> 
<dd>Specify the command running when click on the icon. There are two special commands - <i>menu</i> for popup user defined menu and <i>quit</i> for exit the program.</dd> 
<dt><b>menu:STRING</b></dt> 
<dd>Set popup menu for notification icon. STRING must be in form <i>name1[!action1[!icon1]]|name2[!action2[!icon2]]...</i>. Empty name add separator to menu. Separator character for values (e.g. `|') sets with --separator argument. Separator character for menu items (e.g. `!') sets with --item-separator argument.</dd> 
<dt><b>quit</b></dt> 
<dd>Exit the program. Middle click on icon also send <i>quit</i> command.  </dd>
</dl> <h2>STOCK ITEMS</h2>
<dl> 
<dt>This is a list of predefined items available in <i>yad</i>.</dt> 
<dd>  <table> <tr> </tr> <tr style="border-bottom-style: solid;"> <td>ID</td> <td>Label text</td> <td>Icon name</td> </tr> <tr> <td>yad-about</td> <td>About</td> <td>help-about</td> </tr> <tr> <td>yad-add</td> <td>Add</td> <td>list-add</td> </tr> <tr> <td>yad-apply</td> <td>Apply</td> <td>gtk-apply</td> </tr> <tr> <td>yad-cancel</td> <td>Cancel</td> <td>gtk-cancel</td> </tr> <tr> <td>yad-clear</td> <td>Clear</td> <td>document-clear</td> </tr> <tr> <td>yad-close</td> <td>Close</td> <td>window-close</td> </tr> <tr> <td>yad-edit</td> <td>Edit</td> <td>gtk-edit</td> </tr> <tr> <td>yad-execute</td> <td>Execute</td> <td>system-run</td> </tr> <tr> <td>yad-no</td> <td>No</td> <td>gtk-no</td> </tr> <tr> <td>yad-ok</td> <td>OK</td> <td>gtk-ok</td> </tr> <tr> <td>yad-open</td> <td>Open</td> <td>document-open</td> </tr> <tr> <td>yad-print</td> <td>Print</td> <td>document-print</td> </tr> <tr> <td>yad-quit</td> <td>Quit</td> <td>application-exit</td> </tr> <tr> <td>yad-refresh</td> <td>Refresh</td> <td>view-refresh</td> </tr> <tr> <td>yad-remove</td> <td>Remove</td> <td>list-remove</td> </tr> <tr> <td>yad-save</td> <td>Save</td> <td>document-save</td> </tr> <tr> <td>yad-search</td> <td>Search</td> <td>system-search</td> </tr> <tr> <td>yad-settings</td> <td>Settings</td> <td>gtk-preferences</td> </tr> <tr> <td>yad-yes</td> <td>Yes</td> <td>gtk-yes</td> </tr> </table>  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>YAD_OPTIONS</b></dt> 
<dd>This variable can holds some default options for <i>yad</i>. All options in this variable may be redefined from command line.</dd> 
<dt><b>YAD_PID</b></dt> 
<dd>This variable sets to the value of current dialog's pid and accessible in all dialog children.</dd> 
<dt><b>YAD_XID</b></dt> 
<dd>This variable sets to the value of current dialog's X Window ID and accessible in all dialog children. This variable is not set in print and notification dialogs, and in a dialogs which acts as a notebook or paned children.  </dd>
</dl> <h2>USER DEFINED SIGNALS</h2>
<dl> 
<dt><b>SIGUSR1</b></dt> 
<dd>Close dialog with 0 exit code.</dd> 
<dt><b>SIGUSR2</b></dt> 
<dd>Close dialog with 1 exit code.  </dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>The user has pressed <i>OK</i> button</dd> 
<dt><b>1</b></dt> 
<dd>The user has pressed <i>Cancel</i> button</dd> 
<dt><b>70</b></dt> 
<dd>The dialog has been closed because the timeout has been reached.</dd> 
<dt><b>252</b></dt> 
<dd>The dialog has been closed by pressing <i>Esc</i> or used the window functions to close the dialog</dd> 
<dt>Exit codes for user-specified buttons must be specified in command line. Even exit code mean to print result, odd just return exit code.</dt> 

</dl> <h2>WIDGETS NAMES</h2>
<dl> 
<dt>The look and feel of yad's dialogs can be customized through gtkrc file. Here is the names of yad's widgets:</dt> 
<dd>  <table> <tr> </tr> <tr style="border-bottom-style: solid;"> <td>Widget name</td> <td>Widget type</td> <td>Description</td> </tr> <tr> <td>yad-dialog-window</td> <td>GtkDialog</td> <td>Dialog window</td> </tr> <tr> <td>yad-dialog-image</td> <td>GtkImage</td> <td>Dialog image</td> </tr> <tr> <td>yad-dialog-label</td> <td>GtkLabel</td> <td>Dialog text</td> </tr> <tr> <td>yad-app-widget</td> <td>GtkAppChooserWidget</td> <td>Application selection widget</td> </tr> <tr> <td>yad-calendar-widget</td> <td>GtkCalendar</td> <td>Calendar widget</td> </tr> <tr> <td>yad-color-widget</td> <td>GtkColorChooser</td> <td>Color selection widget</td> </tr> <tr> <td>yad-color-palette</td> <td>GtkTreeView</td> <td>Predefined colors list</td> </tr> <tr> <td>yad-entry-label</td> <td>GtkLabel</td> <td>Entry label</td> </tr> <tr> <td>yad-entry-widget</td> <td>GtkEntry</td> <td>Entry widget</td> </tr> <tr> <td>yad-entry-spin</td> <td>GtkSpinButton</td> <td>Entry widget for numeric values</td> </tr> <tr> <td>yad-entry-combo</td> <td>GtkComboBox</td> <td>Entry widget with combo</td> </tr> <tr> <td>yad-entry-edit-combo</td> <td>GtkComboBoxEntry</td> <td>Entry widget with editable combo</td> </tr> <tr> <td>yad-file-widget</td> <td>GtkFileChooser</td> <td>File selection widget</td> </tr> <tr> <td>yad-font-widget</td> <td>GtkFontChooser</td> <td>Font selection widget</td> </tr> <tr> <td>yad-form-flabel</td> <td>GtkLabel</td> <td>Field label in form</td> </tr> <tr> <td>yad-form-button</td> <td>GtkButton</td> <td>Button field in form</td> </tr> <tr> <td>yad-form-entry</td> <td>GtkEntrfy</td> <td>Entry field in form</td> </tr> <tr> <td>yad-form-spin</td> <td>GtkSpinButton</td> <td>Numeric entry field in form</td> </tr> <tr> <td>yad-form-check</td> <td>GtkCheckButton</td> <td>Checkbox field in form</td> </tr> <tr> <td>yad-form-combo</td> <td>GtkComboBox</td> <td>Combo field in form</td> </tr> <tr> <td>yad-form-edit-combo</td> <td>GtkComboBoxEntry</td> <td>Editable combo field in form</td> </tr> <tr> <td>yad-form-link</td> <td>GtkLinkButton</td> <td>Link field in form</td> </tr> <tr> <td>yad-form-file</td> <td>GtkFileChooserButton</td> <td>File or directory field in form</td> </tr> <tr> <td>yad-form-font</td> <td>GtkFontChooserButton</td> <td>Font field in form</td> </tr> <tr> <td>yad-form-app</td> <td>GtkAppChooserButton</td> <td>Application field in form</td> </tr> <tr> <td>yad-form-color</td> <td>GtkColorChooserButton</td> <td>Color field in form</td> </tr> <tr> <td>yad-form-label</td> <td>GtkLabel</td> <td>Label field in form</td> </tr> <tr> <td>yad-form-scale</td> <td>GtkScale</td> <td>Scale widget in form</td> </tr> <tr> <td>yad-form-separator</td> <td>GtkSeparator</td> <td>Separator in form</td> </tr> <tr> <td>yad-form-text</td> <td>GtkTextView</td> <td>Multiline text field in form</td> </tr> <tr> <td>yad-icons-full</td> <td>GtkIconView</td> <td>Icons widget for normal mode</td> </tr> <tr> <td>yad-icons-compact</td> <td>GtkTreeView</td> <td>Icons widget for compact mode</td> </tr> <tr> <td>yad-list-widget</td> <td>GtkTreeView</td> <td>List widget</td> </tr> <tr> <td>yad-notebook-widget</td> <td>GtkNotebook</td> <td>Notebook widget</td> </tr> <tr> <td>yad-paned-widget</td> <td>GtkPaned</td> <td>Horizontal or vertical pane widget</td> </tr> <tr> <td>yad-progress-widget</td> <td>GtkProgressBar</td> <td>Progressbar widget</td> </tr> <tr> <td>yad-scale-widget</td> <td>GtkScale</td> <td>Scale widget</td> </tr> <tr> <td>yad-text-widget</td> <td>GtkTextView</td> <td>Text info widget</td> </tr> <tr> <td>yad-timeout-indicator</td> <td>GtkProgreeBar</td> <td>Timeout indicator</td> </tr> </table>  </dd>
</dl> <h2>SETTINGS</h2>
<p>YAD keeps settings in gsettings database. Use <i>gsettings list-keys yad.settings</i> to get list of available settings. Settings values can be obtained by <i>gsettings get yad.settings &lt;key&gt;</i> and changed by <i>gsettings set yad.settings &lt;key&gt; &lt;new-value&gt;</i></p>
 <h2>EXAMPLES</h2>
<p>Display a file selector with the title <i>Select a file to</i> <i>remove</i>. The file selected is returned on standard output.</p>
<dl> 
 
<dd>yad --title=&quot;Select a file to remove&quot; --file-selection</dd>
</dl>
<p>Display a text entry dialog with the title <i>Select Host</i> and the text <i>Select the host you would like to flood-ping</i>. The entered text is returned on standard output.</p>
<dl> 
 
<dd>yad --title &quot;Select Host&quot; --entry --text &quot;Select the host you would like to flood-ping&quot;</dd>
</dl>
<p>Display a dialog, asking <i>Microsoft Windows has been found! Would</i> <i>you like to remove it?</i>. The return code will be 0 (true in shell) if <i>YES</i> is selected, and 1 (false) if <i>NO</i> is selected.</p>
<dl> 
 
<dd>yad --image &quot;dialog-question&quot; --title &quot;Alert&quot; --button=gtk-yes:0 --button=gtk-no:1 --text &quot;Microsoft Windows has been found! Would you like to remove it?&quot;</dd>
</dl>
<p>Show the search results in a list dialog with the title <i>Search Results</i> and the text <i>Finding all header files...</i>.</p>
<dl> 
 
<dd>find . -name '*.h' | yad --list --title &quot;Search Results&quot; --text &quot;Finding all header files..&quot; --column &quot;Files&quot;</dd>
</dl>
<p>Show an icon in the notification area</p>
<dl> 
 
<dd>yad --notification --image=update.png --text &quot;System update necessary!&quot; --command &quot;xterm -e apt-get upgrade&quot;</dd>
</dl>
<p>Display a weekly shopping list in a check list dialog with <i>Apples</i> and <i>Oranges</i> pre selected</p>
<dl> 
 
<dd>yad --list --checklist --column &quot;Buy&quot; --column &quot;Item&quot; TRUE Apples TRUE Oranges FALSE Pears FALSE Toothpaste</dd>
</dl>
<p>Display a progress dialog while searching for all the postscript files in your home directory</p>
<dl> 
 
<dd>find $HOME -name '*.ps' | yad --progress --pulsate</dd>
</dl>
<p>Display a box with all of the installed desktop applications</p>
<dl> 
 
<dd>yad --icons --read-dir=/usr/share/applications</dd>
</dl>
<p>Display list in tree mode</p>
<dl> 
 
<dd>yad --list --tree --column &quot;Items&quot; f Fruits 1:f Apple 2:f Lemon v Vegetables 3:v Popato 4:v Onion  </dd>
</dl> <h2>DEVELOPMENT</h2>
<p>There are some developers features providing with YAD.</p>
<dl> 
<dt><i>YAD icon browser</i> is a graphical tool for discover icons in current or user-specified GTK+ icon theme. Launch it as</dt> 

<dd>yad-icon-browser [theme]</dd></dl>
<p>When using autoconf you may use special m4 macro <i>AM_PATH_YAD</i> for looking for yad and check it version. Usage of this macro is</p>
<dl> 
 
<dd>AM_PATH_YAD([MINIMUM-VERSION],\ [ACTION-IF-FOUND],\ [ACTION-IF-NOT-FOUND])</dd>
</dl> <h2>AUTHORS</h2>
<p><b>Yad</b> was written by Victor Ananjevsky &lt;ananasik@gmail.com&gt;. Yad icon created by Bogdan Lisovich.</p>
 <h2>SEE ALSO</h2>
<p><b>gdialog</b>(1), <b><a href="/docs/linux/man/1-dialog/">dialog</a></b>(1), <b><a href="/docs/linux/man/1-zenity/">zenity</a></b>(1)</p>

---

title: "dialog(1)"
name: "dialog"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dialog/"
description: "dialog – display dialog boxes from shell scripts"
---

<p>dialog – display dialog boxes from shell scripts</p> <h2>SYNOPSIS</h2>
<pre><code>dialog --clear
dialog --create-rc file
dialog --print-maxsize
dialog common-options box-options</code></pre><h2>DESCRIPTION</h2>
<p><b>Dialog</b> is a program that will let you present a variety of questions or display messages using dialog boxes from a shell script. These types of dialog boxes are implemented (though not all are necessarily compiled into <b>dialog</b>):</p> <p><b>buildlist</b>, <b>calendar</b>, <b>checklist</b>, <b>dselect</b>, <b>editbox</b>, <b>form</b>, <b>fselect</b>, <b>gauge</b>, <b>infobox</b>, <b>inputbox</b>, <b>inputmenu</b>, <b>menu</b>, <b>mixedform</b>, <b>mixedgauge</b>, <b>msgbox</b> (message), <b>passwordbox</b>, <b>passwordform</b>, <b>pause</b>, <b>prgbox</b>, <b>programbox</b>, <b>progressbox</b>, <b>radiolist</b>, <b>rangebox</b>, <b>tailbox</b>, <b>tailboxbg</b>, <b>textbox</b>, <b>timebox</b>, <b>treeview</b>, and <b>yesno</b> (yes/no).</p> <p>You can put more than one dialog box into a script:</p>
<ul> <li>Use the &quot;<b>--and-widget</b>&quot; token to force <b>dialog</b> to proceed to the next dialog unless you have pressed ESC to cancel, or</li> <li>Simply add the tokens for the next dialog box, making a chain. Dialog stops chaining when the return code from a dialog is nonzero, e.g., Cancel or No (see DIAGNOSTICS).</li>
</ul>
<p>Some widgets, e.g., checklist, will write text to <b>dialog</b>'s output. Normally that is the standard error, but there are options for changing this: “<b>--output-fd</b>”, “<b>--stderr</b>” and “<b>--stdout</b>”. No text is written if the Cancel button (or ESC) is pressed; <b>dialog</b> exits immediately in that case.</p> <h2>OPTIONS</h2>
<p>All options begin with “<b>--</b>” (two ASCII hyphens, for the benefit of those using systems with deranged locale support).</p>
<p>A “<b>--</b>” by itself is used as an escape, i.e., the next token on the command-line is not treated as an option. This is different from <b><a href="/docs/linux/man/1-getopt/">getopt</a></b>(1), which uses that token to treat the remaining tokens as <i>parameters</i> rather than <i>options</i>.</p> <p><b>dialog --title -- --Not an option</b> <br/> <b>dialog --title This -- --title is not an option</b></p> <p><b>Dialog</b> uses no <i>parameters</i>, and uses its own <i>options</i> parser.</p>
<p>When a common (e.g., non-widget) option is repeated, the last found is the one that is used. Boolean options are handled specially so they can be cancelled, by adding (or omitting) a “no” modifier after the leading “<b>--</b>”. For instance, <b>--no-shadow</b> is documented here, but <b>--shadow</b> also is accepted.</p>
<p>The “<b>--args</b>” option tells <b>dialog</b> to list the command-line parameters to the standard error. This is useful when debugging complex scripts using the “<b>--</b>” and “<b>--file</b>”, since the command-line may be rewritten as these are expanded.</p>
<p>The “<b>--file</b>” option tells <b>dialog</b> to read parameters from the file named as its value.</p>
<p><b>dialog --file <i>parameterfile</i></b></p>
<p>Blanks not within double-quotes are discarded (use backslashes to quote single characters). The result is inserted into the command-line, replacing “<b>--file</b>” and its option value. Interpretation of the command-line resumes from that point. If <i>parameterfile</i> begins with “&amp;”, <b>dialog</b> interprets the following text as a file descriptor number rather than a filename.</p>
<p>Most widgets accept <i>height</i> and <i>width</i> parameters, which can be used to automatically size the widget to accommodate multi-line message <i>prompt</i> values:</p>
<ul> <li>If the parameter is negative, <b>dialog</b> uses the screen's size.</li> <li>If the parameter is zero, <b>dialog</b> uses minimum size for the widget to display the <i>prompt</i> and data.</li> <li>Otherwise, <b>dialog</b> uses the given size for the widget.</li>
</ul> <h3><b>Common Options</b></h3>
<p>Most of the common options are reset before processing each widget.</p>
<dl> 
<dt><b>--ascii-lines</b></dt> 
<dd>Rather than draw graphics lines around boxes, draw ASCII “+” and “-” in the same place. See also “<b>--no-lines</b>”.</dd> 
<dt><b>--aspect </b><i>ratio</i></dt> 
<dd>This gives you some control over the box dimensions when using auto sizing (specifying 0 for height and width). It represents width / height. The default is 9, which means 9 characters wide to every 1 line high.</dd> 
<dt><b>--backtitle </b><i>backtitle</i></dt> 
<dd>Specifies a <i>backtitle</i> string to be displayed on the backdrop, at the top of the screen.</dd> 
<dt><b>--begin </b><i>y x</i></dt> 
<dd>Specify the position of the upper left corner of a dialog box on the screen.</dd> 
<dt><b>--cancel-label </b><i>string</i></dt> 
<dd>Override the label used for “Cancel” buttons.</dd> 
<dt><b>--clear</b></dt> 
<dd>Clears the widget screen, keeping only the screen_color background. Use this when you combine widgets with “<b>--and-widget</b>” to erase the contents of a previous widget on the screen, so it won't be seen under the contents of a following widget. Understand this as the complement of “<b>--keep-window</b>”. To compare the effects, use these:</dd> 
 
<dd>All three widgets visible, staircase effect, ordered 1,2,3:</dd>
</dl> 
<pre>dialog \
                               --begin 2 2 --yesno &quot;&quot; 0 0 \
    --and-widget               --begin 4 4 --yesno &quot;&quot; 0 0 \
    --and-widget               --begin 6 6 --yesno &quot;&quot; 0 0</pre> <dl> 
 
<dd>Only the last widget is left visible:</dd>
</dl> 
<pre>dialog \
                 --clear       --begin 2 2 --yesno &quot;&quot; 0 0 \
    --and-widget --clear       --begin 4 4 --yesno &quot;&quot; 0 0 \
    --and-widget               --begin 6 6 --yesno &quot;&quot; 0 0</pre> <dl> 
 
<dd>All three widgets visible, staircase effect, ordered 3,2,1:</dd>
</dl> 
<pre>dialog \
                 --keep-window --begin 2 2 --yesno &quot;&quot; 0 0 \
    --and-widget --keep-window --begin 4 4 --yesno &quot;&quot; 0 0 \
    --and-widget               --begin 6 6 --yesno &quot;&quot; 0 0</pre> <dl> 
 
<dd>First and third widget visible, staircase effect, ordered 3,1:</dd>
</dl> 
<pre>dialog \
                 --keep-window --begin 2 2 --yesno &quot;&quot; 0 0 \
    --and-widget --clear       --begin 4 4 --yesno &quot;&quot; 0 0 \
    --and-widget               --begin 6 6 --yesno &quot;&quot; 0 0</pre> <dl> 
 
<dd>Note, if you want to restore original console colors and send your cursor home after the dialog program has exited, use the <b><a href="/docs/linux/man/1-clear/">clear</a></b>(1) command. Conversely, if you want to clear the screen and send your cursor to the lower left after the <b>dialog</b> program has exited, use the <b>--erase-on-exit</b> option.</dd> 
<dt><b>--color-mode </b><i>code</i></dt> 
<dd>Extend the <b>--colors</b> option to the content of programbox, tailbox and textbox. Use code “2” for this feature.</dd> 
<dt><b>--colors</b></dt> 
<dd>Interpret embedded “\Z” sequences in the dialog text by the following character, which tells <b>dialog</b> to set colors or video attributes:</dd>
</dl> <ul> <li>0 through 7 are the ANSI color numbers used in curses: black, red, green, yellow, blue, magenta, cyan and white respectively.</li> <li>Bold is set by 'b', reset by 'B'.</li> <li>Reverse is set by 'r', reset by 'R'.</li> <li>Underline is set by 'u', reset by 'U'.</li> <li>The settings are cumulative, e.g., “\Zb\Z1” makes the following text bold (perhaps bright) red.</li> <li>Restore normal settings with “\Zn”.</li>
</ul> <dl> 
<dt><b>--column-separator </b><i>string</i></dt> 
<dd>Tell <b>dialog</b> to split data for radio/checkboxes and menus on the occurrences of the given string, and to align the split data into columns.</dd> 
<dt><b>--cr-wrap</b></dt> 
<dd>Interpret embedded newlines in the dialog text as a newline on the screen. Otherwise, <b>dialog</b> will only wrap lines where needed to fit inside the text box.</dd> 
 
<dd>Even though you can control line breaks with this, <b>Dialog</b> will still wrap any lines that are too long for the width of the box. Without cr-wrap, the layout of your text may be formatted to look nice in the source code of your script without affecting the way it will look in the dialog.</dd> 
 
<dd>The <i>cr-wrap</i> feature is implemented subject to these conditions:</dd>
</dl> <ul> <li>the string contains “\n” and the <b>--no-nl-expand</b> option is not used, or</li> <li>the <b>--trim</b> option is used.</li>
</ul> <dl> 
 
<dd>For more information, see <b>Whitespace Options</b>.</dd> 
<dt><b>--create-rc </b><i>file</i></dt> 
<dd>When <b>dialog</b> supports run-time configuration, this can be used to dump a sample configuration file to the file specified by <i>file</i>.</dd> 
<dt><b>--cursor-off-label</b></dt> 
<dd>Place the terminal cursor at the end of a button instead of on the first character of the button label. This is useful to reduce visual confusion when the cursor coloration interacts poorly with the button-label text colors.</dd> 
<dt><b>--date-format </b><i>format</i></dt> 
<dd>If the host provides <b>strftime</b>, this option allows you to specify the format of the date printed for the <b>--calendar</b> widget. The time of day (hour, minute, second) are the current local time.</dd> 
<dt><b>--defaultno</b></dt> 
<dd>Make the default value of the <b>yes/no</b> box a <b>No</b>. Likewise, treat the default button of widgets that provide “OK” and “Cancel” as a <i>Cancel</i>. If “<b>--no-cancel</b>” or “<b>--visit-items</b>” are given those options overrides this, making the default button always “Yes” (internally the same as “OK”).</dd> 
<dt><b>--default-button </b><i>string</i></dt> 
<dd>Set the default (preselected) button in a widget. By preselecting a button, a script makes it possible for the user to simply press <i>Enter</i> to proceed through a dialog with minimum interaction.</dd> 
 
<dd>The option's value is the name of the button: <i>ok</i>, <i>yes</i>, <i>cancel</i>, <i>no</i>, <i>help</i> or <i>extra</i>.</dd> 
 
<dd>Normally the first button in each widget is the default. The first button shown is determined by the widget together with the “<b>--no-ok</b>” and “<b>--no-cancel</b>” options. If this option is not given, there is no default button assigned.</dd> 
<dt><b>--default-item </b><i>string</i></dt> 
<dd>Set the default item in a checklist, form or menu box. Normally the first item in the box is the default.</dd> 
<dt><b>--erase-on-exit</b></dt> 
<dd>When <b>dialog</b> exits, remove the dialog widget, erasing the entire screen to its native background color, and place the terminal cursor at the lower left corner.</dd> 
<dt><b>--exit-label </b><i>string</i></dt> 
<dd>Override the label used for “EXIT” buttons.</dd> 
<dt><b>--extra-button</b></dt> 
<dd>Show an extra button, between “OK” and “Cancel” buttons.</dd> 
 
<dd>The extra button appears between “Yes” and “No” for the <i>yesno</i> widget.</dd> 
<dt><b>--extra-label </b><i>string</i></dt> 
<dd>Override the label used for “Extra” buttons. Note: for inputmenu widgets, this defaults to “Rename”.</dd> 
<dt><b>--help</b></dt> 
<dd>Prints the help message to the standard output and exits. The help message is also printed if no options are given, or if an unrecognized option is given.</dd> 
<dt><b>--help-button</b></dt> 
<dd>Show a help-button after “OK” and “Cancel” buttons in boxes which have a list of tagged items (i.e., checklist, radiolist, menu, and treeview boxes).</dd> 
 
<dd>The help-button appears after “Yes” and “No” for the <i>yesno</i> widget.</dd> 
 
<dd>On exit, the return status indicates that the Help button was pressed. <b>Dialog</b> also writes a message to its output after the token “HELP”:</dd>
</dl> <ul> <li>If &quot;<b>--item-help</b>&quot; is also given, the item-help text is written.</li> <li>Otherwise, the item's tag (the first field) is written.</li>
</ul> <dl> 
 
<dd>You can use the <b>--help-tags</b> option and/or set the DIALOG_ITEM_HELP environment variable to modify these messages and exit-status.</dd> 
 
<dd>This option can be applied to other widgets, which have an “OK” button, whether or not the “Cancel” button is used. The return status and output are not treated specially for the other widgets; the help-button is just an extra button.</dd> 
<dt><b>--help-label </b><i>string</i></dt> 
<dd>Override the label used for “Help” buttons.</dd> 
<dt><b>--help-status</b></dt> 
<dd>If the help-button is selected, writes the checklist, radiolist or form information after the item-help “HELP” information. This can be used to reconstruct the state of a checklist after processing the help request.</dd> 
<dt><b>--help-tags</b></dt> 
<dd>Modify the messages written on exit for <b>--help-button</b> by making them always just the item's tag. This does not affect the exit status code.</dd> 
<dt><b>--hfile </b><i>filename</i></dt> 
<dd>Display the given file using a textbox when the user presses F1.</dd> 
<dt><b>--hline </b><i>string</i></dt> 
<dd>Display the given string centered at the bottom of the widget.</dd> 
 
<dd>Scrollable windows have an indicator near the left side of the widget, and a corresponding space is reserved on the right side. This limits the amount of text which can be displayed to 9 columns less than the window width. If insufficient space is available, no text is shown.</dd> 
<dt><b>--ignore</b></dt> 
<dd>Ignore options that <b>dialog</b> does not recognize. Some well-known ones such as “<b>--icon</b>” are ignored anyway, but this is a better choice for compatibility with other implementations.</dd> 
<dt><b>--input-fd </b><i>fd</i></dt> 
<dd>Read keyboard input from the given file descriptor. Most <b>dialog</b> scripts read from the standard input, but the gauge widget reads a pipe (which is always standard input). Some configurations do not work properly when <b>dialog</b> tries to reopen the terminal. Use this option (with appropriate juggling of file-descriptors) if your script must work in that type of environment.</dd> 
<dt><b>--insecure</b></dt> 
<dd>Makes the password widget friendlier but less secure, by echoing asterisks for each character.</dd> 
<dt><b>--iso-week</b></dt> 
<dd>Set the starting point for the week-number shown in the “<b>--calendar</b>” option according to ISO-8601, which starts numbering with the first week which includes a Thursday in January.</dd> 
<dt><b>--item-help</b></dt> 
<dd>Interpret the tags data for checklist, radiolist and menu boxes adding a column which is displayed in the bottom line of the screen, for the currently selected item.</dd> 
<dt><b>--keep-tite</b></dt> 
<dd>When built with <b>ncurses</b>, <b>dialog</b> normally checks to see if it is running in an <b>xterm</b>, and in that case tries to suppress the initialization strings that would make it switch to the alternate screen. Switching between the normal and alternate screens is visually distracting in a script which runs <b>dialog</b> several times. Use this option to allow <b>dialog</b> to use those initialization strings.</dd> 
<dt><b>--keep-window</b></dt> 
<dd>Normally when <b>dialog</b> performs several <b>tailboxbg</b> widgets connected by “<b>--and-widget</b>”, it clears the old widget from the screen by painting over it. Use this option to suppress that repainting.</dd> 
 
<dd>At exit, <b>dialog</b> repaints all of the widgets which have been marked with “<b>--keep-window</b>”, even if they are not <b>tailboxbg</b> widgets. That causes them to be repainted in reverse order. See the discussion of the “<b>--clear</b>” option for examples.</dd> 
<dt><b>--last-key</b></dt> 
<dd>At exit, report the last key which the user entered. This is the curses key code rather than a symbol or literal character, and is only reported for keys which are bound to an action. It can be used by scripts to distinguish between two keys which are bound to the same action.</dd> 
<dt><b>--max-input </b><i>size</i></dt> 
<dd>Limit input strings to the given size. If not specified, the limit is 2048.</dd> 
<dt><b>--no-cancel</b></dt> 
<dd>Suppress the “Cancel” button in checklist, inputbox and menu box modes. A script can still test if the user pressed the ESC key to cancel to quit.</dd> 
<dt><b>--no-collapse</b></dt> 
<dd>Normally <b>dialog</b> converts tabs to spaces and reduces multiple spaces to a single space for text which is displayed in a message boxes, etc. Use this option to disable that feature. Note that <b>dialog</b> will still wrap text, subject to the “<b>--cr-wrap</b>” and “<b>--trim</b>” options.</dd> 
 
<dd>The <i>no-collapse</i> feature is implemented subject to these conditions:</dd>
</dl> <ul> <li>the string contains “\n” and the <b>--no-nl-expand</b> option is not used, or</li> <li>the <b>--trim</b> option is not used.</li>
</ul> <dl> 
 
<dd>For more information, see <b>Whitespace Options</b>.</dd> 
<dt><b>--no-hot-list</b></dt> 
<dd>Tells <b>dialog</b> to suppress the hotkey feature for lists, e.g., the checkbox, menus.</dd> 
 
<dd>Normally, the first uppercase character of a list entry will be highlighted, and typing that character will move the focus to that entry. This option suppresses both the highlighting and the movement.</dd> 
 
<dd>Hotkeys for buttons (“OK” , “Cancel”, etc.) are unaffected.</dd> 
<dt><b>--no-items</b></dt> 
<dd>Some widgets (checklist, inputmenu, radiolist, menu) display a list with two columns (a “tag” and “item”, i.e., “description”). This option tells <b>dialog</b> to read shorter rows, omitting the “item” part of the list. This is occasionally useful, e.g., if the tags provide enough information.</dd> 
 
<dd>See also <b>--no-tags</b>. If both options are given, this one is ignored.</dd> 
<dt><b>--no-kill</b></dt> 
<dd>Tells <b>dialog</b> to put the <b>tailboxbg</b> box in the background, printing its process id to <b>dialog</b>'s output. SIGHUP is disabled for the background process.</dd> 
<dt><b>--no-label </b><i>string</i></dt> 
<dd>Override the label used for “No” buttons.</dd> 
<dt><b>--no-lines</b></dt> 
<dd>Rather than draw lines around boxes, draw spaces in the same place. See also “<b>--ascii-lines</b>”.</dd> 
<dt><b>--no-mouse</b></dt> 
<dd>Do not enable the mouse.</dd> 
<dt><b>--no-nl-expand</b></dt> 
<dd>Do not convert “\n” substrings of the message/prompt text into literal newlines.</dd> 
 
<dd>The <i>no-nl-expand</i> feature is used only if the string contains “\n” so that there is something to convert.</dd> 
 
<dd>For more information, see <b>Whitespace Options</b>.</dd> 
<dt><b>--no-ok</b></dt> 
<dd>Suppress the “OK” button, so that it is not displayed. A script can still test if the user pressed the “Enter” key to accept the data:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The “Enter” key is always handled as the “OK” button when the <b>--no-ok</b> option is used. That is, by default it is bound to the <i>LEAVE</i> virtual key.</dd>
<dd>When <b>--no-ok</b> is not used, you can use the <i>Tab</i> key to move the cursor through the fields and buttons on the widget. In that case, the “Enter” key activates the current button if the cursor is positioned on a button.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>To provide for the case where you want to activate a button when using <b>--no-ok</b>, there is another virtual key <i>LEAVE</i>, which activates the current button. By default, <b>^D</b> (EOF) is bound to that key.</dd>
</dl> <dl> 
<dt><b>--no-shadow</b></dt> 
<dd>Suppress shadows that would be drawn to the right and bottom of each dialog box.</dd> 
<dt><b>--no-tags</b></dt> 
<dd>Some widgets (checklist, inputmenu, radiolist, menu) display a list with two columns (a “tag” and “description”). The tag is useful for scripting, but may not help the user. The <b>--no-tags</b> option (from Xdialog) may be used to suppress the column of tags from the display. Unlike the <b>--no-items</b> option, this does not affect the data which is read from the script.</dd> 
 
<dd>Xdialog does not display the tag column for the analogous buildlist and treeview widgets; <b>dialog</b> does the same.</dd> 
 
<dd>Normally <b>dialog</b> allows you to quickly move to entries on the displayed list, by matching a single character to the first character of the tag. When the <b>--no-tags</b> option is given, <b>dialog</b> matches against the first character of the description. In either case, the matchable character is highlighted.</dd> 
<dt><b>--ok-label </b><i>string</i></dt> 
<dd>Override the label used for “OK” buttons.</dd> 
<dt><b>--output-fd </b><i>fd</i></dt> 
<dd>Direct output to the given file descriptor. Most <b>dialog</b> scripts write to the standard error, but error messages may also be written there, depending on your script.</dd> 
<dt><b>--separator </b><i>string</i></dt> 
 
<dt><b>--output-separator </b><i>string</i></dt> 
<dd>Specify a string that will separate the output on <b>dialog</b>'s output from checklists, rather than a newline (for <b>--separate-output</b>) or a space. This applies to other widgets such as forms and editboxes which normally use a newline.</dd> 
<dt><b>--print-maxsize</b></dt> 
<dd>Print the maximum size of dialog boxes, i.e., the screen size, to <b>dialog</b>'s output. This may be used alone, without other options.</dd> 
<dt><b>--print-size</b></dt> 
<dd>Prints the size of each dialog box to <b>dialog</b>'s output when the box is initialized.</dd> 
<dt><b>--print-text-only </b><i>string [ height [ width ] ]</i></dt> 
<dd>Prints the string as it would be wrapped in a message box to <b>dialog</b>'s output.</dd> 
 
<dd>Because the optional <i>height</i> and <i>width</i> default to zero, if they are omitted, <b>dialog</b> autosizes according to the screen dimensions.</dd> 
<dt><b>--print-text-size </b><i>string [ height [ width ] ]</i></dt> 
<dd>Prints the size of the string as it would be wrapped in a message box, to <b>dialog</b>'s output, as</dd>
</dl> 
<pre>height width</pre> <dl> 
 
<dd>Because the optional <i>height</i> and <i>width</i> parameters default to zero, if they are omitted, <b>dialog</b> autosizes according to the screen dimensions.</dd> 
<dt><b>--print-version</b></dt> 
<dd>Prints <b>dialog</b>'s version to <b>dialog</b>'s output. This may be used alone, without other options. It does not cause <b>dialog</b> to exit by itself.</dd> 
<dt><b>--quoted</b></dt> 
<dd>Normally <b>dialog</b> quotes the strings returned by checklist's as well as the item-help text. Use this option to quote all string results as needed (i.e., if the string contains whitespace or a single or double-quote character).</dd> 
<dt><b>--reorder</b></dt> 
<dd>By default, the buildlist widget uses the same order for the output (right) list as for the input (left). Use this option to tell <b>dialog</b> to use the order in which a user adds selections to the output list.</dd> 
<dt><b>--scrollbar</b></dt> 
<dd>For widgets holding a scrollable set of data, draw a scrollbar on its right-margin. This does not respond to the mouse.</dd> 
<dt><b>--separate-output</b></dt> 
<dd>For certain widgets (buildlist, checklist, treeview), output result one line at a time, with no quoting. This facilitates parsing by another program.</dd> 
<dt><b>--separate-widget </b><i>string</i></dt> 
<dd>Specify a string that will separate the output on <b>dialog</b>'s output from each widget. This is used to simplify parsing the result of a dialog with several widgets. If this option is not given, the default separator string is a tab character.</dd> 
<dt><b>--single-quoted</b></dt> 
<dd>Use single-quoting as needed (and no quotes if unneeded) for the output of checklist's as well as the item-help text.</dd> 
 
<dd>If this option is not set, <b>dialog</b> may use double quotes around each item. In either case, <b>dialog</b> adds backslashes to make the output useful in shell scripts.</dd> 
 
<dd>Single quotes would be needed if the string contains whitespace or a single or double-quote character.</dd> 
<dt><b>--size-err</b></dt> 
<dd>Check the resulting size of a dialog box before trying to use it, printing the resulting size if it is larger than the screen. (This option is obsolete, since all new-window calls are checked).</dd> 
<dt><b>--sleep </b><i>secs</i></dt> 
<dd>Sleep (delay) for the given number of seconds after processing a dialog box.</dd> 
<dt><b>--stderr</b></dt> 
<dd>Direct output to the standard error. This is the default, since curses normally writes screen updates to the standard output.</dd> 
<dt><b>--stdout</b></dt> 
<dd>Direct output to the standard output. This option is provided for compatibility with Xdialog, however using it in portable scripts is not recommended, since curses normally writes its screen updates to the standard output. If you use this option, <b>dialog</b> attempts to reopen the terminal so it can write to the display. Depending on the platform and your environment, that may fail.</dd> 
<dt><b>--tab-correct</b></dt> 
<dd>Convert each tab character to one or more spaces (for the <b>textbox</b> widget; otherwise to a single space). Otherwise, tabs are rendered according to the curses library's interpretation. The <b>--no-collapse</b> option disables tab expansion.</dd> 
<dt><b>--tab-len </b><i>n</i></dt> 
<dd>Specify the number of spaces that a tab character occupies if the “<b>--tab-correct</b>” option is given. The default is 8. This option is only effective for the <b>textbox</b> widget.</dd> 
<dt><b>--time-format </b><i>format</i></dt> 
<dd>If the host provides <b>strftime</b>, this option allows you to specify the format of the time printed for the <b>--timebox</b> widget. The day, month, year values in this case are for the current local time.</dd> 
<dt><b>--timeout </b><i>secs</i></dt> 
<dd>Timeout if no user response within the given number of seconds. A timeout of zero seconds is ignored.</dd> 
 
<dd>Normally a timeout causes an ESC character to be entered in the current widget, cancelling it. Other widgets may still be on the screen; these are not cancelled. Set the <b>DIALOG_TIMEOUT</b> environment variable to tell <b>dialog</b> to directly exit instead, i.e., cancelling all widgets on the screen.</dd> 
 
<dd>This option is ignored by the “<b>--pause</b>” widget. It is also overridden if the background “<b>--tailboxbg</b>” option is used to set up multiple concurrent widgets.</dd> 
<dt><b>--title </b><i>title</i></dt> 
<dd>Specifies a <i>title</i> string to be displayed at the top of the dialog box.</dd> 
<dt><b>--trace </b><i>filename</i></dt> 
<dd>logs the command-line parameters, keystrokes and other information to the given file. If <b>dialog</b> reads a configure file, it is logged as well. Piped input to the <i>gauge</i> widget is logged. Use control/T to log a picture of the current dialog window.</dd> 
 
<dd>The <b>dialog</b> program handles some command-line parameters specially, and removes them from the parameter list as they are processed. For example, if the first option is <b>--trace</b>, then that is processed (and removed) before <b>dialog</b> initializes the display.</dd> 
<dt><b>--week-start </b><i>day</i></dt> 
<dd>sets the starting day for the week, used in the “<b>--calendar</b>” option. The <i>day</i> parameter can be</dd>
</dl> <ul> <li>a number (0 to 6, Sunday through Saturday using POSIX) or</li> <li>the special value “locale” (this works with systems using glibc, providing an extension to the <b>locale</b> command, the <b>first_weekday</b> value).</li> <li>a string matching one of the abbreviations for the day of the week shown in the <b>calendar</b> widget, e.g., “Mo” for “Monday”.</li>
</ul> <dl> 
<dt><b>--trim</b></dt> 
<dd>eliminate leading blanks, trim literal newlines and repeated blanks from message text.</dd> 
 
<dd>The <i>trim</i> feature is implemented subject to these conditions:</dd>
</dl> <ul> <li>the string does not contain “\n” or</li> <li>the <b>--no-nl-expand</b> option is used.</li>
</ul> <dl> 
 
<dd>For more information, see <b>Whitespace Options</b>.</dd> 
 
<dd>See also the “<b>--cr-wrap</b>” and “<b>--no-collapse</b>” options.</dd> 
<dt><b>--version</b></dt> 
<dd>Prints <b>dialog</b>'s version to the standard output, and exits. See also “<b>--print-version</b>”.</dd> 
<dt><b>--visit-items</b></dt> 
<dd>Modify the tab-traversal of checklist, radiolist, menubox and inputmenu to include the list of items as one of the states. This is useful as a visual aid, i.e., the cursor position helps some users.</dd> 
 
<dd>When this option is given, the cursor is initially placed on the list. Abbreviations (the first letter of the tag) apply to the list items. If you tab to the button row, abbreviations apply to the buttons.</dd> 
<dt><b>--yes-label </b><i>string</i></dt> 
<dd>Override the label used for “Yes” buttons.</dd>
</dl> <h3>Box Options</h3>
<p>All dialog boxes have at least three parameters:</p>
<dl> 
<dt><i>text</i></dt> 
<dd>the caption or contents of the box.</dd> 
<dt><i>height</i></dt> 
<dd>the height of the dialog box.</dd> 
<dt><i>width</i></dt> 
<dd>the width of the dialog box.</dd>
</dl>
<p>Other parameters depend on the box type.</p>
<dl> 
<dt><b>--buildlist </b><i>text height width list-height </i>[ <i>tag item status </i>] <i>...</i></dt> 
<dd>A <b>buildlist</b> dialog displays two lists, side-by-side. The list on the left shows unselected items. The list on the right shows selected items. As items are selected or unselected, they move between the lists.</dd> 
 
<dd>Use a carriage return or the “OK” button to accept the current value in the selected-window and exit. The results are written using the order displayed in the selected-window.</dd> 
 
<dd>The initial on/off state of each entry is specified by <i>status</i>.</dd> 
 
<dd>The dialog behaves like a <b>menu</b>, using the <b>--visit-items</b> to control whether the cursor is allowed to visit the lists directly.</dd>
</dl> <ul> <li>If <b>--visit-items</b> is not given, tab-traversal uses two states (OK/Cancel).</li> <li>If <b>--visit-items</b> is given, tab-traversal uses four states (Left/Right/OK/Cancel).</li>
</ul> <dl> 
 
<dd>Whether or not <b>--visit-items</b> is given, it is possible to move the highlight between the two lists using the default “^” (left-column) and “$” (right-column) keys.</dd> 
 
<dd>On exit, a list of the <i>tag</i> strings of those entries that are turned on will be printed on <b>dialog</b>'s output.</dd> 
 
<dd>If the &quot;<b>--separate-output</b>&quot; option is not given, the strings will be quoted as needed to make it simple for scripts to separate them. By default, this uses double-quotes, as needed. See the “<b>--single-quoted</b>” option, which modifies the quoting behavior.</dd> 
<dt><b>--calendar </b><i>text height width day month year</i></dt> 
<dd>A <b>calendar</b> box displays month, day and year in separately adjustable windows. If the values for day, month or year are missing or negative, the current date's corresponding values are used. You can increment or decrement any of those using the left-, up-, right-, and down-arrows. Use vi-style h, j, k and l for moving around the array of days in a month. Use tab or backtab to move between windows. If the year is given as zero, the current date is used as an initial value.</dd> 
 
<dd>On exit, the date is printed in the form day/month/year. The format can be overridden using the <b>--date-format</b> option.</dd> 
<dt><b>--checklist </b><i>text height width list-height </i>[ <i>tag item status </i>] <i>...</i></dt> 
<dd>A <b>checklist</b> box is similar to a <b>menu</b> box; there are multiple entries presented in the form of a menu. Another difference is that you can indicate which entry is currently selected, by setting its <i>status</i> to <i>on</i>. Instead of choosing one entry among the entries, each entry can be turned on or off by the user. The initial on/off state of each entry is specified by <i>status</i>.</dd> 
 
<dd>On exit, a list of the <i>tag</i> strings of those entries that are turned on will be printed on <b>dialog</b>'s output.</dd> 
 
<dd>If the “<b>--separate-output</b>” option is not given, the strings will be quoted as needed to make it simple for scripts to separate them. By default, this uses double-quotes (as needed). See the “<b>--single-quoted</b>” option, which modifies the quoting behavior.</dd> 
<dt><b>--dselect </b><i>filepath height width</i></dt> 
<dd>The directory-selection dialog displays a text-entry window in which you can type a directory, and above that a windows with directory names.</dd> 
 
<dd>Here <b>filepath</b> can be a filepath in which case the directory window will display the contents of the path and the text-entry window will contain the preselected directory.</dd> 
 
<dd>Use tab or arrow keys to move between the windows. Within the directory window, use the up/down arrow keys to scroll the current selection. Use the space-bar to copy the current selection into the text-entry window.</dd> 
 
<dd>Typing any printable characters switches focus to the text-entry window, entering that character as well as scrolling the directory window to the closest match.</dd> 
 
<dd>Use a carriage return or the “OK” button to accept the current value in the text-entry window and exit.</dd> 
 
<dd>On exit, the contents of the text-entry window are written to <b>dialog</b>'s output.</dd> 
<dt><b>--editbox </b><i>filepath height width</i></dt> 
<dd>The edit-box dialog displays a copy of the file. You may edit it using the <i>backspace</i>, <i>delete</i> and cursor keys to correct typing errors. It also recognizes pageup/pagedown. Unlike the <b>--inputbox</b>, you must tab to the “OK” or “Cancel” buttons to close the dialog. Pressing the “Enter” key within the box will split the corresponding line.</dd> 
 
<dd>On exit, the contents of the edit window are written to <b>dialog</b>'s output.</dd> 
<dt><b>--form </b><i>text height width formheight </i>[ <i>label y x item y x flen ilen </i>] <i>...</i></dt> 
<dd>  The <b>form</b> dialog displays a form consisting of labels and fields, which are positioned on a scrollable window by coordinates given in the script. The field length <i>flen</i> and input-length <i>ilen</i> tell how long the field can be. The former defines the length shown for a selected field, while the latter defines the permissible length of the data entered in the field.</dd>
</dl> <ul> <li>If <i>flen</i> is zero, the corresponding field cannot be altered. and the contents of the field determine the displayed-length.</li> <li>If <i>flen</i> is negative, the corresponding field cannot be altered, and the negated value of <i>flen</i> is used as the displayed-length.</li> <li>If <i>ilen</i> is zero, it is set to <i>flen</i>.</li>
</ul> <dl> 
 
<dd>Use up/down arrows (or control/N, control/P) to move between fields. Use tab to move between windows.</dd> 
 
<dd>On exit, the contents of the form-fields are written to <b>dialog</b>'s output, each field separated by a newline. The text used to fill non-editable fields (<i>flen</i> is zero or negative) is not written out.</dd> 
<dt><b>--fselect </b><i>filepath height width</i></dt> 
<dd>The <b>fselect</b> (file-selection) dialog displays a text-entry window in which you can type a filename (or directory), and above that two windows with directory names and filenames.</dd> 
 
<dd>Here <b>filepath</b> can be a filepath in which case the file and directory windows will display the contents of the path and the text-entry window will contain the preselected filename.</dd> 
 
<dd>Use tab or arrow keys to move between the windows. Within the directory or filename windows, use the up/down arrow keys to scroll the current selection. Use the space-bar to copy the current selection into the text-entry window.</dd> 
 
<dd>Typing any printable characters switches focus to the text-entry window, entering that character as well as scrolling the directory and filename windows to the closest match.</dd> 
 
<dd>Typing the space character forces <b>dialog</b> to complete the current name (up to the point where there may be a match against more than one entry).</dd> 
 
<dd>Use a carriage return or the “OK” button to accept the current value in the text-entry window and exit.</dd> 
 
<dd>On exit, the contents of the text-entry window are written to <b>dialog</b>'s output.</dd> 
<dt><b>--gauge </b><i>text height width [percent]</i></dt> 
<dd>A <b>gauge</b> box displays a meter along the bottom of the box. The meter indicates the percentage. New percentages are read from standard input, one integer per line. The meter is updated to reflect each new percentage. If the standard input reads the string “XXX”, then the first line following is taken as an integer percentage, then subsequent lines up to another “XXX” are used for a new prompt. The gauge exits when EOF is reached on the standard input.</dd> 
 
<dd>The <i>percent</i> value denotes the initial percentage shown in the meter. If not specified, it is zero.</dd> 
 
<dd>On exit, no text is written to <b>dialog</b>'s output. The widget accepts no input, so the exit status is always OK.</dd> 
<dt><b>--infobox </b><i>text height width</i></dt> 
<dd>An <b>info</b> box is basically a <b>message</b> box. However, in this case, <b>dialog</b> will exit immediately after displaying the message to the user. The screen is not cleared when <b>dialog</b> exits, so that the message will remain on the screen until the calling shell script clears it later. This is useful when you want to inform the user that some operations are carrying on that may require some time to finish.</dd> 
 
<dd>On exit, no text is written to <b>dialog</b>'s output. An OK exit status is returned.</dd> 
<dt><b>--inputbox </b><i>text height width [init]</i></dt> 
<dd>An <b>input</b> box is useful when you want to ask questions that require the user to input a string as the answer. If init is supplied it is used to initialize the input string. When entering the string, the <i>backspace</i>, <i>delete</i> and cursor keys can be used to correct typing errors. If the input string is longer than can fit in the dialog box, the input field will be scrolled.</dd> 
 
<dd>On exit, the input string will be printed on <b>dialog</b>'s output.</dd> 
<dt><b>--inputmenu </b><i>text height width menu-height </i>[ <i>tag item </i>] <i>...</i></dt> 
<dd>An <b>inputmenu</b> box is very similar to an ordinary <b>menu</b> box. There are only a few differences between them:</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>The entries are not automatically centered but left adjusted.</dd> 
<dt>2.</dt> 
<dd>An extra button (called <i>Rename</i>) is implied to rename the current item when it is pressed.</dd> 
<dt>3.</dt> 
<dd>It is possible to rename the current entry by pressing the <i>Rename</i> button. Then <b>dialog</b> will write the following on <b>dialog</b>'s output.</dd>
<dd>RENAMED &lt;tag&gt; &lt;item&gt;</dd></dl> <dl> 
<dt><b>--menu </b><i>text height width menu-height </i>[ <i>tag item </i>] <i>...</i></dt> 
<dd>As its name suggests, a <b>menu</b> box is a dialog box that can be used to present a list of choices in the form of a menu for the user to choose. Choices are displayed in the order given. Each menu entry consists of a <i>tag</i> string and an <i>item</i> string. The <i>tag</i> gives the entry a name to distinguish it from the other entries in the menu. The <i>item</i> is a short description of the option that the entry represents. The user can move between the menu entries by pressing the cursor keys, the first letter of the <i>tag</i> as a hot-key, or the number keys <i>1</i> through <i>9</i>. There are <i>menu-height</i> entries displayed in the menu at one time, but the menu will be scrolled if there are more entries than that.</dd> 
 
<dd>On exit the <i>tag</i> of the chosen menu entry will be printed on <b>dialog</b>'s output. If the “<b>--help-button</b>” option is given, the corresponding help text will be printed if the user selects the help button.</dd> 
<dt><b>--mixedform </b><i>text height width formheight </i>[ <i>label y x item y x flen ilen itype </i>] <i>...</i></dt> 
<dd>  The <b>mixedform</b> dialog displays a form consisting of labels and fields, much like the <b>--form</b> dialog. It differs by adding a field-type parameter to each field's description. Each bit in the type denotes an attribute of the field:</dd>
</dl> <dl> 
<dt>1</dt> 
<dd>hidden, e.g., a password field.</dd> 
<dt>2</dt> 
<dd>readonly, e.g., a label.</dd>
</dl> <dl> 
<dt><b>--mixedgauge </b><i>text height width percent </i>[ <i>tag1 item1 </i>] <i>...</i></dt> 
<dd>A <b>mixedgauge</b> box displays a meter along the bottom of the box. The meter indicates the percentage.</dd> 
 
<dd>It also displays a list of the <i>tag</i>- and <i>item</i>-values at the top of the box. See <a href="/docs/linux/man/3-dialog/">dialog</a>(3) for the tag values.</dd> 
 
<dd>The <i>text</i> is shown as a caption between the list and meter. The <i>percent</i> value denotes the initial percentage shown in the meter.</dd> 
 
<dd>No provision is made for reading data from the standard input as <b>--gauge</b> does.</dd> 
 
<dd>On exit, no text is written to <b>dialog</b>'s output. The widget accepts no input, so the exit status is always OK.</dd> 
<dt><b>--msgbox </b><i>text height width</i></dt> 
<dd>A <b>message</b> box is very similar to a <b>yes/no</b> box. The only difference between a <b>message</b> box and a <b>yes/no</b> box is that a <b>message</b> box has only a single <b>OK</b> button. You can use this dialog box to display any message you like. After reading the message, the user can press the <i>ENTER</i> key so that <b>dialog</b> will exit and the calling shell script can continue its operation.</dd> 
 
<dd>If the message is too large for the space, <b>dialog</b> may allow you to scroll it, provided that the underlying curses implementation is capable enough. In this case, a percentage is shown in the base of the widget.</dd> 
 
<dd>On exit, no text is written to <b>dialog</b>'s output. Only an “OK” button is provided for input, but an ESC exit status may be returned.</dd> 
<dt><b>--pause </b><i>text height width seconds</i></dt> 
<dd>A <b>pause</b> box displays a meter along the bottom of the box. The meter indicates how many seconds remain until the end of the pause. The pause exits when timeout is reached or the user presses the OK button (status OK) or the user presses the CANCEL button or Esc key.</dd> 
<dt><b>--passwordbox </b><i>text height width [init]</i></dt> 
<dd>A <b>password</b> box is similar to an input box, except that the text the user enters is not displayed. This is useful when prompting for passwords or other sensitive information. Be aware that if anything is passed in “init”, it will be visible in the system's process table to casual snoopers. Also, it is very confusing to the user to provide them with a default password they cannot see. For these reasons, using “init” is highly discouraged. See “<b>--insecure</b>” if you do not care about your password.</dd> 
 
<dd>On exit, the input string will be printed on <b>dialog</b>'s output.</dd> 
<dt><b>--passwordform </b><i>text height width formheight </i>[ <i>label y x item y x flen ilen </i>] <i>...</i></dt> 
<dd>  This is identical to <b>--form</b> except that all text fields are treated as <b>password</b> widgets rather than <b>inputbox</b> widgets.</dd> 
<dt><b>--prgbox </b><i>text command height width</i></dt> 
 
<dt><b>--prgbox </b><i>command height width</i></dt> 
<dd>A <b>prgbox</b> is very similar to a <b>programbox</b>.</dd> 
 
<dd>This dialog box is used to display the output of a command that is specified as an argument to <b>prgbox</b>.</dd> 
 
<dd>After the command completes, the user can press the <i>ENTER</i> key so that <b>dialog</b> will exit and the calling shell script can continue its operation.</dd> 
 
<dd>If four parameters are given, it displays the text under the title, delineated from the scrolling file's contents. If only three parameters are given, this text is omitted.</dd> 
<dt><b>--programbox </b><i>text height width</i></dt> 
 
<dt><b>--programbox </b><i>height width</i></dt> 
<dd>A <b>programbox</b> is very similar to a <b>progressbox</b>. The only difference between a <b>program</b> box and a <b>progress</b> box is that a <b>program</b> box displays an <b>OK</b> button (but only after the command completes).</dd> 
 
<dd>This dialog box is used to display the piped output of a command. After the command completes, the user can press the <i>ENTER</i> key so that <b>dialog</b> will exit and the calling shell script can continue its operation.</dd> 
 
<dd>If three parameters are given, it displays the text under the title, delineated from the scrolling file's contents. If only two parameters are given, this text is omitted.</dd> 
<dt><b>--progressbox </b><i>text height width</i></dt> 
 
<dt><b>--progressbox </b><i>height width</i></dt> 
<dd>A <b>progressbox</b> is similar to an <b>tailbox</b>, except that</dd>
</dl> <dl> 
<dt>a) rather than displaying the contents of a file,</dt> 
<dd>it displays the piped output of a command and</dd> 
<dt>b) it will exit when it reaches the end of the file</dt> 
<dd>(there is no “OK” button).</dd>
</dl> <dl> 
 
<dd>If three parameters are given, it displays the text under the title, delineated from the scrolling file's contents. If only two parameters are given, this text is omitted.</dd> 
<dt><b>--radiolist </b><i>text height width list-height </i> [ <i>tag item status </i>] <i>...</i></dt> 
<dd>A <b>radiolist</b> box is similar to a <b>menu</b> box. The only difference is that you can indicate which entry is currently selected, by setting its <i>status</i> to <i>on</i>.</dd> 
 
<dd>On exit, the tag of the selected item is written to <b>dialog</b>'s output.</dd> 
<dt><b>--rangebox </b><i>text height width min-value max-value default-value</i></dt> 
<dd>  Allow the user to select from a range of values, e.g., using a slider. The dialog shows the current value as a bar (like the gauge dialog). Tabs or arrow keys move the cursor between the buttons and the value. When the cursor is on the value, you can edit it by:</dd>
</dl> <dl> 
<dt>left/right cursor movement to select a digit to modify</dt> 
 
<dt>+/-</dt> 
<dd>characters to increment/decrement the digit by one</dd> 
<dt>0 through 9</dt> 
<dd>to set the digit to the given value</dd>
<dd>Some keys are also recognized in all cursor positions:</dd></dl> <dl> 
<dt>home/end</dt> 
<dd>set the value to its maximum or minimum</dd> 
<dt>pageup/pagedown</dt> 
<dd>increment the value so that the slider moves by one column</dd>
</dl> <dl> 
<dt><b>--tailbox </b><i>file height width</i></dt> 
<dd>Display text from a file in a dialog box, as in a “tail -f” command. Scroll left/right using vi-style 'h' and 'l', or arrow-keys. A '0' resets the scrolling.</dd> 
 
<dd>On exit, no text is written to <b>dialog</b>'s output. Only an “OK” button is provided for input, but an ESC exit status may be returned.</dd> 
<dt><b>--tailboxbg </b><i>file height width</i></dt> 
<dd>Display text from a file in a dialog box as a background task, as in a “tail -f &amp;” command. Scroll left/right using vi-style 'h' and 'l', or arrow-keys. A '0' resets the scrolling.</dd> 
 
<dd>Dialog treats the background task specially if there are other widgets (<b>--and-widget</b>) on the screen concurrently. Until those widgets are closed (e.g., an “OK”), <b>dialog</b> will perform all of the tailboxbg widgets in the same process, polling for updates. You may use a tab to traverse between the widgets on the screen, and close them individually, e.g., by pressing <i>ENTER</i>. Once the non-tailboxbg widgets are closed, <b>dialog</b> forks a copy of itself into the background, and prints its process id if the “<b>--no-kill</b>” option is given.</dd> 
 
<dd>On exit, no text is written to <b>dialog</b>'s output. Only an “EXIT” button is provided for input, but an ESC exit status may be returned.</dd> 
 
<dd>NOTE: Older versions of <b>dialog</b> forked immediately and attempted to update the screen individually. Besides being bad for performance, it was unworkable. Some older scripts may not work properly with the polled scheme.</dd> 
<dt><b>--textbox </b><i>file height width</i></dt> 
<dd>A <b>text</b> box lets you display the contents of a text file in a dialog box. It is like a simple text file viewer. The user can move through the file by using the cursor, page-up, page-down and <i>HOME/END</i> keys available on most keyboards. If the lines are too long to be displayed in the box, the <i>LEFT/RIGHT</i> keys can be used to scroll the text region horizontally. You may also use vi-style keys h, j, k, and l in place of the cursor keys, and B or N in place of the page-up and page-down keys. Scroll up/down using vi-style 'k' and 'j', or arrow-keys. Scroll left/right using vi-style 'h' and 'l', or arrow-keys. A '0' resets the left/right scrolling. For more convenience, vi-style forward and backward searching functions are also provided.</dd> 
 
<dd>On exit, no text is written to <b>dialog</b>'s output. Only an “EXIT” button is provided for input, but an ESC exit status may be returned.</dd> 
<dt><b>--timebox </b><i>text height [width hour minute second]</i></dt> 
<dd>A dialog is displayed which allows you to select hour, minute and second. If the values for hour, minute or second are missing or negative, the current date's corresponding values are used. You can increment or decrement any of those using the left-, up-, right- and down-arrows. Use tab or backtab to move between windows.</dd> 
 
<dd>On exit, the result is printed in the form hour:minute:second. The format can be overridden using the <b>--time-format</b> option.</dd> 
<dt><b>--treeview </b><i>text height width list-height </i>[ <i>tag item status depth </i>] <i>...</i></dt> 
<dd>Display data organized as a tree. Each group of data contains a tag, the text to display for the item, its status (“on” or “off”) and the depth of the item in the tree.</dd> 
 
<dd>Only one item can be selected (like the <b>radiolist</b>). The tag is not displayed.</dd> 
 
<dd>On exit, the tag of the selected item is written to <b>dialog</b>'s output.</dd> 
<dt><b>--yesno </b><i>text height width</i></dt> 
<dd>A <b>yes/no</b> dialog box of size <i>height</i> rows by <i>width</i> columns will be displayed. The string specified by <i>text</i> is displayed inside the dialog box. If this string is too long to fit in one line, it will be automatically divided into multiple lines at appropriate places. The <i>text</i> string can also contain the sub-string &quot;<i>\n</i>&quot; or newline characters `<i>\n</i>' to control line breaking explicitly. This dialog box is useful for asking questions that require the user to answer either yes or no. The dialog box has a <b>Yes</b> button and a <b>No</b> button, in which the user can switch between by pressing the <i>TAB</i> key.</dd> 
 
<dd>On exit, no text is written to <b>dialog</b>'s output. In addition to the “Yes” and “No” exit codes (see DIAGNOSTICS) an ESC exit status may be returned.</dd> 
 
<dd>The codes used for “Yes” and “No” match those used for “OK” and “Cancel”, internally no distinction is made.</dd>
</dl> <h3>Obsolete Options</h3>
<dl> 
<dt><b>--beep</b></dt> 
<dd>This was used to tell the original cdialog that it should make a beep when the separate processes of the tailboxbg widget would repaint the screen.</dd> 
<dt><b>--beep-after</b></dt> 
<dd>Beep after a user has completed a widget by pressing one of the buttons.</dd>
</dl> <h3>Whitespace Options</h3>
<p>These options can be used to transform whitespace (space, tab, newline) as dialog reads the script:</p>
<p><b>--cr-wrap</b>, <b>--no-collapse</b>, <b>--no-nl-expand</b>, and <b>--trim</b></p>
<p>The options are not independent:</p>
<ul> <li><b>Dialog</b> checks if the script contains at least one “\n” and (unless <b>--no-nl-expand</b> is set) will ignore the <b>--no-collapse</b> and <b>--trim</b> options.</li> <li>After checking for “\n” and the <b>--no-nl-expand</b> option, <b>dialog</b> handles the <b>--trim</b> option.</li>
</ul>
<dl> 
 
<dd>If the <b>--trim</b> option takes effect, then <b>dialog</b> ignores <b>--no-collapse</b>. It changes sequences of tabs, spaces (and newlines unless <b>-cr-wrap</b> is set) to a single space.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>If neither the “\n” or <b>--trim</b> cases apply, <b>dialog</b> checks <b>--no-collapse</b> to decide whether to reduce sequences of tabs and spaces to a single space.</dd>
<dd>In this case, <b>dialog</b> ignores <b>--cr-wrap</b> and does not modify newlines.</dd></dl>
<p>Taking those dependencies into account, here is a table summarizing the behavior for the various combinations of options. The table assumes that the script contains at least one “\n” when the <b>--no-nl-expand</b> option is not set.</p> <table> <tr> <td><b>cr-</b></td> <td><b>no-</b></td> <td><b>no-</b></td> <td><b>trim</b></td> <td><b>Result</b></td> </tr> <tr> <td><b>wrap</b></td> <td><b>collapse</b></td> <td><b>nl-expand</b></td> </tr> <tr> </tr> <tr> <td>no</td> <td>no</td> <td>no</td> <td>no</td> <td>Convert tab to space. Convert newline to space. Convert “\n” to newline.</td> </tr> <tr> <td>no</td> <td>no</td> <td>no</td> <td>yes</td> <td>Convert tab to space. Convert newline to space. Convert “\n” to newline.</td> </tr> <tr> <td>no</td> <td>no</td> <td>yes</td> <td>no</td> <td>Convert tab to space. Do not convert newline to space. Convert multiple-space to single. Show “\n” literally.</td> </tr> <tr> <td>no</td> <td>no</td> <td>yes</td> <td>yes</td> <td>Convert tab to space. Convert multiple-space to single. Convert newline to space. Show “\n” literally.</td> </tr> <tr> <td>no</td> <td>yes</td> <td>no</td> <td>no</td> <td>Convert newline to space. Convert “\n” to newline.</td> </tr> <tr> <td>no</td> <td>yes</td> <td>no</td> <td>yes</td> <td>Convert newline to space. Convert “\n” to newline.</td> </tr> <tr> <td>no</td> <td>yes</td> <td>yes</td> <td>no</td> <td>Do not convert newline to space. Do not reduce multiple blanks. Show “\n” literally.</td> </tr> <tr> <td>no</td> <td>yes</td> <td>yes</td> <td>yes</td> <td>Convert multiple-space to single. Convert newline to space. Show “\n” literally.</td> </tr> <tr> <td>yes</td> <td>no</td> <td>no</td> <td>no</td> <td>Convert tab to space. Wrap on newline. Convert “\n” to newline.</td> </tr> <tr> <td>yes</td> <td>no</td> <td>no</td> <td>yes</td> <td>Convert tab to space. Wrap on newline. Convert “\n” to newline.</td> </tr> <tr> <td>yes</td> <td>no</td> <td>yes</td> <td>no</td> <td>Convert tab to space. Do not convert newline to space. Convert multiple-space to single. Show “\n” literally.</td> </tr> <tr> <td>yes</td> <td>no</td> <td>yes</td> <td>yes</td> <td>Convert tab to space. Convert multiple-space to single. Wrap on newline. Show “\n” literally.</td> </tr> <tr> <td>yes</td> <td>yes</td> <td>no</td> <td>no</td> <td>Wrap on newline. Convert “\n” to newline.</td> </tr> <tr> <td>yes</td> <td>yes</td> <td>no</td> <td>yes</td> <td>Wrap on newline. Convert “\n” to newline.</td> </tr> <tr> <td>yes</td> <td>yes</td> <td>yes</td> <td>no</td> <td>Do not convert newline to space. Do not reduce multiple blanks. Show “\n” literally.</td> </tr> <tr> <td>yes</td> <td>yes</td> <td>yes</td> <td>yes</td> <td>Convert multiple-space to single. Wrap on newline. Show “\n” literally.</td> </tr>
</table> <h2>RUN-TIME CONFIGURATION</h2>
<dl> 
<dt>1.</dt> 
<dd>Create a sample configuration file by typing:</dd>
</dl>
 
<pre>dialog --create-rc <i>file</i></pre> <dl> 
<dt>2.</dt> 
<dd>At start, <b>dialog</b> determines the settings to use as follows:</dd>
</dl> <dl> 
<dt>a)</dt> 
<dd>if environment variable <b>DIALOGRC</b> is set, its value determines the name of the configuration file.</dd> 
<dt>b)</dt> 
<dd>if the file in (a) is not found, use the file <i>$HOME/.dialogrc</i> as the configuration file.</dd> 
<dt>c)</dt> 
<dd>if the file in (b) is not found, try using the GLOBALRC file determined at compile-time, i.e., <i>/etc/dialogrc</i>.</dd> 
<dt>d)</dt> 
<dd>if the file in (c) is not found, use compiled in defaults.</dd>
</dl> <dl> 
<dt>3.</dt> 
<dd>Edit the sample configuration file and copy it to some place that <b>dialog</b> can find, as stated in step 2 above.</dd>
</dl> <h2>KEY BINDINGS</h2>
<p>You can override or add to key bindings in <b>dialog</b> by adding to the configuration file. <b>Dialog</b>'s <b>bindkey</b> command maps single keys to its internal coding.</p> 
<pre>bindkey <i>widget</i> <i>curses_key</i> <i>dialog_key</i></pre> <p>The <i>widget</i> name can be “*” (all widgets), or specific widgets such as <b>textbox</b>. Specific widget bindings override the “*” bindings. User-defined bindings override the built-in bindings.</p>
<p>The <i>curses_key</i> can be expressed in different forms:</p>
<ul> <li>It may be any of the names derived from <b>curses.h</b>, e.g., “HELP” from “KEY_HELP”.</li> <li><b>Dialog</b> also recognizes ANSI control characters such as “^A”, “^?”, as well as C1-controls such as “~A” and “~?”.</li> <li>Finally, <b>dialog</b> allows backslash escapes as in C. Those can be octal character values such as “\033” (the ASCII escape character), or the characters listed in this table:</li>
</ul> <table> <tr> <td><i>Escaped</i></td> <td><i>Actual</i></td> </tr> <tr> </tr> <tr> <td>\b</td> <td>backspace</td> </tr> <tr> <td>\f</td> <td>form feed</td> </tr> <tr> <td>\n</td> <td>new line (line feed)</td> </tr> <tr> <td>\r</td> <td>carriage return</td> </tr> <tr> <td>\s</td> <td>space</td> </tr> <tr> <td>\t</td> <td>tab</td> </tr> <tr> <td>\^</td> <td>“^” (caret)</td> </tr> <tr> <td>\?</td> <td>“?” (question mark)</td> </tr> <tr style="border-bottom-style: solid;"> <td>\\</td> <td>“\” (backslash)</td> </tr>
</table> <p><b>Dialog</b>'s internal keycode names correspond to the <b>DLG_KEYS_ENUM</b> type in <b>dlg_keys.h</b>, e.g., “HELP” from “DLGK_HELP”.</p> <h3>Widget Names</h3>
<p>Some widgets (such as the formbox) have an area where fields can be edited. Those are managed in a subwindow of the widget, and may have separate keybindings from the main widget because the subwindows are registered using a different name.</p> <table> <tr> <td><i>Widget</i></td> <td><i>Window name</i></td> <td><i>Subwindow Name</i></td> </tr> <tr> </tr> <tr> <td>calendar</td> <td>calendar</td> </tr> <tr> <td>checklist</td> <td>checklist</td> </tr> <tr> <td>editbox</td> <td>editbox</td> <td>editbox2</td> </tr> <tr> <td>form</td> <td>formbox</td> <td>formfield</td> </tr> <tr> <td>fselect</td> <td>fselect</td> <td>fselect2</td> </tr> <tr> <td>inputbox</td> <td>inputbox</td> <td>inputbox2</td> </tr> <tr> <td>menu</td> <td>menubox</td> <td>menu</td> </tr> <tr> <td>msgbox</td> <td>msgbox</td> </tr> <tr> <td>pause</td> <td>pause</td> </tr> <tr> <td>progressbox</td> <td>progressbox</td> </tr> <tr> <td>radiolist</td> <td>radiolist</td> </tr> <tr> <td>tailbox</td> <td>tailbox</td> </tr> <tr> <td>textbox</td> <td>textbox</td> <td>searchbox</td> </tr> <tr> <td>timebox</td> <td>timebox</td> </tr> <tr style="border-bottom-style: solid;"> <td>yesno</td> <td>yesno</td> </tr>
</table> <p>Some widgets are actually other widgets, using internal settings to modify the behavior. Those use the same widget name as the actual widget:</p> <table> <tr> <td><i>Widget</i></td> <td><i>Actual Widget</i></td> </tr> <tr> </tr> <tr> <td>dselect</td> <td>fselect</td> </tr> <tr> <td>infobox</td> <td>msgbox</td> </tr> <tr> <td>inputmenu</td> <td>menu</td> </tr> <tr> <td>mixedform</td> <td>form</td> </tr> <tr> <td>passwordbox</td> <td>inputbox</td> </tr> <tr> <td>passwordform</td> <td>form</td> </tr> <tr> <td>prgbox</td> <td>progressbox</td> </tr> <tr> <td>programbox</td> <td>progressbox</td> </tr> <tr style="border-bottom-style: solid;"> <td>tailboxbg</td> <td>tailbox</td> </tr>
</table> <h3>Built-in Bindings</h3>
<p>This manual page does not list the key bindings for each widget, because that detailed information can be obtained by running <b>dialog</b>. If you have set the <b>--trace</b> option, <b>dialog</b> writes the key-binding information for each widget as it is registered.</p>
<p>A few bindings are built-in, independent of particular widgets:</p>
<table> <tr> <td><i>Key</i></td> <td><i>Purpose</i></td> </tr> <tr> </tr> <tr> <td>Control-I</td> <td>forward tab-traversal, e.g., with <b>--tailboxbg</b>.</td> </tr> <tr> <td>Control-L</td> <td>repaints the screen.</td> </tr> <tr> <td>Control-T</td> <td>writes a screen dump to the <b>--trace</b> file.</td> </tr> <tr> <td>Control-V</td> <td>suppresses special-keys for the next input byte.</td> </tr> <tr> <td>DLGK_FIELD_NEXT</td> <td>forward tab-traversal, like Control-I.</td> </tr> <tr> <td>DLGK_FIELD_PREV</td> <td>backward tab-traversal, like back-tab.</td> </tr> <tr> <td>DLGK_HELPFILE</td> <td>displays the help-file specified with <b>--hfile</b>.</td> </tr> <tr style="border-bottom-style: solid;"> <td>KEY_BTAB</td> <td>backward tab-traversal, e.g., with <b>--tailboxbg</b>.</td> </tr>
</table>
 <h3>Example</h3>
<p>Normally <b>dialog</b> uses different keys for navigating between the buttons and editing part of a dialog versus navigating within the editing part. That is, tab (and back-tab) traverse buttons (or between buttons and the editing part), while arrow keys traverse fields within the editing part. Tabs are also recognized as a special case for traversing between widgets, e.g., when using multiple tailboxbg widgets.</p>
<p>Some users may wish to use the same key for traversing within the editing part as for traversing between buttons. The form widget is written to support this sort of redefinition of the keys, by adding a special group in <b>dlgk_keys.h</b> for “form” (left/right/next/prev). Here is an example binding demonstrating how to do this:</p> 
<pre>bindkey formfield TAB  form_NEXT
bindkey formbox   TAB  form_NEXT
bindkey formfield BTAB form_prev
bindkey formbox   BTAB form_prev</pre> <p>That type of redefinition would not be useful in other widgets, e.g., calendar, due to the potentially large number of fields to traverse.</p> <h2>EXIT STATUS</h2>
<p>Exit status is subject to being overridden by environment variables. The default values and corresponding environment variables that can override them are:</p>
<dl> 
<dt>0</dt> 
<dd>if the <b>YES</b> or <b>OK</b> button is pressed (DIALOG_OK).</dd> 
<dt>1</dt> 
<dd>if the <b>No</b> or <b>Cancel</b> button is pressed (DIALOG_CANCEL).</dd> 
<dt>2</dt> 
<dd>if the <b>Help</b> button is pressed (DIALOG_HELP), <br/> except as noted below about DIALOG_ITEM_HELP.</dd> 
<dt>3</dt> 
<dd>if the <b>Extra</b> button is pressed (DIALOG_EXTRA).</dd> 
<dt>4</dt> 
<dd>if the <b>Help</b> button is pressed, <br/> and the <b>--item-help</b> option is set <br/> and the DIALOG_ITEM_HELP environment variable is set to 4.</dd>
<dd>While any of the exit-codes can be overridden using environment variables, this special case was introduced in 2004 to simplify compatibility. <b>Dialog</b> uses DIALOG_ITEM_HELP (4) internally, but unless the environment variable is also set, it changes that to DIALOG_HELP (2) on exit.</dd></dl>
<dl> 
<dt>5</dt> 
<dd>if a timeout expires and the <b>DIALOG_TIMEOUT</b> variable is set to 5.</dd> 
<dt>-1</dt> 
<dd>if errors occur inside <b>dialog</b> (DIALOG_ERROR) or <b>dialog</b> exits because the <i>ESC</i> key (DIALOG_ESC) was pressed.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DIALOGOPTS</b></dt> 
<dd>Define this variable to apply any of the common options to each widget. Most of the common options are reset before processing each widget. If you set the options in this environment variable, they are applied to <b>dialog</b>'s state after the reset. As in the “<b>--file</b>” option, double-quotes and backslashes are interpreted.</dd>
<dd>The “<b>--file</b>” option is not considered a common option (so you cannot embed it within this environment variable).</dd></dl>
<dl> 
<dt><b>DIALOGRC</b></dt> 
<dd>Define this variable if you want to specify the name of the configuration file to use.</dd> 
<dt><b>DIALOG_CANCEL</b></dt> 
 
<dt><b>DIALOG_ERROR</b></dt> 
 
<dt><b>DIALOG_ESC</b></dt> 
 
<dt><b>DIALOG_EXTRA</b></dt> 
 
<dt><b>DIALOG_HELP</b></dt> 
 
<dt><b>DIALOG_ITEM_HELP</b></dt> 
 
<dt><b>DIALOG_TIMEOUT</b></dt> 
 
<dt><b>DIALOG_OK</b></dt> 
<dd>Define any of these variables to change the exit code on</dd>
</dl> <ul> <li>Cancel (1),</li> <li>error (-1),</li> <li>ESC (255),</li> <li>Extra (3),</li> <li>Help (2),</li> <li>Help with <b>--item-help</b> (2),</li> <li>Timeout (5), or</li> <li>OK (0).</li>
</ul> <dl> 
 
<dd>Normally shell scripts cannot distinguish between -1 and 255.</dd>
</dl>
<dl> 
<dt><b>DIALOG_TTY</b></dt> 
<dd>Set this variable to “1” to provide compatibility with older versions of <b>dialog</b> which assumed that if the script redirects the standard output, that the “<b>--stdout</b>” option was given.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$HOME/.dialogrc</i></dt> 
<dd>default configuration file</dd>
</dl> <h2>PORTABILITY</h2>
<p><b>Dialog</b> works with X/Open curses. However, some implementations have deficiencies:</p> <ul> <li>HPUX curses (and perhaps others) do not open the terminal properly for the <i>newterm</i> function. This interferes with <b>dialog</b>'s <b>--input-fd</b> option, by preventing cursor-keys and similar escape sequences from being recognized.</li> <li>NetBSD 5.1 curses has incomplete support for wide-characters. <b>dialog</b> will build, but not all examples display properly.</li>
</ul> <h2>COMPATIBILITY</h2>
<p>You may want to write scripts which run with other <b>dialog</b> “clones”.</p> <h3>Original Dialog</h3>
<p>First, there is the “original” <b>dialog</b> program to consider (versions 0.3 to 0.9). It had some misspelled (or inconsistent) options. The <b>dialog</b> program maps those deprecated options to the preferred ones. They include:</p> <table> <tr> <td><i>Option</i></td> <td><i>Treatment</i></td> </tr> <tr> </tr> <tr> <td><b>--beep-after</b></td> <td>ignored</td> </tr> <tr style="border-bottom-style: solid;"> <td><b>--guage</b></td> <td>mapped to <b>--gauge</b></td> </tr>
</table> <h3>Xdialog</h3>
<p>This is an X application, rather than a terminal program. With some care, it is possible to write useful scripts that work with both <b>Xdialog</b> and <b>dialog</b>.</p>
<p>The <b>dialog</b> program ignores these options which are recognized by <b>Xdialog</b>:</p> <table> <tr> <td><i>Option</i></td> <td><i>Treatment</i></td> </tr> <tr> </tr> <tr> <td><b>--allow-close</b></td> <td>ignored</td> </tr> <tr> <td><b>--auto-placement</b></td> <td>ignored</td> </tr> <tr> <td><b>--fixed-font</b></td> <td>ignored</td> </tr> <tr> <td><b>--icon</b></td> <td>ignored</td> </tr> <tr> <td><b>--keep-colors</b></td> <td>ignored</td> </tr> <tr> <td><b>--no-close</b></td> <td>ignored</td> </tr> <tr> <td><b>--no-cr-wrap</b></td> <td>ignored</td> </tr> <tr> <td><b>--screen-center</b></td> <td>ignored</td> </tr> <tr> <td><b>--separator</b></td> <td>mapped to <b>--separate-output</b></td> </tr> <tr> <td><b>--smooth</b></td> <td>ignored</td> </tr> <tr> <td><b>--under-mouse</b></td> <td>ignored</td> </tr> <tr style="border-bottom-style: solid;"> <td><b>--wmclass</b></td> <td>ignored</td> </tr>
</table> <p><b>Xdialog</b>'s manpage has a section discussing its compatibility with <b>dialog</b>. There are some differences not shown in the manpage. For example, the html documentation states</p> <p>Note: former Xdialog releases used the “\n” (line feed) as a results separator for the checklist widget; this has been changed to “/” in Xdialog v1.5.0 to make it compatible with (c)dialog. In your old scripts using the Xdialog checklist, you will then have to add the <b>--separate-output</b> option before the <b>--checklist</b> one.</p> <p><b>Dialog</b> has not used a different separator; the difference was likely due to confusion regarding some script.</p> <h3>Whiptail</h3>
<p>Then there is <b>whiptail</b>. For practical purposes, it is maintained by Debian (very little work is done by its upstream developers). Its documentation (README.whiptail) claims</p> 
<pre><b>whiptail</b>(1) is a lightweight replacement for dialog(1),
to provide dialog boxes for shell scripts.
It is built on the
newt windowing library rather than the ncurses library, allowing
it to be smaller in embedded environments such as installers,
rescue disks, etc.
whiptail is designed to be drop-in compatible with dialog, but
has less features: some dialog boxes are not implemented, such
as tailbox, timebox, calendarbox, etc.</pre> <p>Comparing actual sizes (Debian testing, 2007/1/10): The total of sizes for <b>whiptail</b>, the newt, popt and slang libraries is 757 KB. The comparable number for <b>dialog</b> (counting ncurses) is 520 KB. Disregard the first paragraph.</p>
<p>The second paragraph is misleading, since <b>whiptail</b> also does not work for common options of <b>dialog</b>, such as the gauge box. <b>whiptail</b> is less compatible with <b>dialog</b> than the original mid-1990s dialog 0.4 program.</p>
<p><b>whiptail</b>'s manpage borrows features from <b>dialog</b>, e.g., but oddly cites only <b>dialog</b> versions up to 0.4 (1994) as a source. That is, its manpage refers to features which were borrowed from more recent versions of <b>dialog</b>, e.g.,</p>
<ul> <li><b>--gauge</b> (from 0.5)</li> <li><b>--passwordbox</b> (from Debian changes in 1999),</li> <li><b>--default-item</b> (from <b>dialog</b> 2000/02/22),</li> <li><b>--output-fd</b> (from <b>dialog</b> 2002/08/14).</li>
</ul>
<p>Debian uses <b>whiptail</b> for the official <b>dialog</b> variation.</p>
<p>The <b>dialog</b> program ignores or maps these options which are recognized by <b>whiptail</b>:</p> <table> <tr> <td><i>Option</i></td> <td><i>Treatment</i></td> </tr> <tr> </tr> <tr> <td><b>--cancel-button</b></td> <td>mapped to <b>--cancel-label</b></td> </tr> <tr> <td><b>--fb</b></td> <td>ignored</td> </tr> <tr> <td><b>--fullbutton</b></td> <td>ignored</td> </tr> <tr> <td><b>--no-button</b></td> <td>mapped to <b>--no-label</b></td> </tr> <tr> <td><b>--nocancel</b></td> <td>mapped to <b>--no-cancel</b></td> </tr> <tr> <td><b>--noitem</b></td> <td>mapped to <b>--no-items</b></td> </tr> <tr> <td><b>--notags</b></td> <td>mapped to <b>--no-tags</b></td> </tr> <tr> <td><b>--ok-button</b></td> <td>mapped to <b>--ok-label</b></td> </tr> <tr> <td><b>--scrolltext</b></td> <td>mapped to <b>--scrollbar</b></td> </tr> <tr> <td><b>--topleft</b></td> <td>mapped to <b>--begin 0 0</b></td> </tr> <tr style="border-bottom-style: solid;"> <td><b>--yes-button</b></td> <td>mapped to <b>--yes-label</b></td> </tr>
</table> <p>There are visual differences which are not addressed by command-line options:</p>
<ul> <li><b>dialog</b> centers lists within the window. <b>whiptail</b> typically puts lists against the left margin.</li> <li><b>whiptail</b> uses angle brackets (“&lt;” and “&gt;”) for marking buttons. <b>dialog</b> uses square brackets.</li> <li><b>whiptail</b> marks the limits of subtitles with vertical bars. <b>dialog</b> does not mark the limits.</li> <li><b>whiptail</b> attempts to mark the top/bottom cells of a scrollbar with up/down arrows. When it cannot do this, it fills those cells with the background color of the scrollbar and confusing the user. <b>dialog</b> uses the entire scrollbar space, thereby getting better resolution.</li>
</ul> <h2>BUGS</h2>
<p>Perhaps.</p> <h2>EXAMPLES</h2>
<p>The <b>dialog</b> sources contain several samples of how to use the different box options and how they look. Just take a look into the directory <b>samples/</b> of the source.</p> <h2>AUTHORS</h2>
<p>Thomas E. Dickey (updates for 0.9b and beyond)</p>
<p>Kiran Cherupally – the mixed form and mixed gauge widgets.</p>
<p>Tobias C. Rittweiler</p>
<p>Valery Reznic – the form and progressbox widgets.</p>
<p>Yura Kalinichenko adapted the gauge widget as “pause”.</p>
<p>This is a rewrite (except as needed to provide compatibility) of the earlier version of <b>dialog 0.9a</b>, which lists as authors:</p>
<ul> <li>Savio Lam – version 0.3, “dialog”</li> <li>Stuart Herbert – patch for version 0.4</li> <li>Marc Ewing – the gauge widget.</li> <li>Pasquale De Marco “Pako” – version 0.9a, “cdialog”</li>
</ul>

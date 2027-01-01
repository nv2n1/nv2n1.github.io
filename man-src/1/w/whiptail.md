---

title: "whiptail(1)"
name: "whiptail"
section: "1"
letter: "w"
url: "/docs/linux/man/1-whiptail/"
description: "whiptail – display dialog boxes from shell scripts"
---

<p>whiptail – display dialog boxes from shell scripts</p> <h2>SYNOPSIS</h2>
<pre><code>whiptail [ --title title ] [ --backtitle backtitle ] [ --clear ] [ --default-item string ] [ --defaultno ] [ --fb ] [ --nocancel ] [ --yes-button text ] [ --no-button text ] [ --ok-button text ] [ --cancel-button text ] [ --noitem [ ] --output-fd fd ] [ --separate-output ] [ --scrolltext ] [ --topleft ] box-options</code></pre><h2>DESCRIPTION</h2>
<p><b>whiptail</b> is a program that will let you present a variety of questions or display messages using dialog boxes from a shell script. Currently, these types of dialog boxes are implemented:</p>
<p><b>yes/no</b> box,<b> menu</b> box,<b> input</b> box, <b>message</b> box,<b> text</b> box,<b> info</b> box, <b>checklist</b> box,<b> radiolist</b> box<b>, gauge</b> box, and <b>password</b> box.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--clear</b></dt> 
<dd>The screen will be cleared to the <b>screen attribute</b> on exit. This doesn't work in an xterm (and descendants) if alternate screen switching is enabled, because in that case slang writes to (and clears) an alternate screen.</dd> 
<dt><b>--defaultno</b></dt> 
<dd>The dialog box will open with the cursor over the <b>No</b> button.</dd> 
<dt><b>--default-item</b><i> string</i></dt> 
<dd>Set the default item in a menu box. Normally the first item in the box is the default.</dd> 
<dt><b>--fb</b>, <b>--fullbuttons</b></dt> 
<dd>Use full buttons. (By default, <b>whiptail</b> uses compact buttons).</dd> 
<dt><b>--nocancel</b></dt> 
<dd>The dialog box won't have a <b>Cancel</b> button<b>.</b></dd> 
<dt><b>--yes-button</b><i> text</i></dt> 
<dd>Set the text of the <b>Yes</b> button.</dd> 
<dt><b>--no-button</b><i> text</i></dt> 
<dd>Set the text of the <b>No</b> button.</dd> 
<dt><b>--ok-button</b><i> text</i></dt> 
<dd>Set the text of the <b>Ok</b> button.</dd> 
<dt><b>--cancel-button</b><i> text</i></dt> 
<dd>Set the text of the <b>Cancel</b> button.</dd> 
<dt><b>--noitem</b></dt> 
<dd>The menu, checklist and radiolist widgets will display tags only, not the item strings. The menu widget still needs some items specified, but checklist and radiolist expect only tag and status.</dd> 
<dt><b>--notags</b></dt> 
<dd>Don't display tags in the menu, checklist and radiolist widgets.</dd> 
<dt><b>--separate-output</b></dt> 
<dd>For checklist widgets, output result one line at a time, with no quoting. This facilitates parsing by another program.</dd> 
<dt><b>--output-fd</b><i> fd</i></dt> 
<dd>Direct output to the given file descriptor. Most <b>whiptail</b> scripts write to standard error, but error messages may also be written there, depending on your script.</dd> 
<dt><b>--title</b><i> title</i></dt> 
<dd>Specifies a <i>title</i> string to be displayed at the top of the dialog box.</dd> 
<dt><b>--backtitle</b><i> backtitle</i></dt> 
<dd>Specifies a <i>backtitle</i> string to be displayed on the backdrop, at the top of the screen.</dd> 
<dt><b>--scrolltext</b></dt> 
<dd>Force the display of a vertical scrollbar.</dd> 
<dt><b>--topleft</b></dt> 
<dd>Put window in top-left corner.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a help message and exit.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print version information and exit.</dd> 
<dt><b>Box Options</b></dt> 
 
<dt><b>--yesno</b><i> text height width</i></dt> 
<dd>A<b> yes/no</b> dialog box of size <i>height</i> rows by <i>width</i> columns will be displayed. The string specified by <i>text</i> is displayed inside the dialog box. If this string is too long to be fit in one line, it will be automatically divided into multiple lines at appropriate places. The <i>text</i> string may also contain the sub-string <i>&quot;\n&quot;</i> or newline characters <i>`\n'</i> to control line breaking explicitly. This dialog box is useful for asking questions that require the user to answer either yes or no. The dialog box has a<b> Yes</b> button and a <b>No</b> button, in which the user can switch between by pressing the <i>TAB</i> key.</dd> 
<dt><b>--msgbox</b><i> text height width</i></dt> 
<dd>A<b> message</b> box is very similar to a<b> yes/no</b> box. The only difference between a <b>message</b> box and a <b>yes/no</b> box is that a <b>message</b> box has only a single <b>OK</b> button. You can use this dialog box to display any message you like. After reading the message, the user can press the <i>ENTER</i> key so that <b>whiptail</b> will exit and the calling shell script can continue its operation.</dd> 
<dt><b>--infobox</b><i> text height width</i></dt> 
<dd>An<b> info</b> box is basically a<b> message</b> box. However, in this case, <b>whiptail</b> will exit immediately after displaying the message to the user. The screen is not cleared when <b>whiptail</b> exits, so that the message will remain on the screen until the calling shell script clears it later. This is useful when you want to inform the user that some operations are carrying on that may require some time to finish.</dd> 
<dt><b>--inputbox</b><i> text height width [init]</i></dt> 
<dd>An <b>input</b> box is useful when you want to ask questions that require the user to input a string as the answer. If init is supplied it is used to initialize the input string. When inputing the string, the <i>BACKSPACE</i> key can be used to correct typing errors. If the input string is longer than the width of the dialog box, the input field will be scrolled. On exit, the input string will be printed on <i>stderr</i>.</dd> 
<dt><b>--passwordbox</b><i> text height width [init]</i></dt> 
<dd>A <b>password</b> box is similar to an input box, except the text the user enters is not displayed. This is useful when prompting for passwords or other sensitive information. Be aware that if anything is passed in &quot;init&quot;, it will be visible in the system's process table to casual snoopers. Also, it is very confusing to the user to provide them with a default password they cannot see. For these reasons, using &quot;init&quot; is highly discouraged.</dd> 
<dt><b>--textbox</b><i> file height width</i></dt> 
<dd>A<b> text</b> box lets you display the contents of a text file in a dialog box. It is like a simple text file viewer. The user can move through the file by using the <i>UP/DOWN</i>, <i>PGUP/PGDN</i> and<i> HOME/END</i> keys available on most keyboards. If the lines are too long to be displayed in the box, the <i>LEFT/RIGHT</i> keys can be used to scroll the text region horizontally. For more convenience, forward and backward searching functions are also provided.</dd>
</dl>
<dl> 
<dt><b>--menu </b><i>text height width menu-height </i>[ <i>tag item </i>] <i>...</i></dt> 
<dd>As its name suggests, a <b>menu</b> box is a dialog box that can be used to present a list of choices in the form of a menu for the user to choose. Each menu entry consists of a <i>tag</i> string and an <i>item</i> string. The <i>tag</i> gives the entry a name to distinguish it from the other entries in the menu. The <i>item</i> is a short description of the option that the entry represents. The user can move between the menu entries by pressing the <i>UP/DOWN</i> keys, the first letter of the <i>tag</i> as a hot-key. There are <i>menu-height</i> entries displayed in the menu at one time, but the menu will be scrolled if there are more entries than that. When <b>whiptail</b> exits, the <i>tag</i> of the chosen menu entry will be printed on <i>stderr</i>.</dd> 
<dt><b>--checklist </b><i>text height width list-height </i>[ <i>tag item status </i>] <i>...</i></dt> 
<dd>A <b>checklist</b> box is similar to a <b>menu</b> box in that there are multiple entries presented in the form of a menu. You can select and deselect items using the SPACE key. The initial on/off state of each entry is specified by <i>status</i>. On exit, a list of the <i>tag</i> strings of those entries that are turned on will be printed on <i>stderr</i>.  </dd> 
<dt><b>--radiolist </b><i>text height width list-height </i> [ <i>tag item status </i>] <i>...</i></dt> 
<dd>A <b>radiolist</b> box is similar to a <b>menu</b> box. The only difference is that you can indicate which entry is currently selected, by setting its <i>status</i> to <i>on</i>.  </dd> 
<dt><b>--gauge </b><i>text height width percent</i></dt> 
<dd>A <b>gauge</b> box displays a meter along the bottom of the box. The meter indicates a percentage. New percentages are read from standard input, one integer per line. The meter is updated to reflect each new percentage. If stdin is XXX, the first following line is a percentage and subsequent lines up to another XXX are used for a new prompt. The gauge exits when EOF is reached on stdin.  </dd>
</dl> <h2>NOTES</h2>
<p>whiptail interprets arguments starting with a dash &quot;-&quot; as being arguments. To avoid this, and start some text in, for example, a menubox item, with a dash, whiptail honours the getopt convention of accepting the special argument &quot;--&quot; which means that all following arguments with dashes are to be treated verbatim and not parsed as options.</p>
<p>If the specified height, width, or menu/list-height is zero, <b>whiptail</b> will increase the values as needed in order to display all information.</p>
 <h2>DIAGNOSTICS</h2>
<p>Exit status is 0 if <b>whiptail</b> is exited by pressing the <b>Yes</b> or <b>OK</b> button, and 1 if the <b>No</b> or <b>Cancel</b> button is pressed. Otherwise, if errors occur inside <b>whiptail</b> or <b>whiptail</b> is exited by pressing the <i>ESC</i> key, the exit status is 255.</p> <h2>AUTHOR</h2>
<p>Based on the man page for <a href="/docs/linux/man/1-dialog/">dialog</a>(1) by:</p>
<p>Savio Lam (lam836@cs.cuhk.hk) - version 0.3</p>
<p>Stuart Herbert (S.Herbert@sheffield.ac.uk) - patch for version 0.4</p>
<p>Modifications for whiptail by:</p>
<p>Enrique Zanardi (ezanard@debian.org)</p>
<p>Alastair McKinstry (mckinstry@debian.org)</p>

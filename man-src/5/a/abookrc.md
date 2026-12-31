---
title: "abookrc(5)"
name: "abookrc"
section: "5"
letter: "a"
url: "/docs/linux/man/5-abookrc/"
description: "$HOME/.abook/abookrc – configuration file for abook address book program"
---

<p><b>$HOME/.abook/abookrc</b> - configuration file for abook address book program</p> <h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>abookrc</b> file. <br/> <b>abookrc</b> is the (optional) configuration file for use with the <b><a href="/docs/linux/man/1-abook/">abook</a>(1)</b> address book program.</p>
<p><b>abookrc</b> is stored in a user's $HOME/.abook directory. It follows a format of “<b>set option=value</b>”. The following information lists each of these options and the values they may take.</p>
<p>If a variable is not set in <b>abookrc</b> , a sensible default, as listed with the description below, will be used.</p>
<p>Comments in <b>abookrc</b> are on lines beginning with '#'.</p>
 <h2>COMMANDS</h2>
<dl> 
<dt><b>set</b> <i>option</i> = <i>value</i></dt> 
 
<dt><b>field</b> <i>identifier</i> = <i>human_readable_name</i> [ , <i>type</i> ]</dt> 
<dd>Defines a new custom field. <i>type</i> can be one of 'string' (default) , 'emails', 'list', or 'date'.  </dd> 
<dt><b>view</b> <i>view name</i> = <i>field1</i> [ , <i>field2</i>, ... ]</dt> 
<dd>Defines a view/tab, with <i>fieldN</i> being the identifier of a field declared with the <b>field</b> command, or the identifier of a standard field.</dd>
<dd>Standard fields: <br/> name, email, <br/> address, address2, city, state, zip, country, <br/> phone, workphone, fax, mobile, <br/> nick, url, notes, anniversary</dd> 
 
<dd>Note: if you don't define any view, abook will use a default display based on the above standard fields.   </dd></dl> <h2>VARIABLES</h2>
<dl> 
<dt><b>autosave</b>=[true|false]</dt> 
<dd>Defines whether the addressbook is automatically saved on exit. Default is true.  </dd> 
<dt><b>preserve_fields</b>=[all|standard|none]</dt> 
<dd>Specifies how fields not declared with the <b>field</b> command nor in a view should be preserved while loading an abook database.</dd>
</dl> <dl> 
<dt><b>all</b></dt> 
<dd>preserve any completely unknown field.</dd> 
<dt><b>standard</b></dt> 
<dd>only preserve the standard fields (see a list in the <br/> description of the <b>view</b> command) and the legacy <br/> 'custom[1-5]' fields.</dd> 
<dt><b>none</b></dt> 
<dd>discards any unknown field.</dd>
<dd>Default is <i>standard</i>.  </dd></dl>
<dl> 
<dt><b>index_format</b>=format_string</dt> 
<dd>Defines the way entries are displayed in the main list. This is a string containing field names enclosed between braces, with an optional width limit specified by a number (right alignment if negative) after the field name and a colon, and an arbitrary number of alternative fields (first with non empty content is to be displayed) separated by vertical bars. For instance:</dd>
</dl> <dl> 
<dt><i>{name:22}</i></dt> 
<dd>displays the <i>name</i> field with a maximal width of 22 characters.</dd> 
<dt><i>{phone:-12|workphone|mobile}</i></dt> 
<dd>displays (right aligned within a width of 13 characters), either the <i>phone</i>, <i>workphone</i> or <i>mobile</i> field, whichever being the first to be non-empty.</dd>
<dd>Default is <i>&quot; {name:22} {email:40} {phone:12|workphone|mobile}&quot;</i>  </dd></dl>
<dl> 
<dt><b>show_all_emails</b>=[true|false]</dt> 
<dd>Defines whether all email addresses for a contact are shown in the main list view. Default is true.  </dd> 
<dt><b>emailpos</b></dt> 
 
<dt><b>extra_column</b></dt> 
 
<dt><b>extra_alternative</b></dt> 
 
<dt><b>extrapos</b></dt> 
<dd>Obsoleted by <b>index_format</b>.  </dd> 
<dt><b>mutt_return_all_emails</b>=[true|false]</dt> 
<dd>Defines whether to return all email addresses matching the search criteria to a mutt query. Default is true.  </dd> 
<dt><b>print_command</b>=command</dt> 
<dd>Defines the command to used when printing the addressbook. Default is &quot;lpr&quot;.  </dd> 
<dt><b>www_command</b>=command</dt> 
<dd>Defines the command used to start the web browser to view a contact's URL. Default is &quot;lynx&quot;.  </dd> 
<dt><b>address_style</b>=[eu|uk|us]</dt> 
<dd>Defines the style of address formatting to be used when exporting as text / printing the database (European, UK, or USA). Default is European (&quot;eu&quot;).  </dd> 
<dt><b>use_ascii_only</b>=[true|false]</dt> 
<dd>This option allows you to force Abook use only ASCII characters. This option is useful if your terminal doesn't support non-ASCII characters. Default is false.  </dd> 
<dt><b>add_email_prevent_duplicates</b>=[true|false]</dt> 
<dd>Defines whether to avoid adding addresses already in data. Default is false.  </dd> 
<dt><b>sort_field</b>=field</dt> 
<dd>Defines the field to be used by the &quot;sort by field&quot; command. Default is &quot;nick&quot; (Nickname/Alias).  </dd> 
<dt><b>show_cursor</b>=[true|false]</dt> 
<dd>Defines if the cursor is visible in main display. Default is false.  </dd> 
<dt><b>use_mouse</b>=[true|false]</dt> 
<dd>Defines if navigation via the mouse is activated. Default is false. Most terminals can also inhibit ncurses mouse events at runtime by holding the Shift key (restoring mouse-selection behavior).  </dd> 
<dt><b>scroll_speed</b>=lines</dt> 
<dd>Defines the number of lines the address list is scrolled by on a mouse wheel action. This option only takes effect if use_mouse is enabled. Default is 2.  </dd> 
<dt><b>use_colors</b>=[true|false]</dt> 
<dd>Defines if the output of abook is colorized. Default is false.  </dd> 
<dt>Color settings:</dt> 
<dd><b>color_header_fg</b>=color Foreground color for header bar <p><b>color_header_bg</b>=color Background color for header bar</p> <p><b>color_footer_fg</b>=color Foreground color for footer bar</p> <p><b>color_footer_bg</b>=color Background color for footer bar</p> <p><b>color_list_even_fg</b>=color Foreground color for normal list entries with even index in the list (starting with index 0)</p> <p><b>color_list_even_bg</b>=color Background color for normal list entries with even index in the list (starting with index 0)</p> <p><b>color_list_odd_fg</b>=color Foreground color for normal list entries with odd index in the list (starting with index 0)</p> <p><b>color_list_odd_bg</b>=color Background color for normal list entries with odd index in the list (starting with index 0)</p> <p><b>color_list_header_fg</b>=color Foreground color for the list header</p> <p><b>color_list_header_bg</b>=color Background color for the list header</p> <p><b>color_list_highlight_fg</b>=color Foreground color for highlighted list entries</p> <p><b>color_list_highlight_bg</b>=color Background color for highlighted list entries</p> <p><b>color_tab_border_fg</b>=color Foreground color for tab borders on details page</p> <p><b>color_tab_border_bg</b>=color Background color for tab borders on details page</p> <p><b>color_tab_label_fg</b>=color Foreground color for tab labes on details page</p> <p><b>color_tab_label_bg</b>=color Background color for tab labes on details page</p> <p><b>color_field_name_fg</b>=color Foreground color for field names on details page</p> <p><b>color_field_name_bg</b>=color Background color for field names on details page</p> <p><b>color_field_value_fg</b>=color Foreground color for field values on details page</p> <p><b>color_field_value_bg</b>=color Background color for field values on details page</p> <p>Where <b>color</b> can be: default, black, red, green, yellow, blue, magenta, cyan, white</p>    </dd>
</dl> <h2>SAMPLE CONFIGURATION FILE</h2>
<pre># sample abook configuration file
#
# Declare a few custom fields
field pager = Pager
field address_lines = Address, list
field birthday = Birthday, date
# Define how fields should be displayed in tabs
view CONTACT = name, email
view ADDRESS = address_lines, city, state, zip, country
view PHONE = phone, workphone, pager, mobile, fax
view OTHER = url, birthday
# Preserve any unknown field while loading an abook database
set preserve_fields=all
# Automatically save database on exit
set autosave=true
# Format of entries lines in list
set index_format=&quot; {name:22} {email:40} {phone:12|workphone|mobile}&quot;
# Show all email addresses in list
set show_all_emails=true
# Command used to start mutt
set mutt_command=mutt
# Return all email addresses to a mutt query
set mutt_return_all_emails=true
# Command used to print
set print_command=lpr
# Command used to start the web browser
set www_command=lynx
# Address style [eu|us|uk]
set address_style=eu
# Use ASCII characters only
set use_ascii_only=false
# Prevent double entry
set add_email_prevent_duplicates=false
# Field to be used with &quot;sort by field&quot; command
set sort_field=nick
# Show cursor in main display
set show_cursor=false
</pre>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-abook/">abook</a></b>(1).</p> <h2>AUTHORS</h2>
<p>This manual page was written by Alan Ford &lt;alan@whirlnet.co.uk&gt; and expanded by Cedric Duval &lt;cedricduval@free.fr&gt;.</p>
<p><b>abook</b> was written by Jaakko Heinonen &lt;jheinonen@users.sourceforge.net&gt;</p>

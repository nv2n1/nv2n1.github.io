---
title: "Term::Choose(3)"
name: "term-choose"
section: "3"
letter: "t"
url: "/docs/linux/man/3-term-choose/"
description: "Term::Choose – Choose items from a list interactively."
---

<p>Term::Choose – Choose items from a list interactively.</p> <h2>VERSION</h2>
<p>Version 1.782</p> <h2>SYNOPSIS</h2>
<p>Functional interface:</p><pre><code>    use Term::Choose qw( choose );
    my $array_ref = [ qw( one two three four five ) ];
    my $choice = choose( $array_ref );                            # single choice
    print "$choice\n";
    my @choices = choose( [ 1 .. 100 ], { alignment =&gt; 1 } );     # multiple choice
    print "@choices\n";
    choose( [ 'Press ENTER to continue' ], { prompt =&gt; '' } );    # no choice</code></pre><p>Object-oriented interface:</p><pre><code>    use Term::Choose;
    my $array_ref = [ qw( one two three four five ) ];
    my $new = Term::Choose-&gt;new();
    my $choice = $new-&gt;choose( $array_ref );                       # single choice
    print "$choice\n";
    my @choices = $new-&gt;choose( [ 1 .. 100 ] );                    # multiple choice
    print "@choices\n";
    my $stopp = Term::Choose-&gt;new( { prompt =&gt; '' } );
    $stopp-&gt;choose( [ 'Press ENTER to continue' ] );               # no choice</code></pre><h2>DESCRIPTION</h2>
<p>Choose interactively from a list of items.</p>
<p>&quot;Term::Choose&quot; provides a functional interface (&quot;SUBROUTINES&quot;) and an object-oriented interface (&quot;METHODS&quot;).</p> <h2>EXPORT</h2>
<p>Nothing by default.</p>

<pre>    use Term::Choose qw( choose );
</pre> <h2>METHODS</h2> <h3>new</h3>
<pre>    $new = Term::Choose-&gt;new( \%options );
</pre>
<p>This constructor returns a new &quot;Term::Choose&quot; object.</p>
<p>To set the different options it can be passed a reference to a hash as an optional argument.</p>
<p>For detailed information about the options see &quot;OPTIONS&quot;.</p> <h3>choose</h3>
<p>The method &quot;choose&quot; allows the user to choose from a list.</p>
<p>The first argument is an array reference which holds the list of the available choices.</p>
<p>As a second and optional argument it can be passed a reference to a hash where the keys are the option names and the values the option values.</p>
<p>Options set with &quot;choose&quot; overwrite options set with &quot;new&quot;. Before leaving &quot;choose&quot; restores the overwritten options.</p>

<pre>    $choice = $new-&gt;choose( $array_ref, \%options );
    @choices= $new-&gt;choose( $array_ref, \%options );
              $new-&gt;choose( $array_ref, \%options );
</pre>
<p>When in the documentation is mentioned &quot;array&quot; or &quot;list&quot; or &quot;elements&quot; or &quot;items&quot; (of the array/list) than these refer to this array passed as a reference as the first argument.</p>
<p>For more information how to use &quot;choose&quot; and its return values see &quot;USAGE AND RETURN VALUES&quot;.</p> <h2>SUBROUTINES</h2> <h3>choose</h3>
<p>The function &quot;choose&quot; allows the user to choose from a list. It takes the same arguments as the method &quot;choose&quot;.</p>

<pre>    $choice = choose( $array_ref, \%options );
    @choices= choose( $array_ref, \%options );
              choose( $array_ref, \%options );
</pre>
<p>See the &quot;OPTIONS&quot; section for more details about the different options and how to set them.</p>
<p>See also the following section &quot;USAGE AND RETURN VALUES&quot;.</p> <h2>USAGE AND RETURN VALUES</h2>
<ul> <li>If &quot;choose&quot; is called in a <i>scalar context</i>, the user can choose an item by using the &quot;Keys to move around&quot; and confirming with &quot;Return&quot;. <p>&quot;choose&quot; then returns the chosen item.</p> </li> <li>If &quot;choose&quot; is called in an <i>list context</i>, the user can also mark an item with the &quot;SpaceBar&quot;. <p>&quot;choose&quot; then returns - when &quot;Return&quot; is pressed - the list of marked items (including the highlighted item if the option <i>include_highlighted</i> is set to 1).</p> <p>In <i>list context</i> &quot;Ctrl-SpaceBar&quot; (or &quot;Ctrl-@&quot;) inverts the choices: marked items are unmarked and unmarked items are marked.</p> </li> <li>If &quot;choose&quot; is called in an <i>void context</i>, the user can move around but mark nothing; the output shown by &quot;choose&quot; can be closed with &quot;Return&quot;. <p>Called in void context &quot;choose&quot; returns nothing.</p> <p>If the first argument refers to an empty array, &quot;choose&quot; returns nothing.</p> </li>
</ul>
<p>If the items of the list don't fit on the screen, the user can scroll to the next (previous) page(s).</p>
<p>If the window size is changed, then as soon as the user enters a keystroke &quot;choose&quot; rewrites the screen.</p>
<p>&quot;choose&quot; returns &quot;undef&quot; or an empty list in list context if the &quot;q&quot; key (or &quot;Ctrl-Q&quot;) is pressed.</p>
<p>If the <i>mouse</i> mode is enabled, an item can be chosen with the left mouse key, in list context the right mouse key can be used instead the &quot;SpaceBar&quot; key.</p>
<p>Pressing the &quot;Ctrl-F&quot; allows one to enter a regular expression so that only the items that match the regular expression are displayed. When going back to the unfiltered menu (&quot;Enter&quot;) the item highlighted in the filtered menu keeps the highlighting. Also (in <i>list context</i>) marked items retain there markings. The Perl function &quot;readline&quot; is used to read the regular expression if Term::Form::ReadLine is not available. See option <i>search</i>.</p> <h3>Keys to move around</h3>
<ul> <li>the &quot;Arrow&quot; keys (or the &quot;h,j,k,l&quot; keys) to move up and down or to move to the right and to the left,</li> <li>the &quot;Tab&quot; key (or &quot;Ctrl-I&quot;) to move forward, the &quot;BackSpace&quot; key (or &quot;Ctrl-H&quot; or &quot;Shift-Tab&quot;) to move backward,</li> <li>the &quot;PageUp&quot; key (or &quot;Ctrl-P&quot;) to go to the previous page, the &quot;PageDown&quot; key (or &quot;Ctrl-N&quot;) to go to the next page,</li> <li>the &quot;Insert&quot; key to go back 10 pages, the &quot;Delete&quot; key to go forward 10 pages,</li> <li>the &quot;Home&quot; key (or &quot;Ctrl-A&quot;) to jump to the beginning of the list, the &quot;End&quot; key (or &quot;Ctrl-E&quot;) to jump to the end of the list.</li>
</ul> <h3>Modifications for the output</h3>
<p>For the output on the screen the array elements are modified.</p>
<p>All the modifications are made on a copy of the original array so &quot;choose&quot; returns the chosen elements as they were passed to the function without modifications.</p>
<p>Modifications:</p>
<ul> <li>If an element is not defined the value from the option <i>undef</i> is assigned to the element.</li> <li>If an element holds an empty string the value from the option <i>empty</i> is assigned to the element.</li> <li>Tab characters in elements are replaces with a space.  <pre>    $element =~ s/\t/ /g;
    </pre> </li> <li>Vertical spaces in elements are squashed to two spaces.  <pre>    $element =~ s/\v+/\ \ /g;
    </pre> </li> <li>Code points from the ranges of control, surrogate and noncharacter are removed.  <pre>    $element =~ s/[\p{Cc}\p{Noncharacter_Code_Point}\p{Cs}]//g;
    </pre> </li> <li>If the length of an element is greater than the width of the screen the element is cut and at the end of the string are added three dots.</li>
</ul> <h2>OPTIONS</h2>
<p>Options which expect a number as their value expect integers.</p>
<p><i>alignment</i></p>
<p>0 - elements ordered in columns are aligned to the left (default)</p>
<p>1 - elements ordered in columns are aligned to the right</p>
<p>2 - elements ordered in columns are centered</p>
<p><i>beep</i></p>
<p>0 - off (default)</p>
<p>1 - on</p>
<p><i>bottom_text</i></p>
<p>Expects as its value a string. If set, the text is printed below the menu.</p>
<p>(default: not set)</p>
<p><i>clear_screen</i></p>
<p>0 - off (default)</p>
<p>1 - clears the screen before printing the choices</p>
<p><i>codepage_mapping</i></p>
<p>This option has only meaning if the operating system is MSWin32.</p>
<p>If the OS is MSWin32, Win32::Console::ANSI is used. By default &quot;Win32::Console::ANSI&quot; converts the characters from Windows code page to DOS code page (the so-called ANSI to OEM conversion). This conversation is disabled by default in &quot;Term::Choose&quot; but one can enable it by setting this option.</p>
<p>Setting this option to 1 enables the codepage mapping offered by Win32::Console::ANSI.</p>
<p>0 - disable automatic codepage mapping (default)</p>
<p>1 - keep automatic codepage mapping</p>
<p><i>color</i></p>
<p>Enable the support for ANSI SGR escape sequences.</p>
<p>0 - off (default)</p>
<p>1 - enabled but the current selected element is not colored.</p>
<p>2 - enabled</p>
<p><i>default</i></p>
<p>With the option <i>default</i> it can be selected an element, which will be highlighted as the default instead of the first element.</p>
<p><i>default</i> expects a zero indexed value, so e.g. to highlight the third element the value would be <i>2</i>.</p>
<p>If the passed value is greater than the index of the last array element the first element is highlighted.</p>
<p>Allowed values: 0 or greater</p>
<p>(default: undefined)</p>
<p><i>empty</i></p>
<p>Sets the string displayed on the screen instead an empty string.</p>
<p>(default: &quot;&lt;empty&gt;&quot;)</p>
<p><i>footer</i></p>
<p>Add a string in the bottom line.</p>
<p>If a footer string is passed with this option, the option <i>page</i> is automatically set to 2.</p>
<p>(default: undefined)</p>
<p><i>hide_cursor</i></p>
<p>0 - keep the terminals highlighting of the cursor position</p>
<p>1 - hide the terminals highlighting of the cursor position (default)</p>
<p><i>info</i></p>
<p>Expects as its value a string. The info text is printed above the prompt string.</p>
<p>(default: not set)</p>
<p><i>index</i></p>
<p>0 - off (default)</p>
<p>1 - return the index of the chosen element instead of the chosen element respective the indices of the chosen elements instead of the chosen elements.</p>
<p><i>keep</i></p>
<p><i>keep</i> prevents that all the terminal rows are used by the prompt lines.</p>
<p>Setting <i>keep</i> ensures that at least <i>keep</i> terminal rows are available for printing list rows.</p>
<p>If the terminal height is less than <i>keep</i>, <i>keep</i> is set to the terminal height.</p>
<p>If <i>max_height</i> is set to a value less than <i>keep</i>, <i>keep</i> is set to <i>max_height</i>.</p>
<p>Allowed values: 1 or greater</p>
<p>(default: 5)</p>
<p><i>layout</i></p>
<ul> <li>0 - layout off  <pre> .----------------------.   .----------------------.   .----------------------.   .----------------------.
 | .. .. .. .. .. .. .. |   | .. .. .. .. .. .. .. |   | .. .. .. .. .. .. .. |   | .. .. .. .. .. .. .. |
 |                      |   | .. .. .. .. .. .. .. |   | .. .. .. .. .. .. .. |   | .. .. .. .. .. .. .. |
 |                      |   |                      |   | .. .. .. .. ..       |   | .. .. .. .. .. .. .. |
 |                      |   |                      |   |                      |   | .. .. .. .. .. .. .. |
 |                      |   |                      |   |                      |   | .. .. .. .. .. .. .. |
 |                      |   |                      |   |                      |   | .. .. .. .. .. .. .. |
 '----------------------'   '----------------------'   '----------------------'   '----------------------'
    </pre> </li> <li>1 - default  <pre> .----------------------.   .----------------------.   .----------------------.   .----------------------.
 | .. .. .. .. .. .. .. |   | .. .. .. .. ..       |   | .. .. .. .. .. ..    |   | .. .. .. .. .. .. .. |
 |                      |   | .. .. .. .. ..       |   | .. .. .. .. .. ..    |   | .. .. .. .. .. .. .. |
 |                      |   | .. ..                |   | .. .. .. .. .. ..    |   | .. .. .. .. .. .. .. |
 |                      |   |                      |   | .. .. .. .. .. ..    |   | .. .. .. .. .. .. .. |
 |                      |   |                      |   | .. .. ..             |   | .. .. .. .. .. .. .. |
 |                      |   |                      |   |                      |   | .. .. .. .. .. .. .. |
 '----------------------'   '----------------------'   '----------------------'   '----------------------'
    </pre> <p>2 - all in a single column</p>  <pre> .----------------------.   .----------------------.   .----------------------.   .----------------------.
 | ..                   |   | ..                   |   | ..                   |   | ..                   |
 | ..                   |   | ..                   |   | ..                   |   | ..                   |
 | ..                   |   | ..                   |   | ..                   |   | ..                   |
 |                      |   | ..                   |   | ..                   |   | ..                   |
 |                      |   |                      |   | ..                   |   | ..                   |
 |                      |   |                      |   |                      |   | ..                   |
 '----------------------'   '----------------------'   '----------------------'   '----------------------'
    </pre> </li>
</ul>
<p>If <i>layout</i> is set to 0 or 1 and the unformatted list items fit in one row, the list items are placed in one row without column formatting. This behavior can be disabled by setting <i>max_cols</i>.</p>
<p><i>ll</i></p>
<p>If all elements have the same length, the length can be passed with this option. &quot;choose&quot; then doesn't calculate the length of the longest element itself but uses the passed value. <i>length</i> refers here to the number of print columns the element will use on the terminal.</p>
<p>If <i>ll</i> is set, &quot;choose&quot; returns always the index(es) of the chosen item(s) regardless of how <i>index</i> is set.</p>
<p>Undefined list elements are not allowed.</p>
<p>The replacements described in &quot;Modifications for the output&quot; are not applied. If elements contain unsupported characters the output might break.</p>
<p>If <i>ll</i> is set to a value less than the length of the elements, the output could break.</p>
<p>If <i>ll</i> is set and the window size has changed, choose returns immediately -1.</p>
<p>Allowed values: 1 or greater</p>
<p>(default: undefined)</p>
<p><i>margin</i></p>
<p>The option <i>margin</i> allows one to set a margin on all four sides.</p>
<p><i>margin</i> expects a reference to an array with four elements in the following order:</p>
<p>- top margin (number of terminal lines)</p>
<p>- right margin (number of terminal columns)</p>
<p>- bottom margin (number of terminal lines)</p>
<p>- left margin (number of terminal columns)</p>
<p>See also &quot;tabs_info&quot;, &quot;tabs_prompt&quot; and &quot;tabs_bottom_text&quot;.</p>
<p>Allowed values: 0 or greater. Elements beyond the fourth are ignored.</p>
<p>(default: undefined)</p>
<p><i>max_cols</i></p>
<p>Limit the number of columns to <i>max_cols</i>.</p>
<p><i>layout</i> set to 2 has always one column.</p>
<p>Allowed values: 1 or greater</p>
<p>(default: undefined)</p>
<p><i>max_height</i></p>
<p>If defined sets the maximal number of rows used for printing list items.</p>
<p>If the available height is less than <i>max_height</i> then <i>max_height</i> is set to the available height.</p>
<p>Height in this context means print rows.</p>
<p><i>max_height</i> overwrites <i>keep</i> if <i>max_height</i> is set to a value less than <i>keep</i>.</p>
<p>Allowed values: 2 or greater</p>
<p>(default: undefined)</p>
<p><i>max_width</i></p>
<p>If defined, sets the maximal output width to <i>max_width</i> if the terminal width is greater than <i>max_width</i>.</p>
<p>To prevent the &quot;auto-format&quot; to use a width less than <i>max_width</i> set <i>layout</i> to 0.</p>
<p>Width refers here to the number of print columns.</p>
<p>Allowed values: 2 or greater</p>
<p>(default: undefined)</p>
<p><i>mouse</i></p>
<p>0 - off (default)</p>
<p>1 - on. Enables the Any-Event-Mouse-Mode (1003) and the Extended-SGR-Mouse-Mode (1006).</p>
<p>If the option <i>mouse</i> is enabled layers for &quot;STDIN&quot; are changed. Then before leaving &quot;choose&quot; as a cleanup &quot;STDIN&quot; is marked as &quot;UTF-8&quot; with :encoding(UTF-8). This doesn't apply if the OS is MSWin32.</p>
<p>If the OS is MSWin32 the mouse is enabled with the help of Win32::Console.</p>
<p><i>order</i></p>
<p>If the output has more than one row and more than one column:</p>
<p>0 - elements are ordered horizontally</p>
<p>1 - elements are ordered vertically (default)</p>
<p>Default may change in a future release.</p>
<p><i>pad</i></p>
<p>Sets the number of whitespaces between columns. (default: 2)</p>
<p>Allowed values: 0 or greater</p>
<p><i>page</i></p>
<p>0 - off</p>
<p>1 - print the page number on the bottom of the screen. If all the choices fit into one page, the page number is not displayed. (default)</p>
<p>2 - the page number is always displayed even with only one page. Setting <i>page</i> to 2 automatically enables the option &quot;clear_screen&quot;.</p>
<p><i>prompt</i></p>
<p>If <i>prompt</i> is undefined, a default prompt-string will be shown.</p>
<p>If the <i>prompt</i> value is an empty string (&quot;&quot;), no prompt-line will be shown.</p>
<p>default in list and scalar context: &quot;Your choice:&quot;</p>
<p>default in void context: &quot;Close with ENTER&quot;</p>
<p><i>search</i></p>
<p>Set the behavior of &quot;Ctrl-F&quot;.</p>
<p>0 - off</p>
<p>1 - case-insensitive search (default)</p>
<p>2 - case-sensitive search</p>
<p><i>skip_items</i></p>
<p>When navigating through the list, the elements that match the regex pattern passed with this option will be skipped.</p>
<p>In list context: these elements cannot be marked.</p>
<p>Expected value: a regex quoted with the &quot;qr&quot; operator.</p>
<p>(default: undefined)</p>
<p><i>tabs_bottom_text</i></p>
<p>Expects a reference to an array with one to five elements:</p>
<p>- The 1st element (initial tab) specifies the number of spaces inserted at the beginning of paragraphs.</p>
<p>- The 2nd element (subsequent tab) specifies the number of spaces inserted at the beginning of wrapped lines (excluding paragraph starts).</p>
<p>- The 3rd element specifies the number of spaces used as the left margin.</p>
<p>- The 4th element specifies the number of spaces used as the right margin.</p>
<p>- The 5th element specifies the maximum output width.</p>
<p>Allowed values:</p>
<p>- For the first four elements: 0 or greater</p>
<p>- For the fifth element: 2 or greater</p>
<p>If <i>tabs_bottom_text</i> is not defined:</p>
<p>- If <i>margin</i> is defined, its values are used for the left and right margins.</p>
<p>- If <i>max_width</i> is defined, it is used as the maximum output width.</p>
<p><i>tabs_info</i></p>
<p>Works the same way as &quot;tabs_bottom_text&quot;.</p>
<p><i>tabs_prompt</i></p>
<p>Works the same way as &quot;tabs_bottom_text&quot;.</p>
<p><i>undef</i></p>
<p>Sets the string displayed on the screen instead an undefined element.</p>
<p>default: &quot;&lt;undef&gt;&quot;</p> <h3>Options List Context</h3>
<p><i>include_highlighted</i></p>
<p>In list context when &quot;Return&quot; is pressed</p>
<p>0 - &quot;choose&quot; returns the items marked with the &quot;SpaceBar&quot;. (default)</p>
<p>1 - &quot;choose&quot; returns the items marked with the &quot;SpaceBar&quot; plus the highlighted item.</p>
<p>2 - &quot;choose&quot; returns the items marked with the &quot;SpaceBar&quot;. If no items are marked with the &quot;SpaceBar&quot;, the highlighted item is returned.</p>
<p><i>mark</i></p>
<p><i>mark</i> expects as its value a reference to an array. The elements of the array are list indexes. &quot;choose&quot; preselects the list-elements correlating to these indexes.</p>
<p>Elements greater than the last index of the list are ignored.</p>
<p>This option has only meaning in list context.</p>
<p>(default: undefined)</p>
<p><i>meta_items</i></p>
<p><i>meta_items</i> expects as its value a reference to an array. The elements of the array are list indexes. These elements can not be marked with the &quot;SpaceBar&quot; or with the right mouse key but if one of these elements is the highlighted item it is added to the chosen items when &quot;Return&quot; is pressed.</p>
<p>Elements greater than the last index of the list are ignored.</p>
<p>This option has only meaning in list context.</p>
<p>(default: undefined)</p>
<p><i>no_spacebar</i></p>
<p><i>no_spacebar</i> expects as its value a reference to an array. The elements of the array are indexes of the list which should not be markable with the &quot;SpaceBar&quot; or with the right mouse key.</p>
<p>If an element is preselected with the option <i>mark</i> and also marked as not selectable with the option <i>no_spacebar</i>, the user can not remove the preselection of this element.</p>
<p><i>no_spacebar</i> elements greater than the last index of the list are ignored.</p>
<p>This option has only meaning in list context.</p>
<p>(default: undefined)</p> <h2>ERROR HANDLING</h2> <h3>croak</h3>
<p>&quot;new|choose&quot; croaks if passed invalid arguments.</p> <h3>carp</h3>
<p>If pressing a key results in an undefined value &quot;choose&quot; carps with &quot;EOT: $!&quot; and returns <i>undef</i> or an empty list in list context.</p> <h2>REQUIREMENTS</h2> <h3>Perl version</h3>
<p>Requires Perl version 5.10.1 or higher.</p> <h3>Optional modules</h3>
<p><i>Term::Choose::LineFold::XS</i></p>
<p>If Term::Choose::LineFold::XS is installed, its functions will be used automatically in place of the pure-Perl implementations, providing faster performance. &quot;Term::Choose::LineFold::XS&quot; requires Perl version 5.16.0 or higher.</p>
<p><i>Term::ReadKey</i></p>
<p>If Term::ReadKey is available, &quot;ReadKey&quot; is used to read the user input and &quot;GetTerminalSize&quot; to get the terminal size. Without &quot;Term::ReadKey&quot;, &quot;getc&quot; is used to read the input and &quot;stty size&quot; to get the terminal size.</p>
<p>If the OS is MSWin32, it is used Win32::Console to read the user input and to get the terminal size.</p> <h3>Decoded strings</h3>
<p>&quot;choose&quot; expects decoded strings as array elements.</p> <h3>Encoding layer for STDOUT</h3>
<p>For a correct output it is required an appropriate encoding layer for STDOUT matching the terminal's character set.</p> <h3>Monospaced font</h3>
<p>It is required a terminal that uses a monospaced font which supports the printed characters.</p> <h3>Minimum terminal size</h3>
<p>The minimum terminal size is 4 x 2.</p> <h3>Ambiguous width characters</h3>
<p>By default ambiguous width characters are treated as half width. If the environment variable &quot;TC_AMBIGUOUS_WIDTH_IS_WIDE&quot; is set to a true value, ambiguous width characters are treated as full width.</p>
<p>The support for the old variable name &quot;TC_AMBIGUOUS_WIDE&quot; will be removed.</p> <h3>Escape sequences</h3>
<p>By default &quot;Term::Choose&quot; uses &quot;tput&quot; to get the appropriate escape sequences. If the environment variable &quot;TC_ANSI_ESCAPES&quot; is set to a true value, hardcoded ANSI escape sequences are used directly without calling &quot;tput&quot;.</p>
<p>The escape sequences to enable the <i>mouse</i> mode are always hardcoded.</p> <h3>Other environment variables</h3>
<p>If the environment variable &quot;TC_RESET_AUTO_UP&quot; existed when calling &quot;choose&quot;: &quot;TC_RESET_AUTO_UP&quot; is set to 0 if the &quot;LINE_FEED&quot;/&quot;CARRIAGE_RETURN&quot; key was the only key pressed and &quot;TC_RESET_AUTO_UP&quot; is set to 1 if other keys than &quot;LINE_FEED&quot;/&quot;CARRIAGE_RETURN&quot; were also pressed.</p> <h3>MSWin32</h3>
<p>If the OS is MSWin32 Win32::Console and Win32::Console::ANSI with ANSI escape sequences are used. See also &quot;codepage_mapping&quot;.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Term::Choose
</pre> <h2>AUTHOR</h2>
<p>Matthäus Kiem &lt;cuer2s@gmail.com&gt;</p> <h2>CREDITS</h2>
<p>Based on the &quot;choose&quot; function from the Term::Clui module.</p>
<p>Thanks to the Perl-Community.de &lt;http://www.perl-community.de&gt; and the people form stackoverflow &lt;http://stackoverflow.com&gt; for the help.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (C) 2012-2026 Matthäus Kiem.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For details, see the full text of the licenses in the file LICENSE.</p>

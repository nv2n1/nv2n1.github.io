---
title: "kitten-hints(1)"
name: "kitten-hints"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kitten-hints/"
description: "kitten-hints – Select text from screen with keyboard"
---

<p>kitten-hints - Select text from screen with keyboard</p> <h2>Overview</h2>
<p><i>kitty</i> has a <i>hints mode</i> to select and act on arbitrary text snippets currently visible on the screen. For example, you can press <b>ctrl+shift+e</b> to choose any URL visible on the screen and then open it using your default web browser.</p> <p>URL hints mode (images not supported)</p><p>Similarly, you can press <b>ctrl+shift+p&gt;f</b> to select anything that looks like a path or filename and then insert it into the terminal, very useful for picking files from the output of a <b>git</b> or <b>ls</b> command and adding them to the command line for the next command.</p>
<p>You can also press <b>ctrl+shift+p&gt;n</b> to select anything that looks like a path or filename followed by a colon and a line number and open the file in your default editor at the specified line number (opening at line number will work only if your editor supports the +linenum command line syntax or is a &quot;known&quot; editor). The patterns and editor to be used can be modified using options passed to the kitten. For example:</p> 
<pre>map ctrl+g kitten hints --type=linenum --linenum-action=tab nvim +{line} {path}
</pre>
<p>will open the selected file in a new tab inside Neovim &lt;https://neovim.io/&gt; when you press <b>Ctrl</b>+<b>G</b>.</p>
<p>Pressing <b>ctrl+shift+p&gt;y</b> will open hyperlinks, i.e. a URL that has been marked as such by the program running in the terminal, for example, by <b>ls --hyperlink=auto</b>. If <b>ls</b> comes with your OS does not support hyperlink, you may need to install GNU Coreutils &lt;https://www.gnu.org/software/coreutils/&gt;.</p>
<p>You can also customize what actions are taken for different types of URLs.</p>
<p><b>Note:</b></p> <p>If there are more hints than letters, hints will use multiple letters. In this case, when you press the first letter, only hints starting with that letter are displayed. Pressing the second letter will select that hint or press <b>Enter</b> or <b>Space</b> to select the empty hint.</p><p>For mouse lovers, the hints kitten also allows you to click on any matched text to select it instead of typing the hint character.</p>
<p>The hints kitten is very powerful to see more detailed help on its various options and modes of operation, see below. You can use these options to create mappings in <b>kitty.conf</b> to select various different text snippets. See <b>insert_selected_path</b> for examples.</p> <h2>Completely customizing the matching and actions of the kitten</h2>
<p>The hints kitten supports writing simple Python scripts that can be used to completely customize how it finds matches and what happens when a match is selected. This allows the hints kitten to provide the user interface, while you can provide the logic for finding matches and performing actions on them. This is best illustrated with an example. Create the file <b>custom-hints.py</b> in the kitty config directory with the following contents:</p> 
<pre>import re
def mark(text, args, Mark, extra_cli_args, *a):
    # This function is responsible for finding all
    # matching text. extra_cli_args are any extra arguments
    # passed on the command line when invoking the kitten.
    # We mark all individual word for potential selection
    for idx, m in enumerate(re.finditer(r'\w+', text)):
        start, end = m.span()
        mark_text = text[start:end].replace('\n', '').replace('\0', '')
        # The empty dictionary below will be available as groupdicts
        # in handle_result() and can contain string keys and arbitrary JSON
        # serializable values.
        yield Mark(idx, start, end, mark_text, {})
def handle_result(args, data, target_window_id, boss, extra_cli_args, *a):
    # This function is responsible for performing some
    # action on the selected text.
    # matches is a list of the selected entries and groupdicts contains
    # the arbitrary data associated with each entry in mark() above
    matches, groupdicts = [], []
    for m, g in zip(data['match'], data['groupdicts']):
        if m:
            matches.append(m), groupdicts.append(g)
    for word, match_data in zip(matches, groupdicts):
        # Lookup the word in a dictionary, the open_url function
        # will open the provided url in the system browser
        boss.open_url(f'https://www.google.com/search?q=define:{word}')
</pre>
<p>Now run kitty with:</p> 
<pre>kitty -o 'map f1 kitten hints --customize-processing custom-hints.py'
</pre>
<p>When you press the <b>F1</b> key you will be able to select a word to look it up in the Google dictionary.</p> <h2>Source code for hints</h2>
<p>The source code for this kitten is available on GitHub &lt;https://github.com/kovidgoyal/kitty/tree/master/kittens/hints&gt;.</p> <h2>Command line interface</h2> 
<pre>kitten hints [options]
</pre>
<p>Select text from the screen using the keyboard. Defaults to searching for URLs.</p> <h3>Options</h3> <dl> 
<dt><b>--program &lt;PROGRAM&gt;</b></dt> 
<dd>What program to use to open matched text. Defaults to the default open program for the operating system. Various special values are supported:</dd>
</dl> <dl> 
<dt><b><b>-</b></b></dt> 
<dd>paste the match into the terminal window.</dd> 
<dt><b><b>@</b></b></dt> 
<dd>copy the match to the clipboard</dd> 
<dt><b><b>*</b></b></dt> 
<dd>copy the match to the primary selection (on systems that support primary selections)</dd> 
<dt><b><b>@NAME</b></b></dt> 
<dd>copy the match to the specified buffer, e.g. <b>@a</b></dd> 
<dt><b><b>default</b></b></dt> 
<dd>run the default open program. Note that when using the hyperlink <b>--type</b> the default is to use the kitty hyperlink handling facilities.</dd> 
<dt><b><b>launch</b></b></dt> 
<dd>run The launch command to open the program in a new kitty tab, window, overlay, etc. For example:</dd>
</dl> 
<pre>--program &quot;launch --type=tab vim&quot;
</pre>
<p>Can be specified multiple times to run multiple programs.</p><dl> 
<dt><b>--type &lt;TYPE&gt;</b></dt> 
<dd>The type of text to search for. A value of <b>linenum</b> is special, it looks for error messages using the pattern specified with <b>--regex</b>, which must have the named groups: <b>path</b> and <b>line</b>. If not specified, will look for <b>path:line</b>. The <b>--linenum-action</b> option controls where to display the selected error message, other options are ignored. Default: <b>url</b> Choices: <b>hash</b>, <b>hyperlink</b>, <b>ip</b>, <b>line</b>, <b>linenum</b>, <b>path</b>, <b>regex</b>, <b>url</b>, <b>word</b></dd>
</dl><dl> 
<dt><b>--regex &lt;REGEX&gt;</b></dt> 
<dd>The regular expression to use when option <b>--type</b> is set to <b>regex</b>, in Perl 5 syntax. If you specify a numbered group in the regular expression, only the group will be matched. This allows you to match text ignoring a prefix/suffix, as needed. The default expression matches lines. To match text over multiple lines, things get a little tricky, as line endings are a sequence of zero or more null bytes followed by either a carriage return or a newline character. To have a pattern match over line endings you will need to match the character set <b>[\0\r\n]</b>. The newlines and null bytes are automatically stripped from the returned text. If you specify named groups and a <b>--program</b>, then the program will be passed arguments corresponding to each named group of the form <b>key=value</b>. Default: <b>(?m)^\s*(.+?)\s*$</b></dd>
</dl><dl> 
<dt><b>--linenum-action &lt;LINENUM_ACTION&gt;</b></dt> 
<dd>Where to perform the action on matched errors. <b>self</b> means the current window, <b>window</b> a new kitty window, <b>tab</b> a new tab, <b>os_window</b> a new OS window and <b>background</b> run in the background. <b>remote-control</b> is like background but the program can use kitty remote control without needing to turn on remote control globally. The actual action is whatever arguments are provided to the kitten, for example: <b>kitten hints --type=linenum --linenum-action=tab vim +{line} {path}</b> will open the matched path at the matched line number in vim in a new kitty tab. Note that in order to use <b>--program</b> to copy or paste the provided arguments, you need to use the special value <b>self</b>. Default: <b>self</b> Choices: <b>background</b>, <b>os_window</b>, <b>remote-control</b>, <b>self</b>, <b>tab</b>, <b>window</b></dd>
</dl><dl> 
<dt><b>--url-prefixes &lt;URL_PREFIXES&gt;</b></dt> 
<dd>Comma separated list of recognized URL prefixes. Defaults to the list of prefixes defined by the <b>url_prefixes</b> option in <b>kitty.conf</b>. Default: <b>default</b></dd>
</dl><dl> 
<dt><b>--url-excluded-characters &lt;URL_EXCLUDED_CHARACTERS&gt;</b></dt> 
<dd>Characters to exclude when matching URLs. Defaults to the list of characters defined by the <b>url_excluded_characters</b> option in <b>kitty.conf</b>. The syntax for this option is the same as for <b>url_excluded_characters</b>. Default: <b>default</b></dd>
</dl><dl> 
<dt><b>--word-characters &lt;WORD_CHARACTERS&gt;</b></dt> 
<dd>Characters to consider as part of a word. In addition, all characters marked as alphanumeric in the Unicode database will be considered as word characters. Defaults to the <b>select_by_word_characters</b> option from <b>kitty.conf</b>.</dd>
</dl><dl> 
<dt><b>--minimum-match-length &lt;MINIMUM_MATCH_LENGTH&gt;</b></dt> 
<dd>The minimum number of characters to consider a match. Default: <b>3</b></dd>
</dl><dl> 
<dt><b>--multiple [=no]</b></dt> 
<dd>Select multiple matches and perform the action on all of them together at the end. In this mode, press <b>Esc</b> to finish selecting.</dd>
</dl><dl> 
<dt><b>--multiple-joiner &lt;MULTIPLE_JOINER&gt;</b></dt> 
<dd>String for joining multiple selections when copying to the clipboard or inserting into the terminal. The special values are: <b>space</b> - a space character, <b>newline</b> - a newline, <b>empty</b> - an empty joiner, <b>json</b> - a JSON serialized list, <b>auto</b> - an automatic choice, based on the type of text being selected. In addition, integers are interpreted as zero-based indices into the list of selections. You can use <b>0</b> for the first selection and <b>-1</b> for the last. Default: <b>auto</b></dd>
</dl><dl> 
<dt><b>--add-trailing-space &lt;ADD_TRAILING_SPACE&gt;</b></dt> 
<dd>Add trailing space after matched text. Defaults to <b>auto</b>, which adds the space when used together with <b>--multiple</b>. Default: <b>auto</b> Choices: <b>always</b>, <b>auto</b>, <b>never</b></dd>
</dl><dl> 
<dt><b>--hints-offset &lt;HINTS_OFFSET&gt;</b></dt> 
<dd>The offset (from zero) at which to start hint numbering. Note that only numbers greater than or equal to zero are respected. Default: <b>1</b></dd>
</dl><dl> 
<dt><b>--prefix-free [=no]</b></dt> 
<dd>Generate hints such that no hint is a prefix of another. For example, with alphabet &quot;abc&quot; and 4 matches, hints are &quot;b&quot;, &quot;c&quot;, &quot;aa&quot;, &quot;ab&quot;, instead of &quot;a&quot;, &quot;b&quot;, &quot;c&quot;, &quot;aa&quot; (where &quot;a&quot; prefixes &quot;aa&quot;). This works by applying a dynamic offset large enough so that the hints are prefix-free. When combined with a <b>--hints-offset</b> greater than 0, the effective offset is whichever is larger.</dd>
</dl><dl> 
<dt><b>--alphabet &lt;ALPHABET&gt;</b></dt> 
<dd>The list of characters to use for hints. The default is to use numbers and lowercase English alphabets. Specify your preference as a string of characters. Note that you need to specify the <b>--hints-offset</b> as zero to use the first character to highlight the first match, otherwise it will start with the second character by default.</dd>
</dl><dl> 
<dt><b>--ascending [=no]</b></dt> 
<dd>Make the hints increase from top to bottom, instead of decreasing from top to bottom.</dd>
</dl><dl> 
<dt><b>--hints-foreground-color &lt;HINTS_FOREGROUND_COLOR&gt;</b></dt> 
<dd>The foreground color for hints. You can use color names or hex values. For the eight basic named terminal colors you can also use the <b>bright-</b> prefix to get the bright variant of the color. Default: <b>black</b></dd>
</dl><dl> 
<dt><b>--hints-background-color &lt;HINTS_BACKGROUND_COLOR&gt;</b></dt> 
<dd>The background color for hints. You can use color names or hex values. For the eight basic named terminal colors you can also use the <b>bright-</b> prefix to get the bright variant of the color. Default: <b>green</b></dd>
</dl><dl> 
<dt><b>--hints-text-color &lt;HINTS_TEXT_COLOR&gt;</b></dt> 
<dd>The foreground color for text pointed to by the hints (excluding the hint label itself). You can use color names or hex values. For the eight basic named terminal colors you can also use the <b>bright-</b> prefix to get the bright variant of the color. The default is to pick a suitable color automatically. Default: <b>auto</b></dd>
</dl><dl> 
<dt><b>--hints-text-background-color &lt;HINTS_TEXT_BACKGROUND_COLOR&gt;</b></dt> 
<dd>The background color for text pointed to by the hints (excluding the hint label itself). You can use color names or hex values. For the eight basic named terminal colors you can also use the <b>bright-</b> prefix to get the bright variant of the color. The default is to pick a suitable color automatically. Default: <b>auto</b></dd>
</dl><dl> 
<dt><b>--customize-processing &lt;CUSTOMIZE_PROCESSING&gt;</b></dt> 
<dd>Name of a python file in the kitty config directory which will be imported to provide custom implementations for pattern finding and performing actions on selected matches. You can also specify absolute paths to load the script from elsewhere. See &lt;https://sw.kovidgoyal.net/kitty/kittens/hints/&gt; for details.</dd>
</dl><dl> 
<dt><b>--window-title &lt;WINDOW_TITLE&gt;</b></dt> 
<dd>The title for the hints window, default title is based on the type of text being hinted.</dd>
</dl><p><b>Note:</b></p> <p>To avoid having to specify the same command line options on every invocation, you can use the <b>action_alias</b> option in <b>kitty.conf</b>, creating aliases that have common sets of options. For example:</p> 
<pre>action_alias myhints kitten hints --alphabet qfjdkslaureitywovmcxzpq1234567890
map f1 myhints --customize-processing custom-hints.py
</pre>
<h2>Author</h2>
<p>Kovid Goyal</p> <h2>Copyright</h2>
<p>2026, Kovid Goyal</p>

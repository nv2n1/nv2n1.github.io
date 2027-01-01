---
title: "fdupes-help(7)"
name: "fdupes-help"
section: "7"
letter: "f"
url: "/docs/linux/man/7-fdupes-help/"
description: "fdupes-help – fdupes interactive mode reference"
---

<p>fdupes-help – fdupes interactive mode reference</p>
 <h2>INTRODUCTION</h2>
<p>When run interactively (<b></b>as <b>fdupes --delete</b>), fdupes will show a list of duplicates and prompt the user for further action.</p>
<p>The user can tell fdupes which files to keep or delete by tagging them accordingly. Once tagged, the user can instruct fdupes to delete any files that have been tagged for deletion. This can be done incrementally, if desired, successively tagging and deleting a limited number of files at a time until no more duplicates remain to be processed.</p>
<p>There are several ways to tag files in fdupes: individually using the <i>cursor</i>, by providing a list of files to keep, or by selecting files that match particular search criteria and tagging those as desired. Each of these approaches is discussed in detail in the sections below.</p>
 <h2>SCROLLING THE LIST</h2>
<p>The list of duplicates can be scrolled as follows:</p>
<dl> 
<dt>PAGE DOWN</dt> 
<dd>Scroll down to the next page.  </dd> 
<dt>PAGE UP</dt> 
<dd>Scroll up to preceding page.  </dd> 
<dt>SHIFT + DOWN</dt> 
<dd>Scroll down by one line. Not supported on some terminals.  </dd> 
<dt>SHIFT + UP</dt> 
<dd>Scroll up by one line. Not supported on some terminals.  </dd>
</dl> <h2>MOVING THE CURSOR</h2>
<p>The cursor tells fdupes which file and/or set of duplicates to act on, as described in the next section. The cursor's position can be changed as follows:</p>

<dl> 
<dt>DOWN</dt> 
<dd>Advance cursor to the next file on the list.  </dd> 
<dt>UP</dt> 
<dd>Move cursor back to the previous file.  </dd> 
<dt>TAB</dt> 
<dd>Advance cursor to the next set of duplicates.  </dd> 
<dt>BACKSPACE</dt> 
<dd>Move cursor back to the previous set.  </dd> 
<dt>F3</dt> 
<dd>Advance cursor to the next <i>selected</i> set, if any.  </dd> 
<dt>F2</dt> 
<dd>Move cursor back to the previous <i>selected</i> set, if any.  </dd>
</dl>
<p>It is also possible to jump directly to a particular set:</p>

<dl> 
<dt>'goto &lt;index&gt;'</dt> 
<dd>Move cursor to the top of the set indicated by <i>index</i>.  </dd>
</dl> <h2>TAGGING FILES USING THE CURSOR</h2>
<p>Individual files can be tagged using the keys below. These keys all act on the current file, as identified by the cursor.</p>

<dl> 
<dt>SHIFT + RIGHT</dt> 
<dd>Tag current file for keeping.  </dd> 
<dt>SHIFT + LEFT</dt> 
<dd>Tag current file for deletion.  </dd> 
<dt>'?'</dt> 
<dd>Remove tag from current file.  </dd>
</dl>
<p>Entire sets of files can be tagged by providing a list of indices in a comma-separated list. Files in the current set whose indices appear on the list will be tagged for keeping, while any other files in that set will be tagged for deletion. As with individual files, the current set is identified by the cursor.</p>

<p>As an example, given the following list of duplicates:</p>

<p><b>Set 1 of 5:</b></p><p> <br/> 1 [ ] path/to/file_a <br/> 2 [ ] path/to/file_b <br/> 3 [ ] path/to/file_c</p> 
<p>Typing <b>'1, 3'</b> at the prompt and pressing ENTER will tell fdupes to tag <i>file_a</i> and <i>file_c</i> for keeping, and <i>file_b</i> for deletion. The special command <b>'all'</b> will tag all files for keeping.</p>

<p>There is one more command to deal with files in the current set:</p>
<dl> 
<dt>'rg'</dt> 
<dd>Remove tags from all files in current set.  </dd>
</dl> <h2>FILE SELECTION COMMANDS</h2>
<p>Another way to tag files is to first select them according to particular search criteria and then tell fdupes what to do with them. The following commands can be used to select files for tagging:</p>

<dl> 
<dt>'sel &lt;text&gt;'</dt> 
<dd>Select any files whose paths contain the given text.  </dd> 
<dt>'selb &lt;text&gt;'</dt> 
<dd>Select any files whose paths begin with the given text.  </dd> 
<dt>'sele &lt;text&gt;'</dt> 
<dd>Select any files whose paths end with the given text.  </dd> 
<dt>'selm &lt;text&gt;'</dt> 
<dd>Select any file whose path matches the given text exactly.  </dd> 
<dt>'selr &lt;expression&gt;'</dt> 
<dd>Select any files whose paths match the given <i>regular expression</i> (see below).  </dd> 
<dt>'dsel &lt;text&gt;'</dt> 
<dd>Deselect any files whose paths contain the given text.  </dd> 
<dt>'dselb &lt;text&gt;'</dt> 
<dd>Deselect any files whose paths begin with the given text.  </dd> 
<dt>'dsele &lt;text&gt;'</dt> 
<dd>Deselect any files whose paths end with the given text.  </dd> 
<dt>'dselm &lt;text&gt;'</dt> 
<dd>Deselect any file whose path matches the given text exactly.  </dd> 
<dt>'dselr &lt;expression&gt;'</dt> 
<dd>Deselect any files whose paths match the given <i>regular expression</i> (see below).  </dd> 
<dt>'csel'</dt> 
<dd>Clear all selections.  </dd> 
<dt>'isel'</dt> 
<dd>Invert selections within selected sets. For example, if files 1 and 4 in a set of 5 are selected, <b>isel</b> will deselect files 1 and 4, and select files 2, 3, and 5. Immediately repeating the same command will deselect files 2, 3, and 5, and select files 1 and 4, restoring selections to their previous state.  </dd>
</dl> <h2>TAGGING SELECTED FILES</h2>
<p>Once some files have been selected using the commands described above, the following commands can be used to tag selected files as desired:</p>
<dl> 
<dt>'ks'</dt> 
<dd>Tag selected files for keeping.  </dd> 
<dt>'ds'</dt> 
<dd>Tag selected files for deletion.  </dd> 
<dt>'rs'</dt> 
<dd>Remove all tags from selected files.  </dd>
</dl> <h2>DELETING DUPLICATES</h2>
<p>Once tagged for deletion, files can be deleted by pressing <b>DELETE</b> or using the <b>'prune'</b> command. Fdupes will delete any files that are tagged for deletion and delist any sets whose remaining files have been tagged for keeping. For safety, fdupes will refuse to act on sets for which all files have been tagged for deletion. To handle these cases, tag at least one file for keeping and run the delete command again.</p>
 <h2>OTHER COMMANDS</h2>
<dl> 
<dt>'exit', 'quit'</dt> 
<dd>Exit the program.  </dd> 
<dt>'help'</dt> 
<dd>Display this help text.  </dd>
</dl> <h2>REGULAR EXPRESSIONS</h2>
<p>A regular expression is a sequence of characters defining a search pattern against which other character sequences can be compared. Strings of characters that follow the pattern defined by an expression are said to <i>match</i> the expression, whereas strings that break the pattern do not.</p>
<p>The syntax for regular expressions used by fdupes is known as the <b>Perl Compatible Regular Expression</b> syntax. A detailed description of regular expression syntax is beyond the scope of this document. For detailed information the user is encouraged to consult the <i>PCRE2</i> documentation:</p>

<p>https://www.pcre.org/current/doc/html/pcre2syntax.html</p>

<p>Briefly, here are some examples of regular expressions:</p>

<dl> 
<dt>abc123</dt> 
<dd>Will match any string containing the sequence <i>abc123</i>, such as <i>abc123</i>, <i>abc123x</i>, <i>xabc123</i>, and <i>xabc123x</i>.  </dd> 
<dt>^abc123</dt> 
<dd>Will match any string beginning with <i>abc123</i>, such as <i>abc123</i> and <i>abc123x</i>, but not <i>xabc123</i> or <i>xabc123x</i>. The character '^' has special meaning, telling the program to match only those strings that begin with the pattern that follows.  </dd> 
<dt>abc123$</dt> 
<dd>Will match any string that ends with <i>abc123</i>, such as <i>abc123</i> and <i>xabc123</i>, but not <i>abc123x</i> or <i>xabc123x</i>. The character '$' has special meaning, telling the program to match only those strings that end with the preceding pattern.  </dd> 
<dt>^abc123$</dt> 
<dd>Will match the string <i>abc123</i> and no other.  </dd> 
<dt>ab.123</dt> 
<dd>Will match any string containing <i>abc123</i> as in the first example, but it will also match strings containing <i>abz123</i>, <i>ab0123</i>, <i>ab_123</i>, etc. The character '.' has special meaning, acting as a placeholder that will match any character in that position.  </dd> 
<dt>^a.*3$</dt> 
<dd>Will match any string beginning with the letter a and ending with the number 3, such as <i>abc123</i>, <i>a3</i>, and <i>a0b1c2d3</i>. Here the character '*' tells the program to accept any number of appearances (including none) for the preceding item (here, any character matching the placeholder character '.'). The characters '^' and '$' have the same meaning as in previous examples.  </dd> 
<dt>abc\d+</dt> 
<dd>Will match any string containing the characters <b>abc</b> followed immediately by one or more decimal digits, such as <i>abc123</i> and <i>abc3210</i>, but not <i>abcd123</i> or <i>abc 123</i> (note the space). Here \d is a placeholder for any decimal digit, while the character '+' tells the program to match one or more appearances of the preceding character or placeholder (here, \d).  </dd> 
<dt>\w+\d+</dt> 
<dd>Will match any string containing one or more &quot;word&quot; characters followed immediately by one or more decimal digits, such as <i>abc123</i> and <i>abcd3210</i>, but not <i>abc 123</i> (note the space). Here \w is a placeholder for a &quot;word&quot; character, and \d and '+' have the same meaning as in the preceding example.  </dd>
</dl>
<p>This is just scratching the surface of what can be done with regular expressions. Consult the PCRE2 documentation for a complete reference.</p>
 <h2>SEE ALSO</h2>
<p>The fdupes man page, <b><a href="/docs/linux/man/1-fdupes/">fdupes</a></b>(1).</p>

---
title: "rcs(3)"
name: "rcs"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rcs/"
description: "rcs – RCS low level utilities"
---

<p>rcs – RCS low level utilities</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require rcs ?0.2?</p><p>::rcs::text2dict text</p><p>::rcs::dict2text dict</p><p>::rcs::file2dict filename</p><p>::rcs::dict2file filename dict</p><p>::rcs::decodeRcsPatch text</p><p>::rcs::encodeRcsPatch pcmds</p><p>::rcs::applyRcsPatch text pcmds</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <i>Revision Control System</i>, short <i>RCS</i>, is a set of applications and related data formats which allow a system to persist the history of changes to a text. It, and its relative SCCS are the basis for many other such systems, like <i>CVS</i>, etc.</p>
<p>This package <i>does not</i> implement RCS.</p>
<p>It only provides a number of low level commands which should be useful in the implementation of any revision management system, namely:</p>
<dl> 
<dt>[1]</dt> 
<dd>The conversion of texts into and out of a data structures which allow the easy modification of such text by <i>patches</i>, i.e. sequences of instructions for the transformation of one text into an other.</dd> 
<dt>[2]</dt> 
<dd>And the conversion of one particular format for patches, the so-called <i>RCS patches</i>, into and out of data structures which allow their easy application to texts.</dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>::rcs::text2dict</b> <i>text</i></dt> 
<dd>Converts the argument <i>text</i> into a dictionary containing and representing the same text in an indexed form and returns that dictionary as its result. More information about the format of the result can be found in section <b>TEXT DICT DATA STRUCTURE</b>. This command returns the <i>canonical</i> representation of the input.</dd> 
<dt><b>::rcs::dict2text</b> <i>dict</i></dt> 
<dd>This command provides the complementary operation to <b>::rcs::text2dict</b>. It converts a dictionary in the form described in section <b>TEXT DICT DATA STRUCTURE</b> back into a text and returns that text as its result. The command does accept non-canonical representations of the text as its input.</dd> 
<dt><b>::rcs::file2dict</b> <i>filename</i></dt> 
<dd>This command is identical to <b>::rcs::text2dict</b>, except that it reads the text to convert from the file with path <i>filename</i>. The file has to exist and must be readable as well.</dd> 
<dt><b>::rcs::dict2file</b> <i>filename</i> <i>dict</i></dt> 
<dd>This command is identical to <b>::rcs::2dict2text</b>, except that it stores the resulting text in the file with path <i>filename</i>. The file is created if it did not exist, and must be writable. The result of the command is the empty string.</dd> 
<dt><b>::rcs::decodeRcsPatch</b> <i>text</i></dt> 
<dd>Converts the <i>text</i> argument into a patch command list (PCL) as specified in the section <b>RCS PATCH COMMAND LIST</b> and returns this list as its result. It is assumed that the input text is in <i>diff -n format</i>, also known as <i>RCS patch</i> format, as specified in the section <b>RCS PATCH FORMAT</b>. Please note that the command ignores no-ops in the input, in other words the resulting PCL contains only instructions doing something.</dd> 
<dt><b>::rcs::encodeRcsPatch</b> <i>pcmds</i></dt> 
<dd>This command provides the complementary operation to <b>::rcs::decodeRcsPatch</b>. It convert a patch comand list (PCL) list as specified in the section <b>RCS PATCH COMMAND LIST</b> back into a text in <b>RCS PATCH FORMAT</b> and returns that text as its result. <p>Note that this command and <b>::rcs::decodeRcsPatch</b> are not exactly complementary, as the latter strips no-ops from its input, which the encoder cannot put back anymore into the generated RCS patch. In other words, the result of a decode/encode step may not match the original input at the character level, but it will match it at the functional level.</p> </dd> 
<dt><b>::rcs::applyRcsPatch</b> <i>text</i> <i>pcmds</i></dt> 
<dd>This operation applies a patch in the form of a PCL to a text given in the form of a dictionary and returns the modified text, again as dictionary, as its result. <p>To handle actual text use the commands <b>::rcs::text2dict</b> (or equivalent) and <b>::rcs::decodeRcsPatch</b> to transform the inputs into data structures acceptable to this command. Analogously use the command <b>::rcs::dict2text</b> (or equivalent) to transform the result of this command into actuall text as required.</p> </dd>
</dl> <h2>TEXT DICT DATA STRUCTURE</h2>
<p>A text dictionary is a dictionary whose keys are integer numbers and text strings as the associated values. The keys represent the line numbers of a text and the values the text of that line. Note that one text can have many representations as a dictionary, as the index values only have to be properly ordered for reconstruction, their exact values do not matter. Similarly the strings may actually span multiple physical lines.</p>
<p>The text</p>
 <pre>Hello World,
how are you ?
Fine, and you ?</pre> <p>for example can be represented by</p>
 <pre>{{1 {Hello World,}} {2 {how are you ?}} {3 {Fine, and you ?}}}</pre> <p>or</p>
 <pre>{{5 {Hello World,}} {8 {how are you ?}} {9 {Fine, and you ?}}}</pre> <p>or</p>
 <pre>{{-1 {Hello World,
how are you ?}} {4 {Fine, and you ?}}}</pre> <p>The first dictionary is the <i>canonical</i> representation of the text, with line numbers starting at <b>1</b>, increasing in steps of <b>1</b> and without gaps, and each value representing exactly one physical line.</p>
<p>All the commands creating dictionaries from text will return the canonical representation of their input text. The commands taking a dictionary and returning text will generally accept all representations, canonical or not.</p>
<p>The result of applying a patch to a text dictionary will in general cause the dictionary to become non-canonical.</p> <h2>RCS PATCH FORMAT</h2>
<p>A <i>patch</i> is in general a series of instructions how to transform an input text T into a different text T', and also encoded in text form as well.</p>
<p>The text format for patches understood by this package is a very simple one, known under the names <i>RCS patch</i> or <i>diff -n format</i>.</p>
<p>Patches in this format contain only two different commands, for the deletion of old text, and addition of new text. The replacement of some text by a different text is handled as combination of a deletion following by an addition.</p>
<p>The format is line oriented, with each line containing either a command or text data associated with the preceding command. The first line of a <i>RCS patch</i> is always a command line.</p>
<p>The commands are:</p>
<dl> 
<dt>&quot;&quot;</dt> 
<dd>The empty line is a command which does nothing.</dd> 
<dt>&quot;a<b>start</b> <b>n</b>&quot;</dt> 
<dd>A line starting with the character <b>a</b> is a command for the addition of text to the output. It is followed by <b>n</b> lines of text data. When applying the patch the data is added just between the lines <b>start</b> and <b>start</b>+1. The same effect is had by appending the data to the existing text on line <b>start</b>. A non-existing line <b>start</b> is created.</dd> 
<dt>&quot;d<b>start</b> <b>n</b>&quot;</dt> 
<dd>A line starting with the character <b>d</b> is a command for the deletion of text from the output. When applied it deletes <b>n</b> lines of text, and the first line deleted is at index <b>start</b>.</dd>
</dl>
<p>Note that the line indices <b>start</b> always refer to the text which is transformed as it is in its original state, without taking the precending changes into account.</p>
<p>Note also that the instruction have to be applied in the order they occur in the patch, or in a manner which produces the same result as in-order application.</p>
<p>This is the format of results returned by the command <b>::rcs::decodeRcsPatch</b> and accepted by the commands <b>::rcs::encodeRcsPatch</b> and <b>::rcs::appplyRcsPatch</b> resp. Note however that the decoder will strip no-op commands, and the encoder will not generate no-ops, making them not fully complementary at the textual level, only at the functional level.</p>
<p>And example of a RCS patch is</p>
 <pre>d1 2
d4 1
a4 2
The named is the mother of all things.
a11 3
They both may be called deep and profound.
Deeper and more profound,
The door of all subtleties!</pre> <h2>RCS PATCH COMMAND LIST</h2>
<p>Patch command lists (sort: PCL's) are the data structures generated by patch decoder command and accepted by the patch encoder and applicator commands. They represent RCS patches in the form of Tcl data structures.</p>
<p>A PCL is a list where each element represents a single patch instruction, either an addition, or a deletion. The elements are lists themselves, where the first item specifies the command and the remainder represent the arguments of the command.</p>
<dl> 
<dt>a</dt> 
<dd>This is the instruction for the addition of text. It has two arguments, the index of the line where to add the text, and the text to add, in this order.</dd> 
<dt>d</dt> 
<dd>This is the instruction for the deletion of text. It has two arguments, the index of the line where to start deleting text, and the number of lines to delete, in this order.</dd>
</dl>
<p>This is the format returned by the patch decoder command and accepted as input by the patch encoder and applicator commands.</p>
<p>An example for a patch command is shown below, it represents the example RCS patch found in section <b>RCS PATCH FORMAT</b>.</p>
 <pre>{{d 1 2} {d 4 1} {a 4 {The named is the mother of all things.
}} {a 11 {They both may be called deep and profound.
Deeper and more profound,
The door of all subtleties!}}}</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>rcs</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>struct, textutil</p> <h2>KEYWORDS</h2>
<p>CVS, RCS, RCS patch, SCCS, diff -n format, patching, text conversion, text differences</p> <h2>CATEGORY</h2>
<p>Text processing</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2005, Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
Copyright (c) 2005, Colin McCormack &lt;coldstore@users.sourceforge.net&gt;
</pre>

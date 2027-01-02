---
title: "xdeview(1)"
name: "xdeview"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xdeview/"
description: "xdeview – a powerful decoder for binary files"
---

<p>xdeview – a powerful decoder for binary files</p> <h2>SYNOPSIS</h2>
<pre><code>xdeview [Xt options] [-- options] [file(s)]</code></pre><h2>DESCRIPTION</h2>
<p><i>XDeview</i> is a smart decoder for attachments that you have received in encoded form via electronic mail or from the usenet. It is similar to the standard <b><a href="/docs/linux/man/1-uudecode/">uudecode</a></b>(1) command, yet with more comfort and flexibility. <i>XDeview</i> supports the <i>uuencoding, xxencoding, Base64</i> and <i>BinHex</i> encoding methods, and is able to handle split-files (which have been sent in multiple parts) as well as multiple files at once, thus greatly simplifying the decoding process. Usually, you will not have to manually edit files to prepare them for decoding.</p>
<p>If you don't really need a graphical frontend for these kinds of jobs, have a look at <b>uudeview</b>(1) and <b>uuenview</b>(1).</p>
<p>After invoking the program, it will scan all the given files for encoded data. If any of them were directories, they will be recursively dived into. You don't need to give files on the command line; you can also select files later from within the program. After completing the initial scan, you will be presented with a list of files that seem like they can be decoded properly. You can then pick files individually for decoding.</p> <h2>OPTIONS</h2>
<p>There's no real need to set options on the command line; they can also be set from within the program. Note that options must be preceded by a double-hyphen '--', otherwise they might be mistaken for display options.</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>Sets the program into desperate mode. It will then offer you to decode incomplete files. This is useful if you are missing the last part of a 50-parts posting, but in most cases the desperately-decoded files will simply be corrupt and unusable. The degree of usefulness of an incomplete file depends on the file type.</dd> 
<dt><b>-f</b></dt> 
<dd>Uses fast mode for file scanning. The program assumes that each input file holds at most one part, which is usually true for files in a news spool directory. This option <b>breaks decoding</b> of input files with multiple articles. Also, certain sanity checks are disabled, probably causing erroneous files to be presented for decoding. Sometimes you'll get error messages when decoding, sometimes you'll just receive invalid files. Don't use <b>-f</b> if you can't live with these problems.</dd> 
<dt><b>-o</b></dt> 
<dd>Gives the OK to overwrite files already there on decoding. The default is to prompt the user whether to overwrite, rename or skip the file.</dd> 
<dt><b>-v</b></dt> 
<dd>Disables verbosity. Normally, the program prints some status messages while reading the input files, which can be very helpful if something should go wrong. Use if these messages disturb you.</dd> 
<dt><b>-p path</b></dt> 
<dd>Sets the path where decoded files shall be written to. This must be a valid pathname, or you'll get errors when trying to decode anything. Defaults to the current working directory.</dd> 
<dt><b>-b</b></dt> 
<dd>This changes <i>xdeview's</i> policy of finding a part number on a subject line and may only be needed in some rare cases when part numbers are found in () parentheses as well as in [] brackets, for example in a series of multi-part postings. By default, <i>xdeview</i> uses the numbers found in () parentheses first. But if this number indicates the file's number in the series and the part number is given in [] brackets, use this parameters to make the program read the other number first. This does not affect decoding of files with only one or neither type of brackets. If you prefer, you can also use the option as <b>-b[]</b></dd> 
<dt><b>-s</b></dt> 
<dd>Read &quot;minus smartness&quot;. This option turns off automatic part number detection from the subject line. Try this option if <i>xdeview</i> fails to parse the subject line correctly and makes errors at guessing part numbers, resulting in incorrect ordering of the parts. With this option, parts are always put together sequentially (so the parts must be correctly ordered in the input file). <b>Note:</b> The correct part number found in proper <i>MIME</i> files is still evaluated.</dd> 
<dt><b>-t</b></dt> 
<dd>Use plaintext messages. Usually, XDeview only presents encoded data for decoding. With this option set, text parts from <i>MIME</i> messages and non-encoded messages are also offered. Plaintext messages frequently don't have an associated filename, so they're assigned a unique name from a sequential four-digit number.</dd>
</dl> <h2>MAIN MENU</h2>
<p>The main window of <i>xdeview</i> is composed of six main elements. At the top is the <i>Menu Bar.</i> Centered is the <i>File List,</i> which lists all the files that have been detected in the encoded data and are ready for decoding. Left of the File List is the <i>Status List,</i> which describes the status of each file. Usually, this list will show &quot;OK&quot; for all files, as display of erroneous files is normally suppressed. On the right is a bunch of short-cut buttons with the most heavily-used functions. At the bottom of the window is the <i>Save Path</i> entry field, and the status bar. Each of these items will be described individually in the following text.</p> <h2>MENU BAR</h2>
<dl> 
<dt><b>File Menu</b></dt> 

</dl> <dl> 
<dt><b>Load ...</b></dt> 
<dd>Loads encoded files. These files are then scanned for encoded data and files; these files are added to the File List. You can also select directories, which are then recursively descended into</dd> 
<dt><b>Encode</b></dt> 
<dd>Encode file(s), storing the encoded data on disk, sending them via email, or posting them to newsgroups. See below.</dd> 
<dt><b>Helpers</b></dt> 
<dd>Xdeview reads information from your .mailcap and .mime.types to perform the appropriate default action when you hit the &quot;Execute&quot; button. In this dialogue, you can configure the locations of these files.</dd> 
<dt><b>Save Setup</b></dt> 
<dd>Saves all current options, the input and output file paths etc. into the .xdeviewrc file in your home directory. This file is automatically read upon startup, so the saved settings will be set by default in future sessions. The resource file is actually a Tcl script which you can edit with any editor.</dd> 
<dt><b>Quit</b></dt> 
<dd>Exits the program.</dd>
</dl> <dl> 
<dt><b>Options</b></dt> 
<dd>Set various options that modify the behaviour of the program. Note that most options only catch for files read afterwards.</dd>
</dl> <dl> 
<dt><b>Fast Scanning</b></dt> 
<dd>Sets fast scanning mode. The program will then assume that all input files contain at most one encoded part (as it is true with files from a news spool). The scanning engine will be sped up because it does not have to read each input file completely but stops scanning after encoded data has been found.</dd>
</dl>
<p>The decoder has to disable some safety options in fast mode, so certain problems with the file will only be detected when finally decoding the file.</p>
<dl> 
<dt><b>Automatic Overwrite</b></dt> 
<dd>When decoding a file which is already present in the target directory, the user will be asked whether the file shall be overwritten. By enabling this option, target files will be overwritten without asking.</dd> 
<dt><b>Desperate Mode</b></dt> 
<dd>Usually, you will only be presented files to which all parts have been found. Enabling Desperate Mode, you'll also get to see the other files as well, with an appropriate description of the problem in the Status List. In desperate mode, the decoder will also try to detect short Base64 files outside of MIME messages. This is normally disabled, because these desperate tries to find Base64 encoding may cause misdetection of encoded data, again resulting in invalid files.</dd> 
<dt><b>Verbose Mode</b></dt> 
<dd>Opens a separate text box to which additional messages will be written while scanning the input files. These messages are extremely helpful for finding out what went wrong if files cannot be decoded properly.</dd> 
<dt><b>Alternate Bracket Policy</b></dt> 
<dd>Changes the heuristics by which the decoder tries to extract a part number from the subject line. The algorithm usually gives numbers in braces () higher priority than numbers in brackets []. If both kinds of brackets are present, and their use is conflicting (for example if both the part number and a series number are given), then you may have to explicitly select the bracket policy. If this option is false (default), then the &quot;part number&quot; is taken from the braces (), otherwise from the brackets [].</dd> 
<dt><b>Dumb Mode</b></dt> 
<dd>Disables automatic part number detection by parsing the subject line. Use if <i>xdeview</i> fails to pick up the correct part numbers. Note that with the option set, the parts must be correctly ordered in the input files. Also, missing parts will not be detected this way.</dd> 
<dt><b>Handle Text Files</b></dt> 
<dd>Usually, XDeview only presents encoded data for decoding. With this option set, text parts from <i>MIME</i> messages and non-encoded messages are also offered. Plaintext messages frequently don't have an associated filename, so they're assigned a unique name from a sequential four-digit number.</dd> 
<dt><b>Auto Info</b></dt> 
<dd>Opens up the information window whenever you click on a file in the File List.</dd> 
<dt><b>Remove Input Files</b></dt> 
<dd>With this option set, input files are removed if any file was successfully decoded from them. Use with care! UUDeview only checks if any data was decoded from an input file, but does not care about any other contents of that input file, or whether a file also held an incomplete attachment.</dd> 
<dt><b>MIME Compliance</b></dt> 
<dd>Be more strict when reading MIME input files.</dd>
</dl> <dl> 
<dt><b>Actions</b></dt> 

</dl> <dl> 
<dt><b>Decode</b></dt> 
<dd>Decode the selected file(s).</dd> 
<dt><b>Rename</b></dt> 
<dd>Rename the selected file(s), for example if the filename conflicts with existing files, or if the name doesn't meet system limitations.</dd> 
<dt><b>Decode All</b></dt> 
<dd>Decode all files currently visible in the File List.</dd> 
<dt><b>Info</b></dt> 
<dd>Displays available info on the currently selected file (if more than one file is selected, only info for the first will be displayed). This is the zeroeth part of a file, if available, or the header of the first part up to the beginning of encoded data.</dd> 
<dt><b>Execute</b></dt> 
<dd>Runs an external program with the currently selected file. A program is selected by first looking at the <i>Content-Type</i> of the message, if available, then by checking the file's extension. The appropriate information is read from your <b>.mailcap</b> and <b>.mime.types</b> files (although the handling of information in .mailcap files is currently incomplete). If no matching type is found, a dialog box pops up where you can enter any command.</dd> 
<dt><b>List Text File</b></dt> 
<dd>This is for the rare cases when a text file has been sent through the net in encoded form. Use this action only when you know the file in question is in fact a text file, otherwise you'll get a load of trash on the screen.</dd>
</dl> <dl> 
<dt><b>Help</b></dt> 

</dl> <dl> 
<dt><b>About</b></dt> 
<dd>A short message from the Author.</dd> 
<dt><b>License</b></dt> 
<dd>Displays the license under which xdeview is distributed, the <b>GPL.</b> Read it, or you'll hear from my lawyers.</dd>
</dl> <h2>FILE LIST</h2>
<p>The File List is a list box displaying all the files that have been picked up while scanning the encoded data. These files are ready for decoding, previewing or anything. The list can be scrolled using the scrollbar on the right of the list.</p>
<p>Individual files can be selected simply by clicking on them. Multiple files can be selected by holding down the <i>CTRL</i> key and clicking on the individual files.</p> <h2>STATUS LIST</h2>
<p>The Status Lists notes the corresponding status for each file in the <i>File List,</i> Usually, you'll just see &quot;OK&quot; here; otherwise, an error message is shown describing why the file cannot be decoded properly. There are the following states:</p>
<dl> 
<dt><b>OK</b></dt> 
<dd>All parts of the file have been found, and the encoded data looks correct on first sight. There are certain problems that might only appear when decoding the file, but usually everything is fine.</dd> 
<dt><b>Incomplete</b></dt> 
<dd>This file is missing one or more parts. If you decode this file, the output data will be corrupt and usually unusable.</dd> 
<dt><b>No Begin</b></dt> 
<dd>The file doesn't have a beginning. The decoded file will be most certainly corrupt and unusable.</dd> 
<dt><b>No End</b></dt> 
<dd>No end was found on the file. This usually means that one or more parts at the end are missing. The degree of usefulness of a decoded file depends on the file type.</dd> 
<dt><b>Error</b></dt> 
<dd>A previous attempt to decode the file has failed.</dd>
</dl> <h2>SHORT-CUT BUTTONS</h2>
<p>The buttons on the right side of the window are short-cuts for the menu items. Read the discussion of the Main Menu items above for an explanation.</p> <h2>SAVE PATH</h2>
<p>This is the path where decoded files will be written to.</p> <h2>STATUS</h2>
<p>A short message what the program is currently doing or what it expects you to do.</p> <h2>ENCODING MENU</h2>
<p>When encoding files (&quot;Encode&quot; from the &quot;File&quot; menu), a large dialog box opens where you can set various options for the file. If you selected multiple files for encoding, a status line at the top displays the number of files left. The dialog itself stays open until all files have been handled.</p>
<dl> 
<dt><b>Filename</b></dt> 
<dd>The current file to encode. You cannot edit this field.</dd> 
<dt><b>Send As</b></dt> 
<dd>The file name by which the file will be sent. Defaults to the filename stripped of all directory information.</dd> 
<dt><b>Use Subject</b></dt> 
<dd>When mailing or posting, this text will be used as subject. The filename and part numbers are added automatically, so you can choose to leave this line empty.</dd> 
<dt><b>Lines per File</b></dt> 
<dd>Sets the number of encoded lines per part. Bigger files will be automatically split into multiple parts. Use if you are posting files to a newsgroup, or if the recipient's system cannot handle large files. A good splitting size is 1000 lines. &quot;0&quot; lines means not to split.</dd> 
<dt><b>... Encoding</b></dt> 
<dd>Selects the encoding method to use. If you wonder which one's the best, you might find a clue in my article &quot;Introduction to Decoding&quot;.</dd> 
<dt><b>File In (Path)</b></dt> 
<dd>Sets a directory where to encode the file to. The encoding will go to files with the same base name as the original file, but with extensions of .001, .002 (depending on the number of necessary parts as enforced by the &quot;Lines per File&quot; setting).</dd> 
<dt><b>Email To</b></dt> 
<dd>Give a comma-separated list of email addresses. This option might be disabled if your system does not allow sending of emails.</dd> 
<dt><b>Post To</b></dt> 
<dd>Here you can enter a comma-separated list of newsgroups to which the file should be posted. This option might be disabled if your system does not support posting news.</dd> 
<dt><b>NNTP Server</b></dt> 
<dd>This field only appears on some systems, in the case that a news host is needed, but none was configured at compile-time. If this field does appear, you must enter a valid host name here in order for posting to work. If you don't want to post the file anyway, don't worry about it.</dd> 
<dt><b>OK</b></dt> 
<dd>Performs the selected action(s) on this file and skips to the next one.</dd> 
<dt><b>OK to All</b></dt> 
<dd>Uses these settings for each file in question (does not prompt you for the other files), thus sending all files at once.</dd> 
<dt><b>Next</b></dt> 
<dd>Does not encode the file and skips to the next one (sorry, there's no button to skip backwards).</dd> 
<dt><b>Cancel</b></dt> 
<dd>Cancels encoding and returns to the main menu.</dd>
</dl> <h2>SETUP FILE</h2>
<p>If it exists, the file <i>.xdeviewrc</i> in your home directory will be executed in the Tcl interpreter during program initialization. It must be a valid Tcl program, which you can use to set certain options by default. For the Tcl-illaterate: variables can be set using the following syntax:</p>
<p><b>set var_name value</b></p>
<p>The following variables (options) can be set (look at the text above for an explanation of what they're doing)</p>
<dl> 
<dt><b>OptionFast</b></dt> 
<dd>If set to 1, use fast scanning mode.</dd> 
<dt><b>OptionBracket</b></dt> 
<dd>If set to 1, use the alternate bracket policy.</dd> 
<dt><b>OptionOverwrite</b></dt> 
<dd>If set to 1, assume it's Ok to overwrite files without asking.</dd> 
<dt><b>OptionDesperate</b></dt> 
<dd>If set to 1, switch into desperate mode.</dd> 
<dt><b>OptionVerbose</b></dt> 
<dd>If set to 1, print progress messages.</dd> 
<dt><b>SaveFilePath</b></dt> 
<dd>This is a string variable with the default Save Path, where you want decoded files to go.</dd> 
<dt><b>EncodeMaxLines</b></dt> 
<dd>Maximum number of lines per file for encoding. &quot;0&quot; for unlimited.</dd> 
<dt><b>EncodeEncoding</b></dt> 
<dd>Default encoding to use. &quot;0&quot; for UUencoding, &quot;1&quot; for XXencoding and &quot;2&quot; for Base64 encoding.</dd> 
<dt><b>NNTPServer</b></dt> 
<dd>The address of your NNTP server (only needed on some systems). Can also be set (preferredly) in your environment variable <i>NNTPSERVER.</i></dd>
</dl> <h2>RUNTIME MESSGAGES</h2>
<p>If you have enabled verbose mode, progress messages will appear in an own text window titled <i>Runtime Messages.</i> The messages generated during the scanning phase are extremely helpful in tracing what the program does, and can be used to figure out the reason why files cannot be decoded, if you understand them. This section explains how to interpret them. Understanding this section is not necessary to operate the program.</p>
<p>First, there are &quot;Loading&quot; messages, which begin with the string &quot;Loaded&quot;. Each line should feature the following items:</p>
<dl> 
<dt><b>Source File</b></dt> 
<dd>The first item is the source file from which a part was loaded. Many parts can be detected within a single file.</dd> 
<dt><b>Subject Line</b></dt> 
<dd>The complete subject is reproduced in single quotes.</dd> 
<dt><b>Identifier</b></dt> 
<dd>The program derives a unique identification for this thread from the subject line, for grouping articles that look like they belong to the same file. The result of this algorithm is presented in braces.</dd> 
<dt><b>Filename</b></dt> 
<dd>If a filename was detected on the subject line or within the data (for example, on a begin line, or as part of the Content-Type information).</dd> 
<dt><b>Part Number</b></dt> 
<dd>The part number derived from the subject line, or, in the case of properly MIME-formatted messages, from the &quot;part&quot; information.</dd> 
<dt><b>Begin/End</b></dt> 
<dd>If a &quot;begin&quot; or &quot;end&quot; token was detected, it is printed here.</dd> 
<dt><b>Encoding Type</b></dt> 
<dd>If encoded data was detected within this part, either &quot;UUdata&quot;, &quot;Base64&quot;, &quot;XXdata&quot; or &quot;Binhex&quot; is printed here.</dd>
</dl>
<p>More messages are printed after scanning has completed. A single line will be printed for each group of articles. The contents of this line are best understood by looking at an example. Here is one:</p>
<p><b>Found 'mailfile.gz' State 16 UUData Parts begin 1 2 3 4 5 end 6 OK</b></p>
<p>This indicates that the file <i>mailfile.gz</i> has been found. The file was uuencoded (&quot;UUData&quot;) and consists of 6 parts. The &quot;begin&quot; token was found in the first part, and the &quot;end&quot; token was found in the sixth part. Because it looks like everything's there, this file is tagged as being &quot;OK&quot;. The <i>State</i> is a set of bits, where the following values may be or'ed:</p>
<dl> 
<dt><b>1</b></dt> 
<dd>Missing Part</dd> 
<dt><b>2</b></dt> 
<dd>No Begin</dd> 
<dt><b>4</b></dt> 
<dd>No End</dd> 
<dt><b>8</b></dt> 
<dd>No encoded data found.</dd> 
<dt><b>16</b></dt> 
<dd>File looks Ok</dd> 
<dt><b>32</b></dt> 
<dd>An error occurred during decoding of the file.</dd> 
<dt><b>64</b></dt> 
<dd>File was successfully decoded.</dd>
</dl> <h2>NOTES</h2>
<p>If you cannot execute <i>xdeview,</i> and it reports something like &quot;command not found&quot;, but are sure that the file itself can be found, check the reference to the main file <i>uuwish</i> at the top of the file.</p> <h2>SEE ALSO</h2>
<p><b>uudeview</b>(1), <b>uuenview</b>(1), <b><a href="/docs/linux/man/1-uudecode/">uudecode</a></b>(1), <b><a href="/docs/linux/man/1-uuencode/">uuencode</a></b>(1),</p>
<p>The <i>uudeview</i> homepage on the Web,</p>
<p>http://www.fpx.de/fp/Software/UUDeview/</p>

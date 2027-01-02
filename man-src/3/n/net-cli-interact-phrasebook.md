---
title: "Net::CLI::Interact::Phrasebook(3)"
name: "net-cli-interact-phrasebook"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-cli-interact-phrasebook/"
description: "Net::CLI::Interact::Phrasebook – Load command phrasebooks from a Library"
---

<p>Net::CLI::Interact::Phrasebook – Load command phrasebooks from a Library</p> <h2>DESCRIPTION</h2>
<p>A command phrasebook is where you store the repeatable sequences of commands which can be sent to connected network devices. An example would be a command to show the configuration of a device: storing this in a phrasebook (sometimes known as a dictionary) saves time and effort.</p>
<p>This module implements the loading and preparing of phrasebooks from an on-disk file-based hierarchical library, and makes them available to the application as smart objects for use in Net::CLI::Interact sessions. Entries in the phrasebook will be one of the following types:</p>
<dl> 
<dt>Prompt</dt> 
<dd>Named regular expressions that match the content of a single line of text in the output returned from a connected device. They are a demarcation between commands sent and responses returned.</dd> 
<dt>Macro</dt> 
<dd>Alternating sequences of command statements sent to the device, and regular expressions to match the response. There are different kinds of Macro, explained below.</dd>
</dl>
<p>The named regular expressions used in Prompts and Macros are known as <i>Match</i> statements. The command statements in Macros which are sent to the device are known as <i>Send</i> statements. That is, Prompts and Macros are built from one or more Match and Send statements.</p>
<p>Each Send or Match statement becomes an instance of the Net::CLI::Interact::Action class. These are built up into Prompts and Macros, which become instances of the Net::CLI::Interact::ActionSet class.</p> <h2>USAGE</h2>
<p>A phrasebook is a plain text file containing named Prompts or Macros. Each file exists in a directory hierarchy, such that files &quot;deeper&quot; in the hierarchy have their entries override the similarly named entries higher up. For example:</p>

<pre> /dir1/file1
 /dir1/file2
 /dir1/dir2/file3
</pre>
<p>Entries in &quot;file3&quot; sharing a name with any entries from &quot;file1&quot; or &quot;file2&quot; will take precedence. Those in &quot;file2&quot; will also override entries in &quot;file1&quot;, because asciibetical sorting places the files in that order, and later definitions with the same name and type override earlier ones.</p>
<p>When this module is loaded, a <i>personality</i> key is required. This locates a directory on disk, and then the files in that directory and all its ancestors in the hierarchy are loaded. The directories to search are specified by two <i>Library</i> options (see below). All phrasebooks matching the given <i>personality</i> are loaded, allowing a user to override or augment the default, shipped phrasebooks.</p> <h2>INTERFACE</h2> <h3>new( \%options )</h3>
<p>This takes the following options, and returns a loaded phrasebook object:</p>
<dl> 
<dt>&quot;personality =&gt; $directory&quot; (required)</dt> 
<dd>The name of a directory component on disk. Any files higher in the libraries hierarchy are also loaded, but entries in files contained within this directory, or &quot;closer&quot; to it, will take precedence.</dd> 
<dt>&quot;library =&gt; $directory | \@directories&quot;</dt> 
<dd>First library hierarchy, specified either as a single directory or a list of directories that are searched in order. The idea is that this option be set in your application code, perhaps specifying some directory of phrasebooks shipped with the distribution.</dd> 
<dt>&quot;add_library =&gt; $directory | \@directories&quot;</dt> 
<dd>Second library hierarchy, specified either as a single directory or a list of directories that are searched in order. This parameter is for the end-user to provide the location(s) of their own phrasebook(s). Any entries found via this path will override those found via the first &quot;library&quot; path.</dd>
</dl> <h3>prompt( $name )</h3>
<p>Returns the Prompt associated to the given $name, or throws an exception if no such prompt can be found. The returned object is an instance of Net::CLI::Interact::ActionSet.</p> <h3>has_prompt( $name )</h3>
<p>Returns true if a prompt of the given $name exists in the loaded phrasebooks.</p> <h3>prompt_names</h3>
<p>Returns a list of the names of the current loaded Prompts.</p> <h3>macro( $name )</h3>
<p>Returns the Macro associated to the given $name, or throws an exception if no such macro can be found. The returned object is an instance of Net::CLI::Interact::ActionSet.</p> <h3>has_macro( $name )</h3>
<p>Returns true if a macro of the given $name exists in the loaded phrasebooks.</p> <h3>macro_names</h3>
<p>Returns a list of the names of the current loaded Macros.</p> <h2>PHRASEBOOK FORMAT</h2> <h3>Prompt</h3>
<p>A Prompt is a named regular expression which matches the content of a single line of text. Here is an example:</p>

<pre> prompt configure
     match /\(config[^)]*\)# ?$/
</pre>
<p>On the first line is the keyword &quot;prompt&quot; followed by the name of the Prompt, which must be a valid Perl identifier (letters, numbers, underscores only).</p>
<p>On the immediately following line is the keyword &quot;match&quot; followed by a regular expression, enclosed in two forward-slash characters. Currently, no alternate bookend characters are supported, nor are regular expression modifiers (such as &quot;xism&quot;) outside of the match, but you can of course include them within.</p>
<p>The Prompt is used to find out when the connected CLI has emitted all of the response to a command. Try to make the Prompt as specific as possible, including line-end anchors. Remember that it will be matched against one line of text, only.</p> <h3>Macro</h3>
<p>In general, Macros are alternating sequences of commands to send to the connected CLI, and regular expressions to match the end of the returned response. Macros are useful for issuing commands which have intermediate prompts, or confirmation steps. They also support the <i>slurping</i> of additional output when the connected CLI has split the response into pages.</p>
<p>At its simplest a Macro can be just one command:</p>

<pre> macro show_int_br
     send show ip int br
     match /&gt; ?$/
</pre>
<p>On the first line is the keyword &quot;macro&quot; followed by the name of the Macro, which must be a valid Perl identifier (letters, numbers, underscores only).</p>
<p>On the immediately following line is the keyword &quot;send&quot; followed by a space and then any text up until the end of the line, and if you want to include whitespace at the beginning or end of the command, use quotes. This text is sent to the connected CLI as a single command statement. The next line contains the keyword &quot;match&quot; followed by the Prompt (regular expression) which will terminate gathering of returned output from the sent command.</p>
<p>Macros support the following features:</p>
<dl> 
<dt>Automatic Matching</dt> 
<dd>Normally, you ought always to specify &quot;send&quot; statements along with a following &quot;match&quot; statement so that the module can tell when the output from your command has ended. However you can omit any Match and the module will insert either the current &quot;prompt&quot; value if set by the user, or the last Prompt from the last Macro. So the previous example could be re-written as:  <pre> macro show_int_br
     send show ip int br
    </pre> <p>You can have as many &quot;send&quot; statements as you like, and the Match statements will be inserted for you:</p>  <pre> macro show_int_br_and_timestamp
     send show ip int br
     send show clock
    </pre> <p>However it is recommended that this type of sequence be implemented as individual commands (or separate Macros) rather than a single Macro, as it will be easier for you to retrieve the command response(s). Normally the Automatic Matching is used just to allow missing off of the final Match statement when it's the same as the current Prompt.</p> </dd> 
<dt>Format Interpolation</dt> 
<dd>Each &quot;send&quot; statement is in fact run through Perl's &quot;sprintf&quot; command, so variables may be interpolated into the statement using standard &quot;%&quot; fields. For example:  <pre> macro show_int_x
     send show interface %s
    </pre> <p>The method for passing variables into the module upon execution of this Macro is documented in Net::CLI::Interact::Role::Engine. This feature is useful for username/password prompts.</p> </dd> 
<dt>Named Match References</dt> 
<dd>If you're going to use the same Match (regular expression) in a number of Macros, then set it up as a Prompt (see above) and refer to it by name, instead:  <pre> prompt priv_exec
     match /# ?$/
 macro to_priv_exec
     send enable
     match /[Pp]assword: ?$/
     send %s
     match priv_exec
    </pre> <p>As you can see, in the case of the last Match, we have the keyword &quot;match&quot; followed by the name of a defined Prompt. To match multiple defined Prompts use this syntax (with as many named references as you like):</p>  <pre> macro to_privileged
     send enable
     match username_prompt or priv_exec
    </pre> </dd> 
<dt>Continuations</dt> 
<dd>Sometimes the connected CLI will not know it's talking to a program and so paginate the output (that is, split it into pages). There is usually a keypress required between each page. This is supported via the following syntax:  <pre> macro show_run
     send show running-config
     follow / --More-- / with ' '
    </pre> <p>On the line following the &quot;send&quot; statement is the keyword &quot;follow&quot; and a regular expression enclosed in forward-slashes. This is the Match which will, if seen in the command output, trigger the continuation. On the line you then have the keyword &quot;with&quot; followed by a space and some text, until the end of the line. If you need to enclose whitespace use quotes, as in the example.</p> <p>The module will send the continuation text and gobble the matched prompt from the emitted output so you only have one complete piece of text returned, even if split over many pages. The sent text can contain metacharacters such as &quot;\n&quot; for a newline.</p> <p>Note that in the above example the &quot;follow&quot; statement should be seen as an extension of the &quot;send&quot; statement. There is still an implicit Match prompt added at the end of this Macro, as per Automatic Matching, above.</p> </dd> 
<dt>Line Endings</dt> 
<dd>Normally all sent command statements are appended with a newline (or the value of &quot;ors&quot;, if set). To suppress that feature, use the keyword &quot;put&quot; instead of &quot;send&quot;. However this does not prevent the Format Interpolation via &quot;sprintf&quot; as described above (simply use &quot;%%&quot; to get a literal &quot;%&quot;).</dd>
</dl>

---
title: "note(3)"
name: "note"
section: "3"
letter: "n"
url: "/docs/linux/man/3-note/"
description: "note – a perl script for maintaining notes."
---

<p>note – a perl script for maintaining notes.</p> <h2>SYNPOPSIS</h2>
<p>note [options] [ number [,number...]]</p> <h2>DESCRIPTION</h2>
<p><b>note</b> is a small console program written in perl, which allows you to manage notes similar to programs like &quot;knotes&quot; but from the command line. Note can use different database-backends for notes-storage. It ships with a DBI-based mysql-module(which can also be used for other by DBI supported DBMS), another module, which uses a binary file for storage and a DBM module. There are also two modules available which uses a text file. Note supports since version 1.0.0 encryption(IDEA or DES)! And last but not least the PWSafe3 format is also supported by the pwsafe3 backend, which is encrypted by default.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-c, --config file</i></dt> 
<dd>Use another config file than the default ~/.noterc.</dd> 
<dt><i>-n, --new</i></dt> 
<dd>Create a new note entry.</dd> 
<dt><i>-l, --list [topic]</i></dt> 
<dd>Lists all existing notes. If no topic were specified, it will display a list of all existing topics. See the section <i>TOPICS</i> for details about topics.</dd> 
<dt><i>-L, --longlist [topic]</i></dt> 
<dd>The same as <i>-l</i> but prints also the timestamp of the notes.</dd> 
<dt><i>-t, --topic</i></dt> 
<dd>Prints a list of all topics as a tree.</dd> 
<dt><i>-T, --longtopic</i></dt> 
<dd>Prints the topic-tree with the notes under each topic.</dd> 
<dt><i>-s, --search string</i></dt> 
<dd>Searches for &lt;string&gt; trough the notes database. See the section <i>SEARCHING</i> for details about the search engine.</dd> 
<dt><i>-e, --edit number</i></dt> 
<dd>Edit the note with the number &lt;number&gt; using your default editor or the one you specified in the config file.</dd> 
<dt><i>-d, --delete number</i></dt> 
<dd>Delete the note with the number &lt;number&gt;. You can delete multiple notes with one command. &quot;1-4&quot; deletes the notes 1,2,3,4. And &quot;1,5,7&quot; deletes the specified ones.</dd> 
<dt><i>-D, --Dump [file | -]</i></dt> 
<dd>Dumps all notes to the textfile &lt;file&gt;. If &lt;file&gt; is a &quot;-&quot; it will be printed out to standard output (STDOUT).</dd> 
<dt><i>-j --json</i></dt> 
<dd>Use JSON format for exports created using -D. The importer determines the format to be used automatically.</dd> 
<dt><i>-I, --Import file | -</i></dt> 
<dd>Imports a previously dumped textfile into the note database. Data will be appended by default. You can also specify a dash <i>note -I -</i> instead of a &lt;file&gt;, which causes note, silently to read in a dump from STDIN.</dd> 
<dt><i>-o, --overwrite</i></dt> 
<dd>Only suitable for use with --Import. Overwrites an existing notedb. Use with care.</dd> 
<dt><i>-r, --raw</i></dt> 
<dd>Raw mode, output will not be formatted. Works not in interactive mode, only on cmd-line for list and display. That means, no colors will be used and no lines or titles.</dd> 
<dt><i>-i, --interactive</i></dt> 
<dd>Start note in interactive mode. See the section <i>INTERACTIVE MODE</i> for details on this mode.</dd> 
<dt><i>--encrypt cleartext</i></dt> 
<dd>Encrypt the given clear text string. You would need that if you want to store the mysql password not in cleartext in the config (if you are using the mysql backend!).</dd> 
<dt><i>-h, --help</i></dt> 
<dd>Display this help screen.</dd> 
<dt><i>-v, --version</i></dt> 
<dd>Display the version number.</dd> 
<dt><b>-</b></dt> 
<dd>If you run note just with one dash: <b>note -</b>, then it will read in a new note from STDIN until EOF. This makes it possible to pipe text into a new note, i.e.:  <pre> cat sometextfile | note -
    </pre> </dd>
</dl> <h2>USAGE</h2> <h3>GENERAL USAGE</h3>
<p>If you don't know, how to run note, try &quot;note -h&quot; first. It will tell you all available command line options.</p>
<p>To create a new note, simply run &quot;note&quot;. You can enter the note (the length is by default limited to 4096 bytes, which you can change from your config file if you are using the binary backend, otherwise there is no limitation). End by typing a . on a line itself. note will tell you the number of the note.</p>
<p>If you want to view the note, type &quot;note 1&quot;, if the notenumber was 1.</p>
<p>If you want to get an overview of all notes, type &quot;note -l&quot;. You will get a list of all notes, containing the number, the first line and the creation date. If topic-support is turned on (which is by default), then all subtopics under the current topic will be displayed first. If you want to see the timestamps, use &quot;-L&quot; instead of &quot;-l&quot;. Read more about topics below in the section &quot;Topics&quot;. You can also specify the topic which notes you want to see: &quot;-l mytopic&quot; does the trick. Additional, you might want to get an overview of your topic- structure. You can use the command &quot;-t&quot; in this case, which will display a tree-view of your topic-structure. You can use the command &quot;-T&quot; if you want to see the notes under each topic too. &quot;-T&quot; will also show the number of each note.</p>
<p>To edit a certain note, type &quot;note -e 1&quot;. It will invoke your editor (vi or pico). You can edit it, after saving, note will store the changed note to the database.</p>
<p>Of course you can drop a certain note: &quot;note -d 1&quot; deletes note number 1. If a note in the middle or the beginning of the database will be deleted, note will recount the other existent notes. For example there are 3 notes, number 1, 2 and 3. If you delete number 2, then number 3 will become number 2. You can also make use of the extended delete-syntax: To delete note 1 and 2, use &quot;-d 1,2&quot; To delete note 1,2 and 3, use &quot;-d 1-3&quot;.</p> <h3>SEARCHING</h3>
<p>If you cannot remember, which note you are looking for, you can use the search capability of note: &quot;note -s &lt;searchstring&gt;&quot;. note will search the whole note database case insensitive for an occurrence of this string and tell you the number and first- line it has.</p>
<p>You can extend the searchstring using <b>AND</b>, <b>OR</b> ( and ) and shell-like wildcards:</p>

<pre> $ note -s &quot;moses AND lenin&quot;
</pre>
<p>or:</p>

<pre> $ note -s &quot;(mike OR arnold) AND (jackson OR schwarzenegger)&quot;
</pre>
<p>If note finds a note, which first line is a topic, then it will display it's second line.</p>
<p>These rules apply for the interactive search too.</p>
<p>You need to know, that note searches for the expression in every note. In other words, &quot;moses AND lenin&quot; searches for an occurrence of &quot;moses&quot; and &quot;lenin&quot; in ONE note. Or, if you are looking for &quot;mike OR daniel&quot;, then it searches for an occurrence of &quot;mike&quot; or daniel&quot; in ONE note. Thus a note with the text &quot;mike oldfield&quot; will match that search.</p> <h3>TOPICS</h3>
<p>If topic-support is turned on (which is by default), the various notes are sorted under various topics. There is no special database field for the topic. Instead the topic will be stored right in the note. If the first line of your note contains some text bordered by slashes (or whatever you prefer, set &quot;TopicSeparator&quot; in your config! default is slash), then note will consider it as the topic of this certain note. For examle:</p>

<pre> B&lt;/TodoList/&gt;
</pre>
<p>If you are using topics, no data after the topic is allowed, if there is any text, note will consider it as a subtopic! Therefore, don't for- get to put a newline after the topic-line.</p>
<p>The list-command will only show you notes under this topic. If you create a new note, it will automagically inserted under the current topic (note will prepend the string &quot;/topicname/&quot; to the text of your note).</p>
<p>You can create at any time from any point a new topic. Just create a new note and type the name of the new topic bordered by slashes (or TopicSeparator) at the first line of this note. After saving, there will be available a new topic with one note in it.</p>
<p>You can create as many subtopics as you like, the format is similar to a filesystem-path. An example, say, you want to create such a structure:</p>

<pre> (root - top level)
 |
 |----test
 |      |----subtopic
 |      |       |--note 1
 |      |       |--note 2
 |      |
 |      |--note 4
 |
 |--note 3
</pre>
<p>Then you may create those 4 new notes:</p>

<pre> --- snip ---
 /test/subtopic/
 note 1
 --- snip ---
 /test/subtopic/
 note 2
 --- snip ---
 note 3
 --- snip ---
 /test/
 note 4
 --- snip ---
</pre>
<p>I hope, you got the point ;-)</p>
<p>If a note does not contain the &quot;magic&quot; /topic/ construction on the first line, it will be listed under the &quot;root&quot; of note, that is the point you are at the startup of note.</p>
<p>You can subsequently move a note without a topic to a certain topic. Simply edit it and insert at the first line the above mentioned construction.</p>
<p>Note: Please don't forget the prepending and appending a slash of a topic. You will get strange results without it!</p> <h3>INTERACTIVE MODE</h3>
<p>If you start note with the command line flag <b>-i</b>, then it starts with an interactive interface. It will start with a listing under the default top-topic (&quot;/&quot;). You can enter the name of a topic to change to that topic. This works similar to a filesystem structure. The current topic will be displayed on the top of the screen.</p>
<p>The following commands are available:</p>
<dl> 
<dt><b>L [topic]</b></dt> 
<dd>This command lists all notes with a timestamp. If you specify a topic, it will only list the notes under this topic. If you are under a certain subtopic, then it will only display the notes under this topic.</dd> 
<dt><b>l [topic]</b></dt> 
<dd>This commands behaves similar to <b>L</b> but it does not display the timestamp. You can achieve the same result by simply pressing enter at any time.</dd> 
<dt><b>N</b></dt> 
<dd>You can create a new note by simply pressing <b>N</b> or <b>n</b>. You favorite editor will be started and you can enter your note text. If you are already under a topic then this new note will automatically go to this topic. note adds an additional line to the top of the note with the topic. But you can, of course, specify your own topic. <p>Note will tell you which number it has assigned to the newly created note.</p> </dd> 
<dt><b>E number</b></dt> 
<dd>By entering <b>E</b> or <b>e</b> and a note-number you can edit an existing note using your favorite editor. This way you can also move an existing note from one topic to another one by editing the first line of the note.</dd> 
<dt><b>D number</b></dt> 
<dd><b>E</b> or <b>e</b> deletes one or more existing note(s). It requires a note number or a set of note numbers. 1-5 and 1,7,9 are possible values. After one or more notes has been deleted note will recount all remaining notes. Say if you delete 1 and 2, then 3 will become 1, 4 will become 5 and so forth.</dd> 
<dt><b>S [expression]</b></dt> 
<dd>You can search for the occurrence of a text in your notes-database with the command <b>S</b> or <b>s</b>. If you omit an expression note will ask you for one. <p>If your search criteria matches on exactly one entry, note will display that note entry instead of displaying its number.</p> </dd> 
<dt><b>T</b></dt> 
<dd>This prints a tree-view of your topic-structure. <b>T</b> displays the tree with notes, <b>t</b> displays just the topics without notes.</dd> 
<dt><b>C</b></dt> 
<dd>It is possible to change note's behavior at runtime. Specify the parameter you'd like to modify followed by equalsign and the new value. Use with care! However, database related parameters cannot be changed at runtime. Entering just &quot;c&quot; without parameters displays the customizable variables.</dd> 
<dt><b>cd topic</b></dt> 
<dd>Change the actual topic under which you are. This works identical like just entering the topic but it has some advantages. You can enter <b>cd ..</b> if you want to go one level up in the topic-structure. And you can enter <b>cd /</b> to go to the top of the structure. You can always leave out the 'cd' keyword too. <p>Additional it is possible to enter a note-number instead of a topic name. For this feature to be active you need to set the config option <b>ShortCd</b> to <b>1</b> or <b>yes</b>. If you use a number and the note with this number is under a certain topic then you will &quot;cd&quot; to this topic. This allows you to do kind of jumps over multiple levels of topics.</p> <p>If is possible to abbreviate a topic. This works only if the abbreviation matches on one single topic. If it matches more than one topic then the available ones will be suggested.</p> </dd> 
<dt><b>? or h</b></dt> 
<dd>Display a short help screen.</dd> 
<dt><b>Q</b></dt> 
<dd>Quit note.</dd>
</dl> <h3>BACKUP</h3>
<p>You can also dump the contents of your note-database into a ASCII-textfile(<i>-D</i>). You can use this file later to import it into your note-database(-I). This is useful, if you want quickly trans- fer your notes from one host to another (i.e. you could mail your note-dump form your office to home and import it there for further use).</p>
<p>The dumps from the two versions of note are in the same format. Using dumps it is also possible to reinitialize your database. You can use the &quot;-o&quot; switch which causes note to overwrite your existing database. This is very handy if you changed heavily your config. And it is required, if you changed: encryption, db-driver, (binary-format) and the password. You can use the following command for reinitializing:</p>

<pre> $ note -D - | note -o -I -
</pre>
<p>What the hell, does this do?! Step by step:</p>
<ul> <li><b>note -D -</b> creates a note-database dump and prints it out to standard output.</li> <li><b>|</b> this is the shell's pipe command. It takes the output of the left program and gives it to the right program as standard input.</li> <li><b>note -o -I -</b> imports a note-database dump from standard input and overwrites an existing database.</li>
</ul>
<p>Before you use the <b>-o</b> switch, I consider you to make a backup!</p>
<p><i>BACKUP FILE FORMAT</i></p>
<p><b>Caution</b>: since version 1.3.8 note uses a new file format for backups: YAML. The old format is only supported by the <b>-I</b> option to import old backups. New backups are always created as YAML files. See YAML.</p> <h3>FORMATING</h3>
<p>Another very nice feature is the possibility to format the note-text (as much as shell allows it). First, you can use the note-internal &quot;magic-strings&quot; for colorizing. Those strings looks much like HTML: &quot;&lt;green&gt;here is a green line of text&lt;/green&gt; no more green.&quot; As you see, the beginning of another color starts with a tag(kinda) of the color &lt;colorname&gt; and ends with an end tag &lt;/colorname&gt;.</p>
<p>The following colors are available: black, red, green, yellow, blue, magenta, cyan and white.</p>
<p>Beside colorizing text, you can also create bold or underlined text! If you decide to use this (additional) feature, you need to set the Config-Option &quot;FormatText&quot; to 1 which turns it on. Usage is very straightforward, if a word (a word is defined as some text with at least one space surrounded) is between a magic mark- character. Here are the available things, you can do:</p>

<pre> bold:       **word**
 underlined: __word__
 inverse:    {{word}}
 hidden:     //word//
</pre>
<p>The text will be formatted using the actually note-color.</p>
<p>The hidden formatting will use blue foreground and blue background to hide a string from the terminal, which is useful for passwords.</p>
<p>If you set &quot;FormatText&quot; to <i>simple</i> then the formatting can be done this way instead:</p>

<pre> bold:       *word*
 underlined: _word_
 inverse:    {word}
 hidden:     /word/
</pre> <h2>ENCRYPTION</h2>
<p>You can turn on encryption from the config file. Simply set UseEncryption to 1. Please note, that you need to decide, if you want to use encryption before the first use of note! If have already a note database and want to &quot;migrate&quot; to encryption, I suggest you to follow the directions in the file UPGRADE!</p>
<p>You can choose from different encryption algorithms. The default is IDEA, but DES or BLOWFISH are also possible. You need to have installed the following additional perl-modules on your system: MD5 Crypt::IDEA Crypt::DES Crypt::CBC</p>
<p>After turning on encryption, note will ask you for a passphrase every time it runs! It will *not* store this passphrase! So, don't forget it! Be careful!</p> <h2>CONFIGURATION</h2>
<p>You can use a configuration file with note but it is not required. Note will use default values if there is no config.</p>
<p>The default config file is <b>~/.noterc</b>. You may specify another one with the command line flag <i>--config</i>.</p>
<p>Comments start with #, empty lines will be ignored.</p>
<p>To turn on an option, set it to: <b>1</b>, <b>on</b> or <b>yes</b>.</p>
<p>To turn off an option, set it to: <b>0</b>, <b>off</b> or <b>no</b>.</p>
<p>An option consists of an atribute-value pair separated by minimum one space (more spaces and/or tabs are allowed) and an optional equal sign in between.</p>
<p>Variable names are case in-sensitive.</p>
<p>For a detailed explanation of each possible parameter take a look at the supplied sample configuration file in <b>config/noterc</b>.</p> <h2>AUTHOR</h2>
<p>T.v.Dein &lt;tlinden@cpan.org&gt;</p> <h2>VERSION</h2>
<p>1.4.0</p>

---
title: "ddtc(1)"
name: "ddtc"
section: "1"
letter: "d"
url: "/docs/linux/man/1-ddtc/"
description: "ddtc – ddts client tool to help translators and reviewers."
---

<p>ddtc – ddts client tool to help translators and reviewers.</p> <h2>SYNOPSIS</h2>
<pre><code>ddtc [OPTIONS] COMMAND [ARGUMENTS]</code></pre><h2>DESCRIPTION</h2>
<p>This script helps both translators and reviewers with parsing mails from the ddts, splitting them into individual package files, sending reviews and patching buggy translations.</p>
<p>Before sending back the translation or the review to the server, the script performs a few tests on it and does not sent it if one of the following succeeds:</p>
<dl> 
<dt>- number of paragraphs is different in the description and its translation,</dt> 
 
<dt>- line length is more than 80 characters,</dt> 
 
<dt>- <i>&lt;tab&gt;</i> character is found,</dt> 
 
<dt>- line starts with a dot (<i>.</i>) followed by other characters.</dt> 

</dl>
<p>It can also be run in interactive mode if no command is provided. In this case, menus are displayed to prompt the user for commands.</p> <h2>COMMANDS</h2>
<p>Here is the basic process:</p>
<dl> 
<dt>- Receiving mail from the ddts</dt> 
<dd>Pass the whole mail (i.e. with header and Mime parts) you received from the ddts to the standard input of this script, providing the <i>parse</i> command. <p>If it finds descriptions to translate, it creates a <i>package.todo</i> file for each of them in your <i>Base_dir/tr</i> directory, diffing it with the preceding you have already translated if it exists.</p> <p>If it finds descriptions to review, it creates a <i>package.todo</i> file for each of them in your <i>Base_dir/rev</i> directory. If a preceding review exists, it diffs both and write the diff or set the description as reviewed if there is no difference.</p> <p>If it finds a bug report, it creates a <i>package.bug</i> file in your <i>Base_dir/bug</i> directory, it merges all bug reports to ease corrections. It also tries to detect collisions (see below).</p> </dd> 
<dt>- Working with the files</dt> 

</dl> <dl> 
<dt>- Translating</dt> 
<dd>Rename the <i>package.todo</i> file in your <i>Base/tr</i> directory into <i>package.tr</i>. <p>Edit it with your favorite text editor.</p> </dd> 
<dt>- Reviewing</dt> 
<dd>Rename the <i>package.todo</i> file in your <i>Base_dir/rev</i> directory into <i>package.rev</i>. Do not edit the <i>package</i> file (with no extension), it is used internally by ddtc. <p>Edit it with your favorite text editor. You can add comments that will be sent to the translator by adding lines beginning with `<b>&gt;&gt; </b>' (your <i>$Comment</i><i></i> variable contents followed by a mandatory space character).</p> <p>If a translation has already been reviewed and has been modified the script show you the differences between both versions. Lines beginning with `<b>&gt;&gt;--</b>' correspond to your last version you reviewed, replace this by `<b>+&gt;--</b>' if you think the translator is still wrong. Lines beginning with `<b>&gt;&gt;++</b>' are the new translator's version, replace this by `<b>+&gt;++</b>' if you agree with the translator. Of course, if you still disagree with the translator, you can add comments as indicated above.</p> </dd> 
<dt>- Fixing bugs</dt> 
<dd>Rename the <i>package.bug</i> file in your <i>Base_dir/bug</i> directory into <i>package.fix</i>. <p>Edit it with your favorite text editor. It contains all changes and comments of the reviewers.</p> <p>Lines beginning with `<b>&gt;&gt;</b>' are comments and doesn't have to be removed. Lines beginning with `<b>&gt;&gt;X+</b>' are suggested corrections, replace this by `<b>+&gt;X+</b>' if you want to validate it. Lines beginning with `<b>&gt;&gt;--</b>' are your last translation, replace this by `<b>+&gt;--</b>' if you don't want to accept suggested corrections.</p> <p>Run the script providing the <i>fix</i> command. It creates a new <i>package.tr</i> file in your <i>Base_dir/tr</i> directory containing the unchanged lines and the lines you have selected.</p> <p>To prevent collisions (reviewers sending review based on a different version than yours), don't send fixed descriptions too often (once a day should be fine), retrieve your mails and parse them just before fixing, send the fixed description as soon as possible afterward.</p> </dd>
</dl> 
<dl> 
<dt>- Sending files back to the ddts</dt> 
<dd>Run the script providing the <i>mail</i> command. <p>It sends descriptions from <i>package.tr</i> and <i>package.rev</i> files back to the ddts renaming them into <i>package.sent</i> and closing bugs if necessary.</p> </dd> 
<dt>- Sending commands to the server</dt> 
<dd>Run the script providing the commands you want to be sent to the server. It checks the commands and send them to the server. <p>Available commands:</p> </dd>
</dl> <dl> 
<dt>section <i>section name</i></dt> 
 
<dt>sget <i>package name</i></dt> 
 
<dt>get <i>package name</i></dt> 
 
<dt>get <i>number of packages</i></dt> 
 
<dt>review <i>package name</i></dt> 
 
<dt>review <i>number of packages</i></dt> 
 
<dt>getbug <i>list of bug numbers</i></dt> 
 
<dt>btsclose <i>list of bug numbers</i></dt> 
 
<dt>notification <i>list of languages</i></dt> 
 
<dt>listtranslatedpackages</dt> 
 
<dt>status</dt> 
 
<dt>noneveraguide</dt> 
 
<dt>neveraguide</dt> 
 
<dt>noguide</dt> 
 
<dt>guide</dt> 

</dl> <p>In each set: <i>sget</i>/<i>get</i>/<i>review</i>/<i>getbug</i>/<i>btsclose</i>/<i>notification</i>, <i>noneveraguide</i>/<i>neveraguide</i> and <i>noguide</i>/<i>guide</i>, only the first found command is used. The script automatically adds language, encoding and mail address (<i>Mail_in</i>) if requested, <i>noguide</i> is default.</p>
<p>Due to server limitation, to avoid risk of deny of service attack, you cannot receive for more than 9 new documents at the same time. The script does not check for this, but the server will.</p>
<p>For <i>sget</i>, <i>get</i>, <i>review</i>, <i>status</i> and <i>listtranslatedpackages</i> you have either to define the <i>$Language</i><i></i> variable in you <i>.ddtcrc</i> configuration file, or to provide a language extension via the <i>--lang</i> or <i>-l</i> option.</p> <dl> 
<dt>- Cleaning directories</dt> 
<dd>Run the script providing the <i>clean</i> command. <p>It removes unnecessary files in ddtc directories but temporary one as this directory should be a system wide temporary directory cleaned via system scheduled threads, but for debugging reason.</p> </dd> 
<dt>- Getting statistics about my work</dt> 
<dd>Run the script providing the <i>stats</i> command. <p>It prints figures based on file counts, it may not be accurate if directory cleaning has not been made before.</p> </dd>
</dl> <h2>OPTIONS</h2>
<p>Verbosity level:</p>
<dl> 
<dt><i>-q, --quiet</i></dt> 
<dd>quiet mode</dd> 
<dt><i>-v</i></dt> 
<dd>verbose, start at level <i>$Debug</i><i> + 1</i>, add more for more verbosity (see below)</dd> 
<dt><i>--verbose n</i></dt> 
<dd>set verbosity level to <i>n</i> (see below)</dd>
</dl>
<p>cc mails to one-self:</p>
<dl> 
<dt><i>-s, --mail-self</i></dt> 
<dd>send mails also to oneself</dd> 
<dt><i>-n, --nomail-self</i></dt> 
<dd>don't send mails to oneself</dd>
</dl>
<p>other:</p>
<dl> 
<dt><i>-l, --lang</i></dt> 
<dd>language extension to use when asking for new documents to translate or to review</dd> 
<dt><i>--ddtc-bug</i></dt> 
<dd>send review in special format. Ask your language coordinator before using this option.</dd> 
<dt><i>--noddtc-bug</i></dt> 
<dd>send review in standard format.</dd> 
<dt><i>-V, --version</i></dt> 
<dd>print version and exit</dd> 
<dt><i>-h, --help</i></dt> 
<dd>print usage and exit</dd>
</dl> <h3>Verbosity Level</h3>
<dl> 
<dt><i>0</i> quiet</dt> 
<dd>only warnings and errors</dd> 
<dt><i>1</i> normal</dt> 
<dd>package names, reviewer/translator names and bugs numbers</dd> 
<dt><i>2</i> reserved</dt> 
<dd>for internal use</dd> 
<dt><i>3</i> debug normal</dt> 
<dd>names of subroutines</dd> 
<dt><i>4</i> debug verbose</dt> 
<dd>names and short arguments of subroutines</dd> 
<dt><i>5</i> debug very verbose</dt> 
<dd>names, arguments and return values of subroutines</dd> 
<dt><i>9</i> debug don't send mails</dt> 
<dd>same as 5 but send mails to oneself instead of ddts</dd>
</dl>
<p>level 5 and 9 are really verbose, so you should direct the output to a file.</p> <h2>SEE ALSO</h2>
<p><b>ddtcrc</b>(5).</p>
<p>http://ddtp.debian.org/ddtp-text/misc/ddts-faq.txt.</p>
<p>http://ddtp.debian.org/ddtp-text/guides/guide.txt.</p>
<p>http://ddtp.debian.org/ddtp-text/guides/review.txt.</p> <h2>AUTHOR</h2>
<p>Nicolas Bertolissio &lt;bertol@debian.org&gt;</p>

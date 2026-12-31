---

title: "gramps(1)"
name: "gramps"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gramps/"
description: "gramps – Genealogical Research and Analysis Management Programming System."
---

<p>gramps – Genealogical Research and Analysis Management Programming System.</p> <h2>SYNOPSIS</h2>
<pre><code>gramps [-? | --help] [--usage] [--version] [-l] [-L] [-u | --force-unlock] [-O | --open=DATABASE [-f | --format=FORMAT]] [-i | --import=FILE [-f | --format=FORMAT]] [--remove=FAMILY_TREE_PATTERN] [-e | --export=FILE [-f | --format=FORMAT]] [-a | --action=ACTION] [-p | --options=OPTION-STRING]] [FILE] [--version]</code></pre><h2>DESCRIPTION</h2>
<p>Gramps is a Free, Open Source genealogy program. It is written in Python, using the GTK+/GNOME interface. Gramps should seem familiar to anyone who has used other genealogy programs before such as Family Tree Maker™, Personal Ancestral Files™, or the GNU Geneweb. It supports importing of the ever-popular GEDCOM format which is used worldwide by almost all other genealogy software.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>gramps</b> <i>FILE</i></b></dt> 
<dd>When <i>FILE</i> is given (without any flags) as a family tree name or as a family tree database directory, then it is opened and an interactive session is started. If <i>FILE</i> is a file format understood by Gramps, an empty family tree is created whose name is based on the <i>FILE</i> name, and the data is imported into it. Any other options are ignored. This way of launching is suitable for using gramps as a handler for genealogical data in e.g. web browsers. This invocation can accept any data format native to gramps; see below.</dd> 
<dt><b><b>-f</b>, <b>--format</b>=<i>FORMAT</i></b></dt> 
<dd>Explicitly specify format of <i>FILE</i> given by preceding <b>-i</b> or <b>-e</b> option. If the <b>-f</b> option is not given for any <i>FILE</i>, the format of that file is guessed according to its extension or MIME type. <p>Formats available for export are <b>gramps-xml</b> (guessed if <i>FILE</i> ends with <i>.gramps</i>), <b>gedcom</b> (guessed if <i>FILE</i> ends with <i>.ged</i>), or any file export available through the Gramps plugin system.</p> <p>Formats available for import are <b>gramps-xml</b>, <b>gedcom</b>, <b>gramps-pkg</b> (guessed if <i>FILE</i> ends with <i>.gpkg</i>), and <b>geneweb</b> (guessed if <i>FILE</i> ends with <i>.gw</i>).</p> <p>Formats available for export are <b>gramps-xml</b>, <b>gedcom</b>, <b>gramps-pkg</b>, <b>wft</b> (guessed if <i>FILE</i> ends with <i>.wft</i>), <b>geneweb</b>.</p> </dd> 
<dt><b><b>-l</b></b></dt> 
<dd>Print a list of known family trees.</dd> 
<dt><b><b>-L</b></b></dt> 
<dd>Print a detailed list of known family trees.</dd> 
<dt><b><b>-u</b>, <b>--force-unlock</b></b></dt> 
<dd>Unlock a locked database.</dd> 
<dt><b><b>-O</b>, <b>--open</b>=<i>DATABASE</i></b></dt> 
<dd>Open <i>DATABASE</i> which must be an existing database directory or existing family tree name. If no action, import, or export options are given on the command line, then an interactive session is started using that database.</dd> 
<dt><b><b>-i</b>, <b>--import</b>=<i>FILE</i></b></dt> 
<dd>Import data from <i>FILE</i>. If no database was specified, then an empty database is created called Family Tree <i>x</i> (where <i>x</i> is an incrementing number). <p>When more than one input file is given, each has to be preceded by a <b>-i</b> flag. The files are imported in the specified order, e.g., <b>-i</b> <i>FILE1</i> <b>-i</b> <i>FILE2</i> and <b>-i</b> <i>FILE2</i> <b>-i</b> <i>FILE1</i> might produce different gramps IDs in the resulting database.</p> </dd> 
<dt><b><b>-e</b>, <b>--export</b>=<i>FILE</i></b></dt> 
<dd>Export data into <i>FILE</i>. For <b>gramps-xml</b>, <b>gedcom</b>, <b>wft</b>, <b>gramps-pkg</b>, and <b>geneweb</b>, the <i>FILE</i> is the name of the resulting file. <p>When more than one output file is given, each has to be preceded by a <b>-e</b> flag. The files are written one by one, in the specified order.</p> </dd> 
<dt><b><b>-a</b>, <b>--action</b>=<i>ACTION</i></b></dt> 
<dd>Perform <i>ACTION</i> on the imported data. This is done after all imports are successfully completed. Currently available actions are <b>summary</b> (same as Reports→View→Summary), <b>check</b> (same as Tools→Database Processing→Check and Repair), <b>report</b> (generates report), and tool (runs a plugin tool). Both <b>report</b> and <b>tool</b> need the <i>OPTION-STRING</i> supplied by the <b>-p</b> flag). <p>The <i>OPTION-STRING</i> should satisfy the following conditions:</p> </dd>
</dl> <ul> <li>It should not contain any spaces.</li> <li>If some arguments need to include spaces, the string should be enclosed with quotation marks, following shell syntax.</li> <li>The option string is a list of pairs with name and value (separated by an equals sign).</li> <li>The name and value pairs must be separated by commas.</li>
</ul>
<p>Most of the report or tools options are specific for each report or tool. However, there are some common options.</p> <dl> 
<dt><b><b>name</b>=<i>name</i></b></dt> 
<dd>This mandatory option determines which report or tool will be run. If the supplied <i>name</i> does not correspond to any available report or tool, an error message will be printed followed by the list of available reports or tools (depending on the <i>ACTION</i>).</dd> 
<dt><b><b>show</b>=<b>all</b></b></dt> 
<dd>This will produce the list of names for all options available for a given report or tool.</dd> 
<dt><b><b>show</b>=<i>optionname</i></b></dt> 
<dd>This will print the description of the functionality supplied by <i>optionname</i>, as well as what are the acceptable types and values for this option.</dd>
</dl>
<p>Use the above options to find out everything about a given report.</p>
<p>When more than one output action is given, each has to be preceded by a <b>-a</b> flag. The actions are performed one by one, in the specified order.</p>
<dl> 
<dt><b><b>-d</b>, <b>--debug</b>=<i>LOGGER_NAME</i></b></dt> 
<dd>Enable debug logs for development and testing. Look at the source code for details.</dd> 
<dt><b><b>--version</b></b></dt> 
<dd>Print the version number of gramps and then exits.</dd>
</dl><h2>OPERATION</h2>
<p>If the first argument on the command line does not start with dash (i.e., no flag), gramps will attempt to open the file with the name given by the first argument and start an interactive session, ignoring the rest of the command line arguments.</p>
<p>If the <b>-O</b> flag is given, then gramps will try opening the supplied database and then work with that data, as instructed by the further command line parameters.</p>
<p>With or without the <b>-O</b> flag, further imports, exports, and actions may be specified on the command line by using <b>-i</b>, <b>-e</b>, and <b>-a</b> flags.</p>
<p>The order of <b>-i</b>, <b>-e</b>, or <b>-a</b> options does not matter. The actual order they are processed always is: all imports (if any) → all actions (if any) → all exports (if any). But opening must always be first!</p>
<p>If no <b>-O</b> or <b>-i</b> option is given, gramps will launch its main window and start the usual interactive session with an empty database, since there is no data to process anyway.</p>
<p>If no <b>-e</b> or <b>-a</b> options are given, gramps will launch its main window and start the usual interactive session with the database resulting from all imports. This database resides in the <i>import_db.grdb</i> under the <i>~/.gramps/import</i> directory.</p>
<p>Any errors encountered during import, export, or action will be dumped either to <i>stdout</i> (if these are exceptions handled by gramps) or to <i>stderr</i> (if these are not handled). Use usual shell redirections of <i>stdout</i> and <i>stderr</i> to save messages and errors to files.</p> <h2>EXAMPLES</h2>
<p>To open an existing family tree and import an xml file into it, one may type:</p> 
<pre>gramps -O 'My Family Tree' -i ~/db3.gramps
</pre>
<p>The above changes the opened family tree. To do the same, but import both in a temporary family tree and start an interactive session, one may type:</p> 
<pre>gramps -i 'My Family Tree' -i ~/db3.gramps
</pre>
<p>To import four databases (whose formats can be determined from their names) and then check the resulting database for errors, one may type:</p> 
<pre>gramps -i file1.ged -i file2.tgz -i ~/db3.gramps -i file4.wft -a check
</pre>
<p>To explicitly specify the formats in the above example, append filenames with appropriate <b>-f</b> options:</p> 
<pre>gramps -i file1.ged -f gedcom -i file2.tgz -f gramps-pkg \
-i ~/db3.gramps -f gramps-xml -i file4.wft -f wft -a check
</pre>
<p>To record the database resulting from all imports, supply a <b>-e</b> flag (use <b>-f</b> if the filename does not allow gramps to guess the format):</p> 
<pre>gramps -i file1.ged -i file2.tgz -e ~/new-package -f gramps-pkg
</pre>
<p>To import three databases and start an interactive gramps session with the result:</p> 
<pre>gramps -i file1.ged -i file2.tgz -i ~/db3.gramps
</pre>
<p>To run the Verify tool from the commandline and output the result to <i>stdout</i>:</p> 
<pre>gramps -O 'My Family Tree' -a tool -p name= verify
</pre>
<p>Finally, to start a normal interactive session type:</p> 
<pre>gramps
</pre>
<h2>ENVIRONMENT VARIABLES</h2>
<p>The program checks whether these environment variables are set:</p> <dl> 
<dt><b><b>LANG</b></b></dt> 
<dd>Describe which language to use. E.g., for the Polish language this variable has to be set to <i>pl_PL.UTF-8</i>.</dd> 
<dt><b><b>GRAMPSHOME</b></b></dt> 
<dd>Force Gramps to use the specified directory to keep program settings and databases in. By default, this variable is not set and gramps assumes that the folder with all databases and profile settings should be created within the user profile folder (described by environment variable <i>HOME</i> for Linux or <i>USERPROFILE</i> for Windows 2000/XP).</dd> 
<dt><b><b>CONCEPTS</b></b></dt> 
<dd>Supports a python-based plugin system, allowing import and export writers, report generators, tools, and display filters to be added without modification of the main program. <p>In addition to generating direct printer output, report generators also target other output formats, such as <i>LibreOffice</i>, <i>AbiWord</i>, <i>HTML</i>, or <i>LaTeX</i> to allow the users to modify the format to suit their needs.</p> </dd>
</dl><h2>FILES</h2> <p><i>${PREFIX}/bin/gramps</i></p><p><i>${PREFIX}/lib/python3/dist-packages/gramps/</i></p>
<p><i>${PREFIX}/share/</i></p>
<p><i>${HOME}/.gramps</i></p>
<h2>AUTHORS</h2>
<p>Donald Allingham &lt;<i>don@gramps-project.org</i>&gt; <i>https://www.gramps-project.org/</i></p>
<p>This man page was originally written by: Brandon L. Griffith &lt;<i>brandon@debian.org</i>&gt; for inclusion in the Debian GNU/Linux system.</p>
<p>This man page is currently maintained by: Gramps project &lt;<i>xxx@gramps-project.org</i>&gt;</p> <h2>DOCUMENTATION</h2>
<p>The user documentation is available through a web browser in the form of the Gramps Manual.</p>
<p>The developer documentation can be found on the <i>https://www.gramps-project.org/wiki/index.php/Portal:Developers</i> portal.</p>

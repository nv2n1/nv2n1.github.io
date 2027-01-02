---
title: "jshell(1)"
name: "jshell"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jshell/"
description: "jshell – interactively evaluate declarations, statements, and expressions of the Java programming language in a read-eval-print loop (REPL)"
---

<p>jshell – interactively evaluate declarations, statements, and expressions of the Java programming language in a read-eval-print loop (REPL)</p> <h2>SYNOPSIS</h2>
<p>jshell [options] [load-files]</p><dl> 
<dt><i>options</i></dt> 
<dd>Command-line options, separated by spaces. See <b>Options for jshell</b>.</dd> 
<dt><i>load-files</i></dt> 
<dd>One or more scripts to run when the tool is started. Scripts can contain any valid code snippets or JShell commands.</dd>
</dl><p>The script can be a local file or one of following predefined scripts:</p><dl> 
<dt>DEFAULT</dt> 
<dd>Loads the default entries, which are commonly used as imports.</dd> 
<dt>JAVASE</dt> 
<dd>Imports all Java SE packages.</dd> 
<dt>PRINTING</dt> 
<dd>Defines print, println, and printf as jshell methods for use within the tool.</dd> 
<dt>TOOLING</dt> 
<dd>Defines javac, jar, and other methods for running JDK tools via their command-line interface within the jshell tool. For more than one script, use a space to separate the names. Scripts are run in the order in which they're entered on the command line. Command-line scripts are run after startup scripts. To run a script after JShell is started, use the /open command. To accept input from standard input and suppress the interactive I/O, enter a hyphen (-) for <i>load-files</i>. This option enables the use of the jshell tool in pipe chains.</dd>
</dl><h2>DESCRIPTION</h2>
<p>JShell provides a way to interactively evaluate declarations, statements, and expressions of the Java programming language, making it easier to learn the language, explore unfamiliar code and APIs, and prototype complex code. Java statements, variable definitions, method definitions, class definitions, import statements, and expressions are accepted. The bits of code entered are called snippets.</p>
<p>As snippets are entered, they're evaluated, and feedback is provided. Feedback varies from the results and explanations of actions to nothing, depending on the snippet entered and the feedback mode chosen. Errors are described regardless of the feedback mode. Start with the verbose mode to get the most feedback while learning the tool.</p>
<p>Command-line options are available for configuring the initial environment when JShell is started. Within JShell, commands are available for modifying the environment as needed.</p>
<p>Existing snippets can be loaded from a file to initialize a JShell session, or at any time within a session. Snippets can be modified within the session to try out different variations and make corrections. To keep snippets for later use, save them to a file.</p> <h2>OPTIONS FOR JSHELL</h2>
<dl> 
<dt>--add-exports <i>module</i>/<i>package</i></dt> 
<dd>Specifies a package to be considered as exported from its defining module.</dd> 
<dt>--add-modules <i>module</i>[,<i>module</i>...]</dt> 
<dd>Specifies the root modules to resolve in addition to the initial module.</dd> 
<dt>-C<i>flag</i></dt> 
<dd>passes <i>flag</i> to the Java compiler inside JShell. For example, -C-Xlint enables all the recommended lint warnings, and -C--release=&lt;N&gt; compiles for Java SE N, as if --release N was specified.</dd> 
<dt>--class-path <i>path</i></dt> 
<dd>Specifies the directories and archives that are searched to locate class files. This option overrides the path in the CLASSPATH environment variable. If the environment variable isn't set and this option isn't used, then the current directory is searched. For Linux and macOS, use a colon (:) to separate items in the path. For Windows, use a semicolon (;) to separate items.</dd> 
<dt>--enable-preview</dt> 
<dd>Allows code to depend on the preview features of this release.</dd> 
<dt>--execution <i>specification</i></dt> 
<dd>Specifies an alternate execution engine, where <i>specification</i> is an ExecutionControl spec. See the documentation of the package jdk.jshell.spi for the syntax of the spec.</dd> 
<dt>--feedback <i>mode</i></dt> 
<dd>Sets the initial level of feedback provided in response to what's entered. The initial level can be overridden within a session by using the /set feedback <i>mode</i> command. The default is normal.</dd>
</dl>
<p>The following values are valid for <i>mode</i>:</p><dl> 
<dt>verbose</dt> 
<dd>Provides detailed feedback for entries. Additional information about the action performed is displayed after the result of the action. The next prompt is separated from the feedback by a blank line.</dd> 
<dt>normal</dt> 
<dd>Provides an average amount of feedback. The next prompt is separated from the feedback by a blank line.</dd> 
<dt>concise</dt> 
<dd>Provides minimal feedback. The next prompt immediately follows the code snippet or feedback.</dd> 
<dt>silent</dt> 
<dd>Provides no feedback. The next prompt immediately follows the code snippet.</dd> 
<dt><i>custom</i></dt> 
<dd>Provides custom feedback based on how the mode is defined. Custom feedback modes are created within JShell by using the /set mode command.</dd>
</dl> <dl> 
<dt>--help or -h or -?</dt> 
<dd>Prints a summary of standard options and exits the tool.</dd> 
<dt>--help-extra or -X</dt> 
<dd>Prints a summary of nonstandard options and exits the tool. Nonstandard options are subject to change without notice.</dd> 
<dt>-J<i>flag</i></dt> 
<dd>passes <i>flag</i> to the runtime system, but has no effect on the execution of code snippets. To specify flags that affect the execution of code snippets, use -R<i>flag</i>. Alternatively, use -J<i>flag</i> with --execution local.</dd> 
<dt>--module-path <i>modulepath</i></dt> 
<dd>Specifies where to find application modules. For Linux and macOS, use a colon (:) to separate items in the path. For Windows, use a semicolon (;) to separate items.</dd> 
<dt>--no-startup</dt> 
<dd>Prevents startup scripts from running when JShell starts. Use this option to run only the scripts entered on the command line when JShell is started, or to start JShell without any preloaded information if no scripts are entered. This option can't be used if the --startup option is used.</dd> 
<dt>-q</dt> 
<dd>Sets the feedback mode to concise, which is the same as entering --feedback concise.</dd> 
<dt>-R<i>flag</i></dt> 
<dd>passes <i>flag</i> to the runtime system only when code snippets are executed. For example, -R-Dfoo=bar means that execution of the snippet System.getProperty(&quot;foo&quot;) will return &quot;bar&quot;.</dd> 
<dt>-s</dt> 
<dd>Sets the feedback mode to silent, which is the same as entering --feedback silent.</dd> 
<dt>--show-version</dt> 
<dd>Prints version information and enters the tool.</dd> 
<dt>--startup <i>file</i></dt> 
<dd>Overrides the default startup script for this session. The script can contain any valid code snippets or commands.</dd>
</dl>
<p>The script can be a local file or one of the following predefined scripts:</p><dl> 
<dt>DEFAULT</dt> 
<dd>Loads the default entries, which are commonly used as imports.</dd> 
<dt>JAVASE</dt> 
<dd>Imports all Java SE packages.</dd> 
<dt>PRINTING</dt> 
<dd>Defines print, println, and printf as jshell methods for use within the tool.</dd> 
<dt>TOOLING</dt> 
<dd>Defines javac, jar, and other methods for running JDK tools via their command-line interface within the jshell tool. For more than one script, provide a separate instance of this option for each script. Startup scripts are run when JShell is first started and when the session is restarted with the /reset, /reload, or /env command. Startup scripts are run in the order in which they're entered on the command line. This option can't be used if the --no-startup option is used.</dd>
</dl> <dl> 
<dt>-v</dt> 
<dd>Sets the feedback mode to verbose, which is the same as entering --feedback verbose.</dd> 
<dt>--version</dt> 
<dd>Prints version information and exits the tool.</dd>
</dl> <h2>JSHELL COMMANDS</h2>
<p>Within the jshell tool, commands are used to modify the environment and manage code snippets.</p>
<dl> 
<dt>/drop {<i>name</i>|<i>id</i>|<i>startID</i>-<i>endID</i>} [{<i>name</i>|<i>id</i>|<i>startID</i>-<i>endID</i>}...]</dt> 
<dd>Drops snippets identified by name, ID, or ID range, making them inactive. For a range of IDs, provide the starting ID and ending ID separated with a hyphen. To provide a list, separate the items in the list with a space. Use the /list command to see the IDs of code snippets.</dd> 
<dt>/edit [<i>option</i>]</dt> 
<dd>Opens an editor. If no option is entered, then the editor opens with the active snippets.</dd>
</dl>
<p>The following options are valid:</p><dl> 
<dt>{<i>name</i>|<i>id</i>|<i>startID</i>-<i>endID</i>} [{<i>name</i>|<i>id</i>|<i>startID</i>-<i>endID</i>}...]</dt> 
<dd>Opens the editor with the snippets identified by name, ID, or ID range. For a range of IDs, provide the starting ID and ending ID separated with a hyphen. To provide a list, separate the items in the list with a space. Use the /list command to see the IDs of code snippets.</dd> 
<dt>-all</dt> 
<dd>Opens the editor with all snippets, including startup snippets and snippets that failed, were overwritten, or were dropped.</dd> 
<dt>-start</dt> 
<dd>Opens the editor with startup snippets that were evaluated when JShell was started. To exit edit mode, close the editor window, or respond to the prompt provided if the -wait option was used when the editor was set. Use the /set editor command to specify the editor to use. If no editor is set, then the following environment variables are checked in order: JSHELLEDITOR, VISUAL, and EDITOR. If no editor is set in JShell and none of the editor environment variables is set, then a simple default editor is used.</dd>
</dl> <dl> 
<dt>/env [<i>options</i>]</dt> 
<dd>Displays the environment settings, or updates the environment settings and restarts the session. If no option is entered, then the current environment settings are displayed. If one or more options are entered, then the session is restarted as follows:</dd>
</dl> <ul> <li>Updates the environment settings with the provided options.</li> <li>Resets the execution state.</li> <li>Runs the startup scripts.</li> <li>Silently replays the history in the order entered. The history includes all valid snippets or /drop commands entered at the jshell prompt, in scripts entered on the command line, or scripts entered with the /open command. Environment settings entered on the command line or provided with a previous /reset, /env, or /reload command are maintained unless an <i>option</i> is entered that overwrites the setting. The following options are valid:</li>
</ul>
<dl> 
<dt>--add-modules <i>module</i>[,<i>module</i>...]</dt> 
<dd>Specifies the root modules to resolve in addition to the initial module.</dd> 
<dt>--add-exports <i>source-module</i>/<i>package</i>=<i>target-module</i>[,<i>target-module</i>]*</dt> 
<dd>Adds an export of <i>package</i> from <i>source-module</i> to <i>target-module</i>.</dd> 
<dt>--class-path <i>path</i></dt> 
<dd>Specifies the directories and archives that are searched to locate class files. This option overrides the path in the CLASSPATH environment variable. If the environment variable isn't set and this option isn't used, then the current directory is searched. For Linux and macOS, use a colon (:) to separate items in the path. For Windows, use a semicolon (;) to separate items.</dd> 
<dt>--module-path <i>modulepath</i></dt> 
<dd>Specifies where to find application modules. For Linux and macOS, use a colon (:) to separate items in the path. For Windows, use a semicolon (;) to separate items.</dd>
</dl> <dl> 
<dt>/exit [<i>integer-expression-snippet</i>]</dt> 
<dd>Exits the tool. If no snippet is entered, the exit status is zero. If a snippet is entered and the result of the snippet is an integer, the result is used as the exit status. If an error occurs, or the result of the snippet is not an integer, an error is displayed and the tool remains active.</dd> 
<dt>/history</dt> 
<dd>Displays what was entered in this session.</dd> 
<dt>/help [<i>command</i>|<i>subject</i>]</dt> 
<dd>Displays information about commands and subjects. If no options are entered, then a summary of information for all commands and a list of available subjects are displayed. If a valid command is provided, then expanded information for that command is displayed. If a valid subject is entered, then information about that subject is displayed.</dd>
</dl>
<p>The following values for <i>subject</i> are valid:</p><dl> 
<dt>context</dt> 
<dd>Describes the options that are available for configuring the environment.</dd> 
<dt>intro</dt> 
<dd>Provides an introduction to the tool.</dd> 
<dt>shortcuts</dt> 
<dd>Describes keystrokes for completing commands and snippets. See <b>Input Shortcuts</b>.</dd>
</dl> <dl> 
<dt>/imports</dt> 
<dd>Displays the current active imports, including those from the startup scripts and scripts that were entered on the command line when JShell was started.</dd> 
<dt>/list [<i>option</i>]</dt> 
<dd>Displays a list of snippets and their IDs. If no option is entered, then all active snippets are displayed, but startup snippets aren't.</dd>
</dl>
<p>The following options are valid:</p><dl> 
<dt>{<i>name</i>|<i>id</i>|<i>startID</i>-<i>endID</i>} [{<i>name</i>|<i>id</i>|<i>startID</i>-<i>endID</i>}...]</dt> 
<dd>Displays the snippets identified by name, ID, or ID range. For a range of IDs, provide the starting ID and ending ID separated with a hyphen. To provide a list, separate the items in the list with a space.</dd> 
<dt>-all</dt> 
<dd>Displays all snippets, including startup snippets and snippets that failed, were overwritten, or were dropped. IDs that begin with s are startup snippets. IDs that begin with e are snippets that failed.</dd> 
<dt>-start</dt> 
<dd>Displays startup snippets that were evaluated when JShell was started.</dd>
</dl> <dl> 
<dt>/methods [<i>option</i>]</dt> 
<dd>Displays information about the methods that were entered. If no option is entered, then the name, parameter types, and return type of all active methods are displayed.</dd>
</dl>
<p>The following options are valid:</p><dl> 
<dt>{<i>name</i>|<i>id</i>|<i>startID</i>-<i>endID</i>} [{<i>name</i>|<i>id</i>|<i>startID</i>-<i>endID</i>}...]</dt> 
<dd>Displays information for methods identified by name, ID, or ID range. For a range of IDs, provide the starting ID and ending ID separated with a hyphen. To provide a list, separate the items in the list with a space. Use the /list command to see the IDs of code snippets.</dd> 
<dt>-all</dt> 
<dd>Displays information for all methods, including those added when JShell was started, and methods that failed, were overwritten, or were dropped.</dd> 
<dt>-start</dt> 
<dd>Displays information for startup methods that were added when JShell was started.</dd>
</dl> <dl> 
<dt>/open <i>file</i></dt> 
<dd>Opens the script specified and reads the snippets into the tool. The script can be a local file or one of the following predefined scripts:</dd>
</dl> <dl> 
<dt>DEFAULT</dt> 
<dd>Loads the default entries, which are commonly used as imports.</dd> 
<dt>JAVASE</dt> 
<dd>Imports all Java SE packages.</dd> 
<dt>PRINTING</dt> 
<dd>Defines print, println, and printf as jshell methods for use within the tool.</dd> 
<dt>TOOLING</dt> 
<dd>Defines javac, jar, and other methods for running JDK tools via their command-line interface within the jshell tool.</dd>
</dl> <dl> 
<dt>/reload [<i>options</i>]</dt> 
<dd>Restarts the session as follows:</dd>
</dl> <ul> <li>Updates the environment settings with the provided options, if any.</li> <li>Resets the execution state.</li> <li>Runs the startup scripts.</li> <li>Replays the history in the order entered. The history includes all valid snippets or /drop commands entered at the jshell prompt, in scripts entered on the command line, or scripts entered with the /open command. Environment settings entered on the command line or provided with a previous /reset, /env, or /reload command are maintained unless an <i>option</i> is entered that overwrites the setting. The following options are valid:</li>
</ul>
<dl> 
<dt>--add-modules <i>module</i>[,<i>module</i>...]</dt> 
<dd>Specifies the root modules to resolve in addition to the initial module.</dd> 
<dt>--add-exports <i>source-module</i>/<i>package</i>=<i>target-module</i>[,<i>target-module</i>]*</dt> 
<dd>Adds an export of <i>package</i> from <i>source-module</i> to <i>target-module</i>.</dd> 
<dt>--class-path <i>path</i></dt> 
<dd>Specifies the directories and archives that are searched to locate class files. This option overrides the path in the CLASSPATH environment variable. If the environment variable isn't set and this option isn't used, then the current directory is searched. For Linux and macOS, use a colon (:) to separate items in the path. For Windows, use a semicolon (;) to separate items.</dd> 
<dt>--module-path <i>modulepath</i></dt> 
<dd>Specifies where to find application modules. For Linux and macOS, use a colon (:) to separate items in the path. For Windows, use a semicolon (;) to separate items.</dd> 
<dt>-quiet</dt> 
<dd>Replays the valid history without displaying it. Errors are displayed.</dd> 
<dt>-restore</dt> 
<dd>Resets the environment to the state at the start of the previous run of the tool or to the last time a /reset, /reload, or /env command was executed in the previous run. The valid history since that point is replayed. Use this option to restore a previous JShell session.</dd>
</dl> <dl> 
<dt>/reset [<i>options</i>]</dt> 
<dd>Discards all entered snippets and restarts the session as follows:</dd>
</dl> <ul> <li>Updates the environment settings with the provided options, if any.</li> <li>Resets the execution state.</li> <li>Runs the startup scripts. History is not replayed. All code that was entered is lost. Environment settings entered on the command line or provided with a previous /reset, /env, or /reload command are maintained unless an <i>option</i> is entered that overwrites the setting. The following options are valid:</li>
</ul>
<dl> 
<dt>--add-modules <i>module</i>[,<i>module</i>...]</dt> 
<dd>Specifies the root modules to resolve in addition to the initial module.</dd> 
<dt>--add-exports <i>source-module</i>/<i>package</i>=<i>target-module</i>[,<i>target-module</i>]*</dt> 
<dd>Adds an export of <i>package</i> from <i>source-module</i> to <i>target-module</i>.</dd> 
<dt>--class-path <i>path</i></dt> 
<dd>Specifies the directories and archives that are searched to locate class files. This option overrides the path in the CLASSPATH environment variable. If the environment variable isn't set and this option isn't used, then the current directory is searched. For Linux and macOS, use a colon (:) to separate items in the path. For Windows, use a semicolon (;) to separate items.</dd> 
<dt>--module-path <i>modulepath</i></dt> 
<dd>Specifies where to find application modules. For Linux and macOS, use a colon (:) to separate items in the path. For Windows, use a semicolon (;) to separate items.</dd>
</dl> <dl> 
<dt>/save [<i>options</i>] <i>file</i></dt> 
<dd>Saves snippets and commands to the file specified. If no options are entered, then active snippets are saved.</dd>
</dl>
<p>The following options are valid:</p><dl> 
<dt>{<i>name</i>|<i>id</i>|<i>startID</i>-<i>endID</i>} [{<i>name</i>|<i>id</i>|<i>startID</i>-<i>endID</i>}...]</dt> 
<dd>Saves the snippets and commands identified by name, ID, or ID range. For a range of IDs, provide the starting ID and ending ID separated with a hyphen. To provide a list, separate the items in the list with a space. Use the /list command to see the IDs of the code snippets.</dd> 
<dt>-all</dt> 
<dd>Saves all snippets, including startup snippets and snippets that were overwritten or failed.</dd> 
<dt>-history</dt> 
<dd>Saves the sequential history of all commands and snippets entered in the current session.</dd> 
<dt>-start</dt> 
<dd>Saves the current startup settings. If no startup scripts were provided, then an empty file is saved.</dd>
</dl> <dl> 
<dt>/set [<i>setting</i>]</dt> 
<dd>Sets configuration information, including the external editor, startup settings, and feedback mode. This command is also used to create a custom feedback mode with customized prompt, format, and truncation values. If no setting is entered, then the current setting for the editor, startup settings, and feedback mode are displayed.</dd>
</dl>
<p>The following values are valid for setting:</p><dl> 
<dt>editor [<i>options</i>] [<i>command</i>]</dt> 
<dd>Sets the command used to start an external editor when the /edit command is entered. The command can include command arguments separated by spaces. If no command or options are entered, then the current setting is displayed.</dd>
</dl>
<p>The following options are valid:</p><dl> 
<dt>-default</dt> 
<dd>Sets the editor to the default editor provided with JShell. This option can't be used if a command for starting an editor is entered.</dd> 
<dt>-delete</dt> 
<dd>Sets the editor to the one in effect when the session started. If used with the -retain option, then the retained editor setting is deleted and the editor is set to the first of the following environment variables found: JSHELLEDITOR, VISUAL, or EDITOR. If none of the editor environment variables are set, then this option sets the editor to the default editor.</dd>
</dl>
<p>This option can't be used if a command for starting an editor is entered.</p>
<dl> 
<dt>-retain</dt> 
<dd>Saves the editor setting across sessions. If no other option or a command is entered, then the current setting is saved.</dd> 
<dt>-wait</dt> 
<dd>Prompts the user to indicate when editing is complete. Otherwise control returns to JShell when the editor exits. Use this option if the editor being used exits immediately, for example, when an edit window already exists. This option is valid only when a command for starting an editor is entered.</dd>
</dl> <dl> 
<dt>feedback [<i>mode</i>]</dt> 
<dd>Sets the feedback mode used to respond to input. If no mode is entered, then the current mode is displayed.</dd>
</dl>
<p>The following modes are valid: concise, normal, silent, verbose, and any custom mode created with the /set mode command.</p>
<dl> 
<dt>format <i>mode</i> <i>field</i> &quot;<i>format-string</i>&quot; <i>selector</i></dt> 
<dd>Sets the format of the feedback provided in response to input. If no mode is entered, then the current formats for all fields for all feedback modes are displayed. If only a mode is entered, then the current formats for that mode are displayed. If only a mode and field are entered, then the current formats for that field are displayed.</dd>
</dl>
<p>To define a format, the following arguments are required:</p><dl> 
<dt><i>mode</i></dt> 
<dd>Specifies a feedback mode to which the response format is applied. Only custom modes created with the /set mode command can be modified.</dd> 
<dt><i>field</i></dt> 
<dd>Specifies a context-specific field to which the response format is applied. The fields are described in the online help, which is accessed from JShell using the /help /set format command.</dd> 
<dt>&quot;<i>format-string</i>&quot;</dt> 
<dd>Specifies the string to use as the response format for the specified field and selector. The structure of the format string is described in the online help, which is accessed from JShell using the /help /set format command.</dd> 
<dt><i>selector</i></dt> 
<dd>Specifies the context in which the response format is applied. The selectors are described in the online help, which is accessed from JShell using the /help /set format command.</dd>
</dl> <dl> 
<dt>mode [<i>mode-name</i>] [<i>existing-mode</i>] [<i>options</i>]</dt> 
<dd>Creates a custom feedback mode with the mode name provided. If no mode name is entered, then the settings for all modes are displayed, which includes the mode, prompt, format, and truncation settings. If the name of an existing mode is provided, then the settings from the existing mode are copied to the mode being created.</dd>
</dl>
<p>The following options are valid:</p><dl> 
<dt>-command|-quiet</dt> 
<dd>Specifies the level of feedback displayed for commands when using the mode. This option is required when creating a feedback mode. Use -command to show information and verification feedback for commands. Use -quiet to show only essential feedback for commands, such as error messages.</dd> 
<dt>-delete</dt> 
<dd>Deletes the named feedback mode for this session. The name of the mode to delete is required. To permanently delete a retained mode, use the -retain option with this option. Predefined modes can't be deleted.</dd> 
<dt>-retain</dt> 
<dd>Saves the named feedback mode across sessions. The name of the mode to retain is required. Configure the new feedback mode using the /set prompt, /set format, and /set truncation commands. To start using the new mode, use the /set feedback command.</dd>
</dl> <dl> 
<dt>prompt <i>mode</i> &quot;<i>prompt-string</i>&quot; &quot;<i>continuation-prompt-string</i>&quot;</dt> 
<dd>Sets the prompts for input within JShell. If no mode is entered, then the current prompts for all feedback modes are displayed. If only a mode is entered, then the current prompts for that mode are displayed.</dd>
</dl>
<p>To define a prompt, the following arguments are required:</p><dl> 
<dt><i>mode</i></dt> 
<dd>Specifies the feedback mode to which the prompts are applied. Only custom modes created with the /set mode command can be modified.</dd> 
<dt>&quot;<i>prompt-string</i>&quot;</dt> 
<dd>Specifies the string to use as the prompt for the first line of input.</dd> 
<dt>&quot;<i>continuation-prompt-string</i>&quot;</dt> 
<dd>Specifies the string to use as the prompt for the additional input lines needed to complete a snippet.</dd>
</dl> <dl> 
<dt>start [-retain] [<i>file</i> [<i>file</i>...]|<i>option</i>]</dt> 
<dd>Sets the names of the startup scripts used when the next /reset, /reload, or /env command is entered. If more than one script is entered, then the scripts are run in the order entered. If no scripts or options are entered, then the current startup settings are displayed.</dd>
</dl>
<p>The scripts can be local files or one of the following predefined scripts:</p><dl> 
<dt>DEFAULT</dt> 
<dd>Loads the default entries, which are commonly used as imports.</dd> 
<dt>JAVASE</dt> 
<dd>Imports all Java SE packages.</dd> 
<dt>PRINTING</dt> 
<dd>Defines print, println, and printf as jshell methods for use within the tool.</dd> 
<dt>TOOLING</dt> 
<dd>Defines javac, jar, and other methods for running JDK tools via their command-line interface within the jshell tool. The following options are valid:</dd> 
<dt>-default</dt> 
<dd>Sets the startup settings to the default settings.</dd> 
<dt>-none</dt> 
<dd>Specifies that no startup settings are used. Use the -retain option to save the start setting across sessions.</dd>
</dl> <dl> 
<dt>truncation <i>mode</i> <i>length</i> <i>selector</i></dt> 
<dd>Sets the maximum length of a displayed value. If no mode is entered, then the current truncation values for all feedback modes are displayed. If only a mode is entered, then the current truncation values for that mode are displayed.</dd>
</dl>
<p>To define truncation values, the following arguments are required:</p><dl> 
<dt><i>mode</i></dt> 
<dd>Specifies the feedback mode to which the truncation value is applied. Only custom modes created with the /set mode command can be modified.</dd> 
<dt><i>length</i></dt> 
<dd>Specifies the unsigned integer to use as the maximum length for the specified selector.</dd> 
<dt><i>selector</i></dt> 
<dd>Specifies the context in which the truncation value is applied. The selectors are described in the online help, which is accessed from JShell using the /help /set truncation command.</dd>
</dl> <dl> 
<dt>/types [<i>option</i>]</dt> 
<dd>Displays classes, interfaces, and enums that were entered. If no option is entered, then all current active classes, interfaces, and enums are displayed.</dd>
</dl>
<p>The following options are valid:</p><dl> 
<dt>{<i>name</i>|<i>id</i>|<i>startID</i>-<i>endID</i>} [{<i>name</i>|<i>id</i>|<i>startID</i>-<i>endID</i>}...]</dt> 
<dd>Displays information for classes, interfaces, and enums identified by name, ID, or ID range. For a range of IDs, provide the starting ID and ending ID separated with a hyphen. To provide a list, separate the items in the list with a space. Use the /list command to see the IDs of the code snippets.</dd> 
<dt>-all</dt> 
<dd>Displays information for all classes, interfaces, and enums, including those added when JShell was started, and classes, interfaces, and enums that failed, were overwritten, or were dropped.</dd> 
<dt>-start</dt> 
<dd>Displays information for startup classes, interfaces, and enums that were added when JShell was started.</dd>
</dl> <dl> 
<dt>/vars [<i>option</i>]</dt> 
<dd>Displays the name, type, and value of variables that were entered. If no option is entered, then all current active variables are displayed.</dd>
</dl>
<p>The following options are valid:</p><dl> 
<dt>{<i>name</i>|<i>id</i>|<i>startID</i>-<i>endID</i>} [{<i>name</i>|<i>id</i>|<i>startID</i>-<i>endID</i>}...]</dt> 
<dd>Displays information for variables identified by name, ID, or ID range. For a range of IDs, provide the starting ID and ending ID separated with a hyphen. To provide a list, separate the items in the list with a space. Use the /list command to see the IDs of the code snippets.</dd> 
<dt>-all</dt> 
<dd>Displays information for all variables, including those added when JShell was started, and variables that failed, were overwritten, or were dropped.</dd> 
<dt>-start</dt> 
<dd>Displays information for startup variables that were added when JShell was started.</dd>
</dl> <dl> 
<dt>/?</dt> 
<dd>Same as the /help command.</dd> 
<dt>/!</dt> 
<dd>Reruns the last snippet.</dd> 
<dt>/{<i>name</i>|<i>id</i>|<i>startID</i>-<i>endID</i>} [{<i>name</i>|<i>id</i>|<i>startID</i>-<i>endID</i>}...]</dt> 
<dd>Reruns the snippets identified by ID, range of IDs, or name. For a range of IDs, provide the starting ID and ending ID separated with a hyphen. To provide a list, separate the items in the list with a space. The first item in the list must be an ID or ID range. Use the /list command to see the IDs of the code snippets.</dd> 
<dt>/-<i>n</i></dt> 
<dd>Reruns the -<i>n</i>th previous snippet. For example, if 15 code snippets were entered, then /-4 runs the 11th snippet. Commands aren't included in the count.</dd>
</dl> <h2>INPUT SHORTCUTS</h2>
<p>The following shortcuts are available for entering commands and snippets in JShell.</p> <h3>Tab completion</h3>
<dl> 
<dt><b>&lt;tab&gt;</b></dt> 
<dd>When entering snippets, commands, subcommands, command arguments, or command options, use the Tab key to automatically complete the item. If the item can't be determined from what was entered, then possible options are provided.</dd>
</dl>
<p>When entering a method call, use the Tab key after the method call's opening parenthesis to see the parameters for the method. If the method has more than one signature, then all signatures are displayed. Pressing the Tab key a second time displays the description of the method and the parameters for the first signature. Continue pressing the Tab key for a description of any additional signatures.</p>
<dl> 
<dt><b>Shift+&lt;Tab&gt; V</b></dt> 
<dd>After entering a complete expression, use this key sequence to convert the expression to a variable declaration of a type determined by the type of the expression.</dd> 
<dt><b>Shift+&lt;Tab&gt; M</b></dt> 
<dd>After entering a complete expression or statement, use this key sequence to convert the expression or statement to a method declaration. If an expression is entered, the return type is based on the type of the expression.</dd> 
<dt><b>Shift+&lt;Tab&gt; I</b></dt> 
<dd>When an identifier is entered that can't be resolved, use this key sequence to show possible imports that resolve the identifier based on the content of the specified class path.</dd>
</dl> <h3>Command abbreviations</h3>
<p>An abbreviation of a command is accepted if the abbreviation uniquely identifies a command. For example, /l is recognized as the /list command. However, /s isn't a valid abbreviation because it can't be determined if the /set or /save command is meant. Use /se for the /set command or /sa for the /save command.</p>
<p>Abbreviations are also accepted for subcommands, command arguments, and command options. For example, use /m -a to display all methods.</p> <h3>History navigation</h3>
<p>A history of what was entered is maintained across sessions. Use the up and down arrows to scroll through commands and snippets from the current and past sessions. Use the Ctrl key with the up and down arrows to skip all but the first line of multiline snippets.</p> <h3>History search</h3>
<p>Use the Ctrl+R key combination to search the history for the string entered. The prompt changes to show the string and the match. Ctrl+R searches backwards from the current location in the history through earlier entries. Ctrl+S searches forward from the current location in the history though later entries.</p> <h2>INPUT EDITING</h2>
<p>The editing capabilities of JShell are similar to that of other common shells. Keyboard keys and key combinations provide line editing shortcuts. The Ctrl key and Meta key are used in key combinations. If your keyboard doesn't have a Meta key, then the Alt key is often mapped to provide Meta key functionality.</p>
<p>Line Editing Shortcuts</p>
<table> <tr style="border-bottom-style: solid;"> <td>Key or Key Combination</td> <td>Action</td> </tr> <tr> <td>Return</td> <td>Enter the current line.</td> </tr> <tr> <td>Left arrow</td> <td>Move the cursor to the left one character.</td> </tr> <tr> <td>Right arrow</td> <td>Move the cursor to the right one character.</td> </tr> <tr> <td>Ctrl+A</td> <td>Move the cursor to the beginning of the line.</td> </tr> <tr> <td>Ctrl+E</td> <td>Move the cursor to the end of the line.</td> </tr> <tr> <td>Meta+B</td> <td>Move the cursor to the left one word.</td> </tr> <tr> <td>Meta+F</td> <td>Move the cursor to the right one word.</td> </tr> <tr> <td>Delete</td> <td>Delete the character under the cursor.</td> </tr> <tr> <td>Backspace</td> <td>Delete the character before the cursor.</td> </tr> <tr> <td>Ctrl+K</td> <td>Delete the text from the cursor to the end of the line.</td> </tr> <tr> <td>Meta+D</td> <td>Delete the text from the cursor to the end of the word.</td> </tr> <tr> <td>Ctrl+W</td> <td>Delete the text from the cursor to the previous white space.</td> </tr> <tr> <td>Ctrl+Y</td> <td>Paste the most recently deleted text into the line.</td> </tr> <tr> <td>Meta+Y</td> <td>After Ctrl+Y, press to cycle through the previously deleted text.</td> </tr>
</table> <h2>EXAMPLE OF STARTING AND STOPPING A JSHELL SESSION</h2>
<p>JShell is provided with the JDK. To start a session, enter jshell on the command line. A welcome message is printed, and a prompt for entering commands and snippets is provided.</p>
<dl> 
 
<dd> <pre>% jshell
|  Welcome to JShell -- Version 9
|  For an introduction type: /help intro
jshell&gt;
    </pre> </dd>
</dl>
<p>To see which snippets were automatically loaded when JShell started, use the /list -start command. The default startup snippets are import statements for common packages. The ID for each snippet begins with the letter <i>s</i>, which indicates it's a startup snippet.</p>
<dl> 
 
<dd> <pre>jshell&gt; /list -start
  s1 : import java.io.*;
  s2 : import java.math.*;
  s3 : import java.net.*;
  s4 : import java.nio.file.*;
  s5 : import java.util.*;
  s6 : import java.util.concurrent.*;
  s7 : import java.util.function.*;
  s8 : import java.util.prefs.*;
  s9 : import java.util.regex.*;
 s10 : import java.util.stream.*;
jshell&gt;
    </pre> </dd>
</dl>
<p>To end the session, use the /exit command.</p>
<dl> 
 
<dd> <pre>jshell&gt; /exit
|  Goodbye
%
    </pre> </dd>
</dl> <h2>EXAMPLE OF ENTERING SNIPPETS</h2>
<p>Snippets are Java statements, variable definitions, method definitions, class definitions, import statements, and expressions. Terminating semicolons are automatically added to the end of a completed snippet if they're missing.</p>
<p>The following example shows two variables and a method being defined, and the method being run. Note that a scratch variable is automatically created to hold the result because no variable was provided.</p>
<dl> 
 
<dd> <pre>jshell&gt; int a=4
a ==&gt; 4
jshell&gt; int b=8
b ==&gt; 8
jshell&gt; int square(int i1) {
   ...&gt; return i1 * i1;
   ...&gt; }
|  created method square(int)
jshell&gt; square(b)
$5 ==&gt; 64
    </pre> </dd>
</dl> <h2>EXAMPLE OF CHANGING SNIPPETS</h2>
<p>Change the definition of a variable, method, or class by entering it again.</p>
<p>The following examples shows a method being defined and the method run:</p>
<dl> 
 
<dd> <pre>jshell&gt; String grade(int testScore) {
   ...&gt;     if (testScore &gt;= 90) {
   ...&gt;         return &quot;Pass&quot;;
   ...&gt;     }
   ...&gt;     return &quot;Fail&quot;;
   ...&gt; }
|  created method grade(int)
jshell&gt; grade(88)
$3 ==&gt; &quot;Fail&quot;
    </pre> </dd>
</dl>
<p>To change the method grade to allow more students to pass, enter the method definition again and change the pass score to 80. Use the up arrow key to retrieve the previous entries to avoid having to reenter them and make the change in the if statement. The following example shows the new definition and reruns the method to show the new result:</p>
<dl> 
 
<dd> <pre>jshell&gt; String grade(int testScore) {
   ...&gt;     if (testScore &gt;= 80) {
   ...&gt;         return &quot;Pass&quot;;
   ...&gt;     }
   ...&gt;     return &quot;Fail&quot;;
   ...&gt; }
|  modified method grade(int)
jshell&gt; grade(88)
$5 ==&gt; &quot;Pass&quot;
    </pre> </dd>
</dl>
<p>For snippets that are more than a few lines long, or to make more than a few changes, use the /edit command to open the snippet in an editor. After the changes are complete, close the edit window to return control to the JShell session. The following example shows the command and the feedback provided when the edit window is closed. The /list command is used to show that the pass score was changed to 85.</p>
<dl> 
 
<dd> <pre>jshell&gt; /edit grade
|  modified method grade(int)
jshell&gt; /list grade
   6 : String grade(int testScore) {
           if (testScore &gt;= 85) {
               return &quot;Pass&quot;;
           }
           return &quot;Fail&quot;;
       }
    </pre> </dd>
</dl> <h2>EXAMPLE OF CREATING A CUSTOM FEEDBACK MODE</h2>
<p>The feedback mode determines the prompt that's displayed, the feedback messages that are provided as snippets are entered, and the maximum length of a displayed value. Predefined feedback modes are provided. Commands for creating custom feedback modes are also provided.</p>
<p>Use the /set mode command to create a new feedback mode. In the following example, the new mode mymode, is based on the predefined feedback mode, normal, and verifying command feedback is displayed:</p>
<dl> 
 
<dd> <pre>jshell&gt; /set mode mymode normal -command
|  Created new feedback mode: mymode
    </pre> </dd>
</dl>
<p>Because the new mode is based on the normal mode, the prompts are the same. The following example shows how to see what prompts are used and then changes the prompts to custom strings. The first string represents the standard JShell prompt. The second string represents the prompt for additional lines in multiline snippets.</p>
<dl> 
 
<dd> <pre>jshell&gt; /set prompt mymode
|  /set prompt mymode &quot;\njshell&gt; &quot; &quot;   ...&gt; &quot;
jshell&gt; /set prompt mymode &quot;\nprompt$ &quot; &quot;   continue$ &quot;
    </pre> </dd>
</dl>
<p>The maximum length of a displayed value is controlled by the truncation setting. Different types of values can have different lengths. The following example sets an overall truncation value of 72, and a truncation value of 500 for variable value expressions:</p>
<dl> 
 
<dd> <pre>jshell&gt; /set truncation mymode 72
jshell&gt; /set truncation mymode 500 varvalue
    </pre> </dd>
</dl>
<p>The feedback displayed after snippets are entered is controlled by the format setting and is based on the type of snippet entered and the action taken for that snippet. In the predefined mode normal, the string created is displayed when a method is created. The following example shows how to change that string to defined:</p>
<dl> 
 
<dd> <pre>jshell&gt; /set format mymode action &quot;defined&quot; added-primary
    </pre> </dd>
</dl>
<p>Use the /set feedback command to start using the feedback mode that was just created. The following example shows the custom mode in use:</p>
<dl> 
 
<dd> <pre>jshell&gt; /set feedback mymode
|  Feedback mode: mymode
prompt$ int square (int num1){
   continue$ return num1*num1;
   continue$ }
|  defined method square(int)
prompt$
    </pre> </dd>
</dl>

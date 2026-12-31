---

title: "task(1)"
name: "task"
section: "1"
letter: "t"
url: "/docs/linux/man/1-task/"
description: "task – A command line todo manager."
---

<p>task – A command line todo manager.</p>
 <h2>SYNOPSIS</h2>
<pre><code>task &lt;filter&gt; &lt;command&gt; [ &lt;mods&gt; | &lt;args&gt; ]
task --version</code></pre><h2>DESCRIPTION</h2>
<p>Taskwarrior is a command line todo list manager. It maintains a list of tasks that you want to do, allowing you to add/remove, and otherwise manipulate them. Taskwarrior has a rich set of subcommands that allow you to do various things with it.</p>
<p>At the core, Taskwarrior is a list processing program. You add text and additional related parameters and redisplay the information in a nice way. It turns into a todo list program when you add due dates and recurrence. It turns into an organized todo list program when you add priorities, tags (one word descriptors), project groups, etc.</p>
 <h2>FILTER</h2>
<p>The &lt;filter&gt; consists of zero or more search criteria that select tasks. For example, to list all pending tasks belonging to the 'Home' project:</p>

<pre>  task project:Home list</pre>
<p>You can specify multiple filter terms, each of which further restricts the result:</p>

<pre>  task project:Home +weekend garden list</pre>
<p>This example applies three filters: the 'Home' project, the 'weekend' tag, and the description or annotations must contain the character sequence 'garden'. In this example, 'garden' is translated internally to:</p>

<pre>  description.contains:garden</pre>
<p>as a convenient shortcut. The 'contains' here is an attribute modifier, which is used to exert more control over the filter than simply absence or presence. See the section 'ATTRIBUTE MODIFIERS' below for a complete list of modifiers.</p>
<p>Note that a filter may have zero terms, which means that all tasks apply to the command. This can be dangerous, and this special case is confirmed, and cannot be overridden. For example, this command:</p>

<pre>  task modify +work
  This command has no filter, and will modify all tasks.  Are you sure? (yes/no)</pre>
<p>will add the 'work' tag to all tasks, but only after confirmation.</p>
<p>More filter examples:</p>

<pre>  task                                      &lt;command&gt; &lt;mods&gt;
  task 28                                   &lt;command&gt; &lt;mods&gt;
  task +weekend                             &lt;command&gt; &lt;mods&gt;
  task +bills due.by:eom                    &lt;command&gt; &lt;mods&gt;
  task project:Home due.before:today        &lt;command&gt; &lt;mods&gt;
  task ebeeab00-ccf8-464b-8b58-f7f2d606edfb &lt;command&gt; &lt;mods&gt;</pre>
<p>By default filter elements are combined with an implicit 'and' operator, but 'or' and 'xor' may also be used, provided parentheses are included:</p>

<pre>  task '( /[Cc]at|[Dd]og/ or /[0-9]+/ )'      &lt;command&gt; &lt;mods&gt;</pre>
<p>The parentheses isolate the logical term from any default command filter or implicit report filter which would be combined with an implicit 'and'.</p>
<p>A filter may target specific tasks using ID or UUID numbers. To specify multiple tasks use one of these forms (space-separated list of ID numbers, UUID numbers or ID ranges):</p>

<pre>  task 1 2 3                                    delete
  task 1-3                                      info
  task 1 2-5 19                                 modify pri:H
  task 4-7 ebeeab00-ccf8-464b-8b58-f7f2d606edfb info</pre>
<p>Note that it may be necessary to properly escape special characters as well as quotes in order to avoid their special meanings in the shell. See also the section 'SPECIFYING DESCRIPTIONS' for more information.</p>
 <h2>MODIFICATIONS</h2>
<p>The &lt;mods&gt; consist of zero or more changes to apply to the selected tasks, such as:</p>

<pre>  task &lt;filter&gt; &lt;command&gt; project:Home
  task &lt;filter&gt; &lt;command&gt; +weekend +garden due:tomorrow
  task &lt;filter&gt; &lt;command&gt; Description/annotation text
  task &lt;filter&gt; &lt;command&gt; /from/to/     &lt;- replace first match
  task &lt;filter&gt; &lt;command&gt; /from/to/g    &lt;- replace all matches</pre>
 <h2>SUBCOMMANDS</h2>
<p>Taskwarrior supports different kinds of commands. There are read commands, write commands, miscellaneous commands and script helper commands. Read commands do not allow modification of tasks. Write commands can alter almost any aspect of a task. Script helper commands are provided to help you write add-on scripts, for example, shell completion (only minimal output is generated, as with verbose=nothing). Those commands which are explicitly affected by the <i>context</i> are denoted as such.</p>
 <h2>READ SUBCOMMANDS</h2>
<p>Reports are read subcommands. There are several reports currently predefined in Taskwarrior. The output and sort behavior of these reports can be configured in the configuration file. See also the man page <a href="/docs/linux/man/5-taskrc/">taskrc</a>(5). There are also other read subcommands that are not reports.</p>

<dl> 
<dt><b>task --version</b></dt> 
<dd>This is the only conventional command line argument that Taskwarrior supports, and is intended for add-on scripts to verify the version number of an installed Taskwarrior without invoking the mechanisms that create default files.  </dd> 
<dt><b>task &lt;filter&gt;</b></dt> 
<dd>With no command specified, the default command is run, and the filter applied.  </dd> 
<dt><b>task &lt;filter&gt; active</b></dt> 
<dd>Shows all tasks matching the filter that are started but not completed.  </dd> 
<dt><b>task &lt;filter&gt; all</b></dt> 
<dd>Shows all tasks matching the filter, including parents of recurring tasks.  </dd> 
<dt><b>task &lt;filter&gt; blocked</b></dt> 
<dd>Shows all tasks matching the filter, that are currently blocked by other tasks.  </dd> 
<dt><b>task &lt;filter&gt; blocking</b></dt> 
<dd>Shows all tasks matching the filter, that block other tasks.  </dd> 
<dt><b>task &lt;filter&gt; burndown.daily</b></dt> 
<dd>Shows a graphical burndown chart, by day. Is affected by the context.  </dd> 
<dt><b>task &lt;filter&gt; burndown.weekly</b></dt> 
<dd>Shows a graphical burndown chart, by week. Note that 'burndown' is an alias to the 'burndown.weekly' report. Is affected by the context.  </dd> 
<dt><b>task &lt;filter&gt; burndown.monthly</b></dt> 
<dd>Shows a graphical burndown chart, by month. Is affected by the context.  </dd> 
<dt><b>task calendar [due|&lt;month&gt; &lt;year&gt;|&lt;year&gt;] [y]</b></dt> 
<dd>Shows a monthly calendar with due tasks marked. Shows one horizontal line of months. If the 'y' argument is provided, will show at least one complete year. If a year is provided, such as '2015', then that full year is shown. If both a month and a year are specified ('6 2015') then the months displayed begin at the specified month and year. If the 'due' argument is provided, will show the starting month of the earliest due task.  </dd> 
<dt><b>task colors [&lt;sample&gt; | legend]</b></dt> 
<dd>Displays all possible colors, a named sample, or a legend containing all currently defined colors.  </dd> 
<dt><b>task columns [&lt;substring&gt;]</b></dt> 
<dd>Displays all supported columns and formatting styles. Useful when creating custom reports. If a substring is provided, only matching column names are shown.  </dd> 
<dt><b>task commands</b></dt> 
<dd>Shows all the supported commands, with some details of each.  </dd> 
<dt><b>task &lt;filter&gt; completed</b></dt> 
<dd>Shows all tasks matching the filter that are completed.  </dd> 
<dt><b>task &lt;filter&gt; count</b></dt> 
<dd>Displays only a count of tasks matching the filter. Is affected by the context.  </dd> 
<dt><b>task &lt;filter&gt; export</b></dt> 
<dd>Exports all tasks in the JSON format. Redirect the output to a file, if you wish to save it, or pipe it to another command or script to convert it to another format. You'll find these example scripts online at &lt;https://taskwarrior.org/tools/&gt;:  <pre>  export-csv.pl
  export-sql.py
  export-xml.py
  export-yaml.pl
  export-html.pl
  export-tsv.pl
  export-xml.rb
  export-ical.pl
  export-xml.pl
  export-yad.pl</pre>  </dd> 
<dt><b>task &lt;filter&gt; ghistory.annual</b></dt> 
<dd>Shows a graphical report of task status by year.  </dd> 
<dt><b>task &lt;filter&gt; ghistory.monthly</b></dt> 
<dd>Shows a graphical report of task status by month. Note that 'ghistory' is an alias to 'ghistory.monthly'.  </dd> 
<dt><b>task &lt;filter&gt; ghistory.weekly</b></dt> 
<dd>Shows a graphical report of task status by week.  </dd> 
<dt><b>task &lt;filter&gt; ghistory.daily</b></dt> 
<dd>Shows a graphical report of task status by day.  </dd> 
<dt><b>task help</b></dt> 
<dd>Shows the long usage text.  </dd> 
<dt><b>task &lt;filter&gt; history.annual</b></dt> 
<dd>Shows a report of task history by year. Is affected by the context.  </dd> 
<dt><b>task &lt;filter&gt; history.monthly</b></dt> 
<dd>Shows a report of task history by month. Note that 'history' is an alias to 'history.monthly'. Is affected by the context.  </dd> 
<dt><b>task &lt;filter&gt; history.weekly</b></dt> 
<dd>Shows a report of task history by week. Is affected by the context.  </dd> 
<dt><b>task &lt;filter&gt; history.daily</b></dt> 
<dd>Shows a report of task history by day. Is affected by the context.  </dd> 
<dt><b>task &lt;filter&gt; ids</b></dt> 
<dd>Applies the filter then extracts only the task IDs and presents them as a space-separated list. This is useful as input to a task command, to achieve this:  <pre>  task $(task project:Home ids) modify priority:H</pre> <p>This example first gets the IDs for the project:Home filter, then sets the priority to H for each of those tasks. This can also be achieved directly:</p>  <pre>  task project:Home modify priority:H</pre> <p>This command is mainly of use to external scripts.</p>  </dd> 
<dt><b>task &lt;filter&gt; uuids</b></dt> 
<dd>Applies the filter on all tasks (even deleted and completed tasks) then extracts only the task UUIDs and presents them as a space-separated list. This is useful as input to a task command, to achieve this:  <pre>  task $(task project:Home status:completed uuids) modify status:pending</pre> <p>This example first gets the UUIDs for the project:Home and status:completed filters, then makes each of those tasks pending again.</p> <p>This command is mainly of use to external scripts.</p>  </dd> 
<dt><b>task udas</b></dt> 
<dd>Shows a list of UDAs that are defined, including their name, type, label and allowed values. Also shows UDA usage and any orphan UDAs.  </dd> 
<dt><b>task &lt;filter&gt; information</b></dt> 
<dd>Shows all data and metadata for the specified tasks. This is the only means of displaying all aspects of a given task, including the change history.  </dd> 
<dt><b>task &lt;filter&gt; list</b></dt> 
<dd>Provides a standard listing of tasks matching the filter.  </dd> 
<dt><b>task &lt;filter&gt; long</b></dt> 
<dd>Provides the most detailed listing of tasks matching the filter.  </dd> 
<dt><b>task &lt;filter&gt; ls</b></dt> 
<dd>Provides a short listing of tasks matching the filter.  </dd> 
<dt><b>task &lt;filter&gt; minimal</b></dt> 
<dd>Provides a minimal listing of tasks matching the filter.  </dd> 
<dt><b>task &lt;filter&gt; newest</b></dt> 
<dd>Shows the newest tasks matching the filter.  </dd> 
<dt><b>task &lt;filter&gt; next</b></dt> 
<dd>Shows a page of the most urgent tasks, sorted by urgency, which is a calculated value.  </dd> 
<dt><b>task &lt;filter&gt; ready</b></dt> 
<dd>Shows a page of the most urgent ready tasks, sorted by urgency with started tasks first. A ready task is one that is either unscheduled, or has a scheduled date that is past and is not waiting.  </dd> 
<dt><b>task &lt;filter&gt; oldest</b></dt> 
<dd>Shows the oldest tasks matching the filter.  </dd> 
<dt><b>task &lt;filter&gt; overdue</b></dt> 
<dd>Shows all incomplete tasks matching the filter that are beyond their due date.  </dd> 
<dt><b>task &lt;filter&gt; projects</b></dt> 
<dd>Lists all project names that are currently used by pending tasks, and the number of tasks for each. Is affected by the context.  </dd> 
<dt><b>task &lt;filter&gt; recurring</b></dt> 
<dd>Shows all recurring tasks matching the filter.  </dd> 
<dt><b>task &lt;filter&gt; unblocked</b></dt> 
<dd>Shows all tasks that are not currently blocked by other tasks, matching the filter.  </dd> 
<dt><b>task &lt;filter&gt; waiting</b></dt> 
<dd>Shows all waiting tasks matching the filter.  </dd>
</dl> <h2>WRITE SUBCOMMANDS</h2>
<dl> 
<dt><b>task add &lt;mods&gt;</b></dt> 
<dd>Adds a new pending task to the task list. It is affected by the currently set context.  </dd> 
<dt><b>task &lt;filter&gt; annotate &lt;mods&gt;</b></dt> 
<dd>Adds an annotation to an existing task.  </dd> 
<dt><b>task &lt;filter&gt; append &lt;mods&gt;</b></dt> 
<dd>Appends description text to an existing task.  </dd> 
<dt><b>task &lt;filter&gt; delete &lt;mods&gt;</b></dt> 
<dd>Deletes the specified task from task list. Is affected by the context.  </dd> 
<dt><b>task &lt;filter&gt; denotate &lt;mods&gt;</b></dt> 
<dd>Deletes an annotation for the specified task. If the provided description matches an annotation exactly, the corresponding annotation is deleted. If the provided description matches annotations partly, the first partly matched annotation is deleted. Is affected by the context.  </dd> 
<dt><b>task &lt;filter&gt; done &lt;mods&gt;</b></dt> 
<dd>Marks the specified task as done. Is affected by the context.  </dd> 
<dt><b>task &lt;filter&gt; duplicate &lt;mods&gt;</b></dt> 
<dd>Duplicates the specified task and allows modifications. Is affected by the context.  </dd> 
<dt><b>task &lt;filter&gt; edit</b></dt> 
<dd>Launches a text editor to let you modify all aspects of a task directly. In general, this is not the recommended method of modifying tasks, but is provided for exceptional circumstances. Use carefully. Is affected by the context.  </dd> 
<dt><b>task import [&lt;file&gt; ...]</b></dt> 
<dd>Imports tasks in the JSON format. Can be used to add new tasks, or update existing ones. Tasks are identified by their UUID. <p>If no file or &quot;-&quot; is specified, import tasks from STDIN.</p> <p>Setting rc.recurrence.confirmation to an appropriate level is recommended if import is to be used in automated workflows. See <a href="/docs/linux/man/5-taskrc/">taskrc</a>(5).</p> <p>For importing other file formats, the standard task release comes with a few example scripts, such as:</p>  <pre>  import-todo.sh.pl
  import-yaml.pl</pre>  </dd> 
<dt><b>task import-v2</b></dt> 
<dd>Imports tasks from the Taskwarrior v2.x format. This is used when upgrading from version 2.x to version 3.x.  </dd> 
<dt><b>task log &lt;mods&gt;</b></dt> 
<dd>Adds a new task that is already completed, to the task list. It is affected by the currently set context.  </dd> 
<dt><b>task &lt;filter&gt; modify &lt;mods&gt;</b></dt> 
<dd>Modifies the existing task with provided information.  </dd> 
<dt><b>task &lt;filter&gt; prepend &lt;mods&gt;</b></dt> 
<dd>Prepends description text to an existing task. Is affected by the context.  </dd> 
<dt><b>task &lt;filter&gt; purge</b></dt> 
<dd>Permanently removes the specified tasks from the data files. Only tasks that are already deleted can be purged. This command has a local-only effect and changes introduced by it are not synced. Is affected by the context. <p>Warning: causes permanent, non-revertible loss of data.</p>  </dd> 
<dt><b>task &lt;filter&gt; start &lt;mods&gt;</b></dt> 
<dd>Marks the specified tasks as started. Is affected by the context.  </dd> 
<dt><b>task &lt;filter&gt; stop &lt;mods&gt;</b></dt> 
<dd>Removes the <i>start</i> time from the specified task. Is affected by the context.  </dd>
</dl> <h2>MISCELLANEOUS SUBCOMMANDS</h2>
<p>Miscellaneous subcommands either accept no command line arguments, or accept non-standard arguments.</p>

<dl> 
<dt><b>task calc &lt;expression&gt;</b></dt> 
<dd>Evaluates an algebraic expression. Can be used to test how Taskwarrior parses and evaluates the expression given on the command line. <p>Examples:</p>  <pre>    task calc 1 + 1
    2</pre>  <pre>    task calc now + 8d
    2015-03-26T18:06:57</pre>  <pre>    task calc eom
    2015-03-31T23:59:59</pre>  </dd> 
<dt><b>task config [&lt;name&gt; [&lt;value&gt; | '']]</b></dt> 
<dd>Add, modify and remove settings directly in the Taskwarrior configuration. This command either modifies the 'name' setting with a new value of 'value', or adds a new entry that is equivalent to 'name=value':  <pre>    task config name value</pre> <p>This command sets a blank value. This has the effect of suppressing any default value:</p>  <pre>    task config name ''</pre> <p>Finally, this command removes any 'name=...' entry from the .taskrc file:</p>  <pre>    task config name</pre>  </dd> 
<dt><b>task context &lt;name&gt;</b></dt> 
<dd>Sets the currently active context. See the CONTEXT section. <p>Example:</p>  <pre>    task context work</pre>  </dd> 
<dt><b>task context delete &lt;name&gt;</b></dt> 
<dd>Deletes the context with the name &lt;name&gt;. If the context being deleted is currently set as active, it will be unset. <p>Example:</p>  <pre>    task context delete work</pre>  </dd> 
<dt><b>task context define &lt;name&gt; &lt;filter&gt;</b></dt> 
<dd>Defines a new context with name &lt;name&gt; and definition &lt;filter&gt;. This command does not affect the currently set context, just adds a new context definition. <p>Examples:</p>  <pre>    task context define work project:Work
    task context define home project:Home or +home
    task context define superurgent due:today and +urgent</pre>  </dd> 
<dt><b>task context list</b></dt> 
<dd>Outputs a list of available contexts along with their definitions.  </dd> 
<dt><b>task context none</b></dt> 
<dd>Clears the currently active context, if any was set.  </dd> 
<dt><b>task context show</b></dt> 
<dd>Shows the currently active context, along with its definition.  </dd> 
<dt><b>task diagnostics</b></dt> 
<dd>Shows diagnostic information, of the kind needed when reporting a problem. When you report a bug, it is likely that the platform, version, and environment are important. Running this command generates a summary of similar information that should accompany a bug report. <p>It includes compiler, library and software information. It does not include any personal information, other than the location of your task data.</p> <p>This command also performs a diagnostic scan of your data looking for common problems, such as duplicate UUIDs.</p>  </dd> 
<dt><b>task execute &lt;external command&gt;</b></dt> 
<dd>Executes the specified command. Not useful by itself, but when used in conjunction with aliases and extensions can provide seamless integration.  </dd> 
<dt><b>task logo</b></dt> 
<dd>Displays the Taskwarrior logo.  </dd> 
<dt><b>task news</b></dt> 
<dd>Guides the user through important release notes anytime a new version of Taskwarrior is installed. It provides personalized feedback, deprecation warnings and usage advice, where applicable.  </dd> 
<dt><b>task reports</b></dt> 
<dd>Lists all supported reports. This includes the built-in reports, and any custom reports you have defined.  </dd> 
<dt><b>task show [all | &lt;substring&gt;]</b></dt> 
<dd>Shows all the current settings. If a substring is specified just the settings containing that substring will be displayed.  </dd> 
<dt><b>task &lt;filter&gt; stats</b></dt> 
<dd>Shows statistics of the tasks defined by the filter. Is affected by the context.  </dd> 
<dt><b>task &lt;filter&gt; summary</b></dt> 
<dd>Shows a report of aggregated task status by project. Is affected by the context.  </dd> 
<dt><b>task sync</b></dt> 
<dd>The sync command synchronizes data with the Taskserver, if configured. <p>Note: If you use multiple sync clients, make sure this setting (which is the default) is on your primary client:</p>  <pre>  recurrence=on</pre> <p>and on all other clients (this is not the default):</p>  <pre>  recurrence=off</pre> <p>This is a workaround to avoid a recurrence bug that duplicates recurring tasks.</p>  </dd> 
<dt><b>task &lt;filter&gt; tags</b></dt> 
<dd>Show a list of all tags used. Any special tags used are highlighted. Note that virtual tags are not listed - they don't really exist, and are just a convenient notation for other task metadata. It is an error to attempt to add or remove a virtual tag. Is affected by the context.  </dd> 
<dt><b>task timesheet [&lt;weeks&gt;]</b></dt> 
<dd>Shows a weekly report of tasks completed and started.  </dd> 
<dt><b>task undo</b></dt> 
<dd>Reverts the most recent action. Obeys the confirmation setting.  </dd> 
<dt><b>task version</b></dt> 
<dd>Shows the Taskwarrior version number.  </dd>
</dl> <h2>HELPER SUBCOMMANDS</h2>
<dl> 
<dt><b>task _aliases</b></dt> 
<dd>Generates a list of all aliases, for autocompletion purposes.  </dd> 
<dt><b>task _columns</b></dt> 
<dd>Displays only a list of supported columns.  </dd> 
<dt><b>task _commands</b></dt> 
<dd>Generates a list of all commands, for autocompletion purposes.  </dd> 
<dt><b>task _config</b></dt> 
<dd>Lists all supported configuration variables, for completion purposes.  </dd> 
<dt><b>task _context</b></dt> 
<dd>Lists all available context variables, for completion purposes.  </dd> 
<dt><b>task &lt;filter&gt; _ids</b></dt> 
<dd>Shows only the IDs of matching tasks, in the form of a list. Deprecated in favor of _unique.  </dd> 
<dt><b>task _show</b></dt> 
<dd>Shows the combined defaults and overrides of the configuration settings, for use by third-party applications.  </dd> 
<dt><b>task &lt;filter&gt; _unique &lt;attribute&gt;</b></dt> 
<dd>Reports a unique set of attribute values. For example, to see all the active projects:  <pre>  task +PENDING _unique project</pre>  </dd> 
<dt><b>task &lt;filter&gt; _uuids</b></dt> 
<dd>Shows only the UUIDs of matching tasks among all tasks (even deleted and completed tasks), in the form of a list. Deprecated in favor of _unique.  </dd> 
<dt><b>task _udas</b></dt> 
<dd>Shows only defined UDA names, in the form of a list.  </dd> 
<dt><b>task &lt;filter&gt; _projects</b></dt> 
<dd>Shows only a list of all project names used. Deprecated in favor of _unique.  </dd> 
<dt><b>task &lt;filter&gt; _tags</b></dt> 
<dd>Shows only a list of all tags used, for autocompletion purposes. Deprecated in favor of _unique.  </dd> 
<dt><b>task &lt;filter&gt; _urgency</b></dt> 
<dd>Displays the urgency measure of a task.  </dd> 
<dt><b>task _version</b></dt> 
<dd>Shows only the Taskwarrior version number.  </dd> 
<dt><b>task _zshcommands</b></dt> 
<dd>Generates a list of all commands, for zsh autocompletion purposes.  </dd> 
<dt><b>task &lt;filter&gt; _zshids</b></dt> 
<dd>Shows the IDs and descriptions of matching tasks.  </dd> 
<dt><b>task &lt;filter&gt; _zshuuids</b></dt> 
<dd>Shows the UUIDs and descriptions of matching tasks.  </dd> 
<dt><b>task _get &lt;DOM&gt; [&lt;DOM&gt; ...]</b></dt> 
<dd>Accesses and displays the DOM reference(s). Used to extract individual values from tasks, or the system. Supported DOM references are:  <pre>  rc.&lt;name&gt;
  tw.syncneeded
  tw.program
  tw.args
  tw.width
  tw.height
  tw.version
  context.program    (Deprecated in 2.6.0)
  context.args       (Deprecated in 2.6.0)
  context.width      (Deprecated in 2.6.0)
  context.height     (Deprecated in 2.6.0)
  system.version
  system.os
  &lt;id&gt;.&lt;attribute&gt;
  &lt;uuid&gt;.&lt;attribute&gt;</pre> <p>Note that the 'rc.&lt;name&gt;' reference may need to be escaped using '--' to prevent the reference from being interpreted as an override.</p> <p>Note that if the DOM reference is not valid, or the reference evaluates to a missing value, the command exits with 1.</p> <p>Additionally, some components of the attributes of particular types may be extracted by DOM references.</p>  <pre>  $ task _get 2.due.year
  2015</pre> <p>For a full list of supported attribute-specific DOM references, consult the online documentation at: &lt;https://taskwarrior.org/docs/dom.html&gt;</p>  </dd>
</dl> <h2>ATTRIBUTES AND METADATA</h2>
<dl> 
<dt><b>ID</b></dt> 
<dd>Tasks can be specified uniquely by IDs, which are the indexes of the &quot;working set&quot; of tasks (mostly pending and recurrent tasks). The ID of a task may therefore change, but only when a report that displays IDs is run. When modifying tasks, it is safe to rely on the last displayed ID. Always run a report to check you have the right ID for a task. IDs can be given to task as a sequence, for example:  <pre>task 1,4-10,19 delete</pre>  </dd> 
<dt><b>+tag|-tag</b></dt> 
<dd>Tags are arbitrary words associated with a task. Use + to add a tag and - to remove a tag from a task. A task can have any quantity of tags. <p>Certain tags (called 'special tags'), can be used to affect the way tasks are treated. For example, if a task has the special tag 'nocolor', then it is exempt from all color rules. The supported special tags are:</p>  <pre>    +nocolor     Disable color rules processing for this task
    +nonag       Completion of this task suppresses all nag messages
    +nocal       This task will not appear on the calendar
    +next        Elevates task so it appears on 'next' report</pre> <p>There are also virtual tags, which represent task metadata in tag form. These tags do not exist, but can be used to filter tasks. The supported virtual tags are:</p>  <pre>    ACTIVE       Matches if the task is started
    ANNOTATED    Matches if the task has annotations
    BLOCKED      Matches if the task is blocked
    BLOCKING     Matches if the task is blocking
    CHILD        Matches if the task has a parent (deprecated in 2.6.0)
    COMPLETED    Matches if the task has completed status
    DELETED      Matches if the task has deleted status
    DUE          Matches if the task is due within the next 7 days (See rc.due)
    INSTANCE     Matches if the task is a recurrent instance
    LATEST       Matches if the task is the newest added task
    MONTH        Matches if the task is due this month
    ORPHAN       Matches if the task has any orphaned UDA values
    OVERDUE      Matches if the task is overdue
    PARENT       Matches if the task is a parent (deprecated in 2.6.0)
    PENDING      Matches if the task has pending status
    PRIORITY     Matches if the task has a priority
    PROJECT      Matches if the task has a project
    QUARTER      Matches if the task is due this quarter
    READY        Matches if the task is actionable
    SCHEDULED    Matches if the task is scheduled
    TAGGED       Matches if the task has tags
    TEMPLATE     Matches if the task is a recurrence template
    TODAY        Matches if the task is due today
    TOMORROW     Matches if the task is due sometime tomorrow
    UDA          Matches if the task has any UDA values
    UNBLOCKED    Matches if the task is not blocked
    UNTIL        Matches if the task expires
    WAITING      Matches if the task is waiting
    WEEK         Matches if the task is due this week
    YEAR         Matches if the task is due this year
    YESTERDAY    Matches if the task was due sometime yesterday</pre>  <p>You can use +BLOCKED to filter blocked tasks, or -BLOCKED for unblocked tasks. Similarly, -BLOCKED is equivalent to +UNBLOCKED. It is an error to attempt to add or remove a virtual tag.</p>  </dd> 
<dt><b>project:&lt;project-name&gt;</b></dt> 
<dd>Specifies the project to which a task is related to.  </dd> 
<dt><b>status:pending|deleted|completed|waiting|recurring</b></dt> 
<dd>Specifies the state of the task.  </dd> 
<dt><b>priority:H|M|L or priority:</b></dt> 
<dd>Specifies High, Medium, Low and no priority for a task.  </dd> 
<dt><b>due:&lt;due-date&gt;</b></dt> 
<dd>Specifies the due-date of a task.  </dd> 
<dt><b>recur:&lt;frequency&gt;</b></dt> 
<dd>Specifies the frequency of a recurrence of a task.  </dd> 
<dt><b>scheduled:&lt;ready-date&gt;</b></dt> 
<dd>Specifies the date after which a task can be accomplished.  </dd> 
<dt><b>until:&lt;expiration date of task&gt;</b></dt> 
<dd>Specifies the expiration date of a task, after which it will be deleted.  </dd> 
<dt><b>limit:&lt;number-of-rows&gt;</b></dt> 
<dd>Specifies the desired number of tasks a report should show, if a positive integer is given. The value 'page' may also be used, and will limit the report output to as many lines of text as will fit on screen. This defaults to 25 lines.  </dd> 
<dt><b>wait:&lt;wait-date&gt;</b></dt> 
<dd>When a task is given a wait date, it is hidden from most built-in reports, which exclude +WAITING. When the date is in the past, the task is not considered +WAITING, and again becomes visible. Note that, for compatibilty, such tasks are shown as having status &quot;waiting&quot;, but this will change in a future release.  </dd> 
<dt><b>depends:&lt;id1,id2 ...&gt;</b></dt> 
<dd>Declares this task to be dependent on id1 and id2. This means that the tasks id1 and id2 should be completed before this task. Consequently, this task will then show up on the 'blocked' report. It accepts a comma-separated list of ID numbers, UUID numbers and ID ranges. When prefixing any element of this list by '-', the specified tasks are removed from the dependency list.  </dd> 
<dt><b>entry:&lt;entry-date&gt;</b></dt> 
<dd>For report purposes, specifies the date that a task was created.  </dd> 
<dt><b>modified:&lt;modified-date&gt;</b></dt> 
<dd>Specifies the most recent modification date.  </dd>
</dl> <h2>ATTRIBUTE MODIFIERS</h2>
<p>Attribute modifiers improve filters. Supported modifiers are:</p>

<p><b>before (synonyms under, below)</b>
<br/>
<b>after (synonyms over, above)</b>
<br/>
<b>by</b>
<br/>
<b>none</b>
<br/>
<b>any</b>
<br/>
<b>is (synonym equals)</b>
<br/>
<b>isnt (synonym not)</b>
<br/>
<b>has (synonym contains)</b>
<br/>
<b>hasnt</b>
<br/>
<b>startswith (synonym left)</b>
<br/>
<b>endswith (synonym right)</b>
<br/>
<b>word</b>
<br/>
<b>noword</b></p>
<p>They can be applied to all regular attributes (see above) and the following calculated attributes:</p>

<p><b>urgency</b> (or short <b>urg</b>)</p>
<p>For example:</p>

<pre>    task due.before:eom priority.not:L list</pre>
<p>The <i>before</i> modifier is used to compare values, preserving semantics, so project.before:B list all projects that begin with 'A'. Priority 'L' is before 'M', and due:2011-01-01 is before due:2011-01-02. The synonyms 'under' and 'below' are included to allow filters that read more naturally.</p>
<p>The <i>after</i> modifier is the inverse of the <i>before</i> modifier.</p>
<p>The <i>by</i> modifier is the same as 'before', except it also includes the moment in question. For example:</p>

<pre>    task add test due:eoy</pre>
<p>will be found when using the inclusive filter 'by':</p>

<pre>    task due.by:eoy</pre>
<p>but not when the non-inclusive filter 'before' is used:</p>

<pre>    task due.before:eoy</pre>
<p>this applies equally to other named dates such as 'eom', 'eod', etc; the modifier compares using '&lt;=' rather than '&lt;' like 'before' does.</p>
<p>The <i>none</i> modifier requires that the attribute does not have a value. For example:</p>

<pre>    task priority:      list
    task priority.none: list</pre>
<p>are equivalent, and list tasks that do not have a priority.</p>
<p>The <i>any</i> modifier requires that the attribute has a value, but any value will suffice.</p>
<p>The <i>is</i> modifier requires an exact match with the value.</p>
<p>The <i>isnt</i> modifier is the inverse of the <i>is</i> modifier.</p>
<p>The <i>has</i> modifier is used to search for a substring, such as:</p>

<pre>    task description.has:foo list
    task foo                 list</pre>
<p>These are equivalent and will return any task that has 'foo' in the description or annotations.</p>
<p>The <i>hasnt</i> modifier is the inverse of the <i>has</i> modifier.</p>
<p>The <i>startswith</i> modifier matches against the left, or beginning of an attribute, such that:</p>

<pre>    task project.startswith:H list
    task project:H            list</pre>
<p>are equivalent and will match any project starting with 'H'. Matching all projects not starting with 'H' is done with:</p>

<pre>    task project.not:H         list</pre>
<p>The <i>endswith</i> modifier matches against the right, or end of an attribute.</p>
<p>The <i>word</i> modifier requires that the attribute contain the whole word specified, such that this:</p>

<pre>    task description.word:foo list</pre>
<p>Will match the description 'foo bar baz' but does not match 'dog food'.</p>
<p>The <i>noword</i> modifier is the inverse of the <i>word</i> modifier.</p>
 <h2>EXPRESSIONS AND OPERATORS</h2>
<p>You can use the following operators in filter expressions:</p>

<pre>  and  or  xor  !               Logical operators
  &lt;  &lt;=  =  ==  !=  !==  &gt;=  &gt;  Relational operators
  (  )                          Precedence</pre>
<p>For example:</p>

<pre>  task due.before:eom priority.not:L list
  task '( due &lt; eom or priority != L )' list
  task '! ( project:Home or project:Garden )' list</pre>
<p>The <i>=</i> operator tests for approximate equality. Dates compare equal if they are on the same day (hour and minutes are ignored). Strings compare equal if the left operand starts with the right operand. The <i>==</i> operator tests for exact equality. The <i>!=</i> and <i>!==</i> operators are the negation of <i>=</i> and <i>==</i> respectively. The negation operator is <i>!</i>.</p>
<p>Note that the parentheses are required when using a logical operator other than the 'and' operator. The reason is that some reports contain filters that must be combined with the command line. Consider this example:</p>

<pre>  task project:Home or project:Garden list</pre>
<p>While this looks correct, it is not. The 'list' report contains a filter of:</p>

<pre>  task show report.list.filter
  Config Variable    Value
  -----------------  --------------
  report.list.filter status:pending</pre>
<p>Which means the example is really:</p>

<pre>  task status:pending project:Home or project:Garden list</pre>
<p>The implied 'and' operator makes it:</p>

<pre>  task status:pending and project:Home or project:Garden list</pre>
<p>This is a precedence error - the 'and' and 'or' need to be grouped using parentheses, like this:</p>

<pre>  task status:pending and ( project:Home or project:Garden ) list</pre>
<p>The original example therefore must be entered as:</p>

<pre>  task '( project:Home or project:Garden )' list</pre>
<p>This includes quotes to escape the parentheses, so that the shell doesn't interpret them and hide them from Taskwarrior.</p>
<p>There is redundancy between operators, attribute modifiers and other syntactic sugar. For example, the following are all equivalent:</p>

<pre>  task foo                      list
  task /foo/                    list
  task description.contains:foo list
  task description.has:foo      list
  task 'description ~ foo'      list</pre>
 <h2>SPECIFYING DATES AND FREQUENCIES</h2> <h3>DATES</h3>
<p>Taskwarrior reads dates from the command line and displays dates in the reports. The expected and desired date format is determined by the configuration variable <i>dateformat</i></p>
 <dl> 
<dt>Exact specification</dt> 
<dd> <pre>  task ... due:7/14/2008</pre>  </dd> 
<dt>ISO-8601</dt> 
<dd> <pre>  task ... due:2013-03-14T22:30:00Z</pre>  </dd> 
<dt>Relative wording</dt> 
<dd> <pre>  task ... due:now
  task ... due:today
  task ... due:yesterday
  task ... due:tomorrow</pre>  </dd> 
<dt>Day number with ordinal</dt> 
<dd> <pre>  task ... due:23rd
  task ... due:3wks
  task ... due:1day
  task ... due:9hrs</pre>  </dd> 
<dt>Start of next (work) week (Monday), calendar week (Sunday or Monday), month, quarter and year</dt> 
<dd> <pre>  task ... due:sow
  task ... due:soww
  task ... due:socw
  task ... due:som
  task ... due:soq
  task ... due:soy</pre>  </dd> 
<dt>End of current (work) week (Friday), calendar week (Saturday or Sunday), month, quarter and year</dt> 
<dd> <pre>  task ... due:eow
  task ... due:eoww
  task ... due:eocw
  task ... due:eom
  task ... due:eoq
  task ... due:eoy</pre>  </dd> 
<dt>At some point or later</dt> 
<dd> <pre>  task ... wait:later
  task ... wait:someday</pre> <p>This sets the wait date to 12/30/9999.</p>  </dd> 
<dt>Next occurring weekday</dt> 
<dd> <pre>  task ... due:fri</pre>  </dd> 
<dt>Predictable holidays</dt> 
<dd> <pre>  task ... due:goodfriday
  task ... due:easter
  task ... due:eastermonday
  task ... due:ascension
  task ... due:pentecost
  task ... due:midsommar
  task ... due:midsommarafton
  task ... due:juhannus</pre> </dd>
</dl>  <h3>FREQUENCIES</h3>
<p>Recurrence periods. Taskwarrior supports several ways of specifying the <i>frequency</i> of recurring tasks. Note that frequencies can be abbreviated.</p>
 <dl> 
<dt>daily, day, 1day, 1days, 2day, 2days, 1da, 2da, ...</dt> 
<dd>Every day or a number of days.  </dd> 
<dt>weekdays</dt> 
<dd>Mondays, Tuesdays, Wednesdays, Thursdays, Fridays and skipping weekend days.  </dd> 
<dt>weekly, 1wk, 2wks, ...</dt> 
<dd>Every week or a number of weeks.  </dd> 
<dt>biweekly, fortnight</dt> 
<dd>Every two weeks.  </dd> 
<dt>monthly, month, 1mo, 2mo, ...</dt> 
<dd>Every month.  </dd> 
<dt>quarterly, 1qtr, 2qtrs, ...</dt> 
<dd>Every three months, a quarter, or a number of quarters.  </dd> 
<dt>semiannual</dt> 
<dd>Every six months.  </dd> 
<dt>annual, yearly, 1yr, 2yrs, ...</dt> 
<dd>Every year or a number of years.  </dd> 
<dt>biannual, biyearly, 2yr</dt> 
<dd>Every two years.</dd>
</dl>  <h2>CONTEXT</h2>
<p>Context is a user-defined query, which is automatically applied to all commands that filter the task list and to commands that create new tasks (add, log). For example, any report command will have its result affected by the current active context. Here is a list of the commands that are affected:</p>

<pre>    add
    burndown
    count
    delete
    denotate
    done
    duplicate
    edit
    history
    log
    prepend
    projects
    purge
    start
    stats
    stop
    summary
    tags</pre>
<p>All other commands are NOT affected by the context.</p>

<pre>    $ task list
    ID Age Project  Description        Urg
    1  2d  Sport    Run 5 miles        1.42
    2  1d  Home     Clean the dishes   1.14</pre>

<pre>    $ task context home
    Context 'home' set. Use 'task context none' to remove.</pre>

<pre>    $ task list
    ID Age Project  Description        Urg
    2  1d  Home     Clean the dishes   1.14
    Context 'home' set. Use 'task context none' to remove.</pre>
<p>Task list got automatically filtered for project:Home.</p>

<pre>    $ task add Vaccuum the carpet
    Created task 3.
    Context 'home' set. Use 'task context none' to remove.</pre>

<pre>    $ task list
    ID Age Project  Description         Urg
    2  1d  Home     Clean the dishes    1.14
    3  5s  Home     Vaccuum the carpet  1.14
    Context 'home' set. Use 'task context none' to remove.</pre>
<p>Note that the newly added task &quot;Vaccuum the carpet&quot; has &quot;project:Home&quot; set automatically.</p>
<p>As seen in the example above, context is applied by specifying its name to the &quot;context&quot; command. To change the currently applied context, just pass the new context's name to the 'context' command.</p>
<p>To unset any context, use the 'none' subcommand.</p>

<pre>    $ task context none
    Context unset.</pre>

<pre>    $ task list
    ID Age Project  Description         Urg
    1  2d  Sport    Run 5 miles         1.42
    2  1d  Home     Clean the dishes    1.14
    3  7s  Home     Vaccuum the carpet  1.14</pre>
<p>Context can be defined using the 'define' subcommand, specifying both the name of the new context, and it's assigned filter.</p>

<pre>    $ task context define home project:Home
    Are you sure you want to add 'context.home.read' with a value of 'project:Home'? (yes/no) yes
    Are you sure you want to add 'context.home.write' with a value of 'project:Home'? (yes/no) yes
    Context 'home' successfully defined.</pre>
<p>Note that you were separately prompted to set the 'read' and 'write' context. This allows you to specify contexts that only work for reporting commands or only for commands that create tasks.</p>
<p>To remove the definition, use the 'delete' subcommand.</p>

<pre>    $ task context delete home
    Are you sure you want to remove 'context.home.read'? (yes/no) yes
    Are you sure you want to remove 'context.home.write'? (yes/no) yes
    Context 'home' deleted.</pre>
<p>To check what is the currently active context, use the 'show' subcommand.</p>

<pre>    $ task context show
    Context 'home' with
    * read filter: '+home'
    * write filter: '+home'
    is currently applied.</pre>
<p>Contexts can store arbitrarily complex filters.</p>

<pre>    $ task context define family project:Family or +paul or +nancy
    Are you sure you want to add 'context.family.read' with a value of 'project:Family or +paul or +nancy'? (yes/no) yes
    Are you sure you want to add 'context.family.write' with a value of 'project:Family or +paul or +nancy'? (yes/no) no
    Context 'family' successfully defined.</pre>
<p>Contexts are permanent, and the currently set context name is stored in the &quot;context&quot; configuration variable. The context definition is stored in the &quot;context.&lt;name&gt;.read&quot; configuration variable (for reporting commands) and &quot;context.&lt;name&gt;.write&quot; configuration variable (for task additions, i.e. task add/log).</p>
<p>Note that in the example above, the user decided not to define the complex filter as writeable context. The reason for this decision is that the complex filter in the example does not directly translate to a modification. In fact, if such a context is used as a writeable context, the following happens:</p>

<pre>    $ task add Call Paul
    Created task 4.
    Context 'family' set. Use 'task context none' to remove.</pre>

<pre>    $ task 4 list
    ID Age  Project Tags       Description      Urg
     4 9min Family  nancy paul or or Call Paul    0</pre>

<p>There is no clear mapping between the complex filter used and the modifications (should only the project be set? only the tags? both?). Additionally note the 'or' operators being present in the description. Taskwarrior does not try to guess the user intention here, and instead, the user is expected to set the &quot;context.&lt;name&gt;.write&quot; variable to make their intention explicit, for example:</p>

<pre>    $ task config context.family.write project:Family
    Are you sure you want to change the value of 'context.family.write' from 'project:Family or +paul or +nancy' to 'project:Family'? (yes/no) yes
    Config file /home/tbabej/.config/task/taskrc modified.</pre>

<pre>    $ task context
    Name   Type  Definition                        Active
    family read  project:Family or +paul or +nancy yes
           write project:Family                    yes
    home   read  +home                             no
           write +home                             no</pre>
<p>Note how read and write contexts differ for context &quot;family&quot;, while for context &quot;home&quot; they stay the same.</p>
<p>In addition, every configuration parameter can be overridden for the current context, by specifying context.&lt;name&gt;.rc.&lt;parameter&gt;. For example, if the default command for the family context should be displaying the family_report:</p>

<pre>    $ task config context.family.rc.default.command family_report</pre>
 <h2>COMMAND ABBREVIATION</h2>
<p>All Taskwarrior commands may be abbreviated as long as a unique prefix is used, for example:</p>

<pre>  $ task li</pre>
<p>is an unambiguous abbreviation for</p>

<pre>  $ task list</pre>
<p>but</p>

<pre>  $ task l</pre>
<p>could be list, ls or long.</p>
<p>Note that you can restrict the minimum abbreviation size using the configuration setting:</p>

<pre>  abbreviation.minimum=3</pre>
 <h2>SPECIFYING DESCRIPTIONS</h2>
<p>Some task descriptions need to be escaped because of the shell and the special meaning of some characters to the shell. This can be done either by adding quotes to the description or escaping the special character:</p>

<pre>  $ task add &quot;quoted ' quote&quot;
  $ task add escaped \' quote</pre>
<p>The argument -- (a double dash) tells Taskwarrior to treat all other args as description:</p>

<pre>  $ task add -- project:Home needs scheduling</pre>
<p>In other situations, the shell sees spaces and breaks up arguments. For example, this command:</p>

<pre>  $ task 123 modify /from this/to that/</pre>
<p>is broken up into several arguments, which is corrected with quotes:</p>

<pre>  $ task 123 modify &quot;/from this/to that/&quot;</pre>
<p>It is sometimes necessary to force the shell to pass quotes to Taskwarrior intact, so you can use:</p>

<pre>  $ task add project:\'Three Word Project\' description</pre>
<p>Taskwarrior supports Unicode using only the UTF8 encoding.</p>
 <h2>CONFIGURATION FILE AND OVERRIDE OPTIONS</h2>
<p>Taskwarrior stores its configuration in a file in the user's home directory: ~/.taskrc. The default configuration file can be overridden with:</p>

<dl> 
<dt><b>task rc:&lt;path-to-alternate-file&gt; ...</b></dt> 
<dd>Specifies an alternate configuration file with highest priority.  </dd> 
<dt><b>TASKRC=&lt;path-to-alternate-file&gt; task ..</b></dt> 
<dd>The environment variable specifies an alternate configuration file to use.  </dd> 
<dt><b>XDG_CONFIG_HOME=&lt;path-to-alternate-config-home&gt; task ..</b></dt> 
<dd>The environment variable specifies an alternate configuration file to use.  </dd> 
<dt><b>task rc.&lt;name&gt;:&lt;value&gt; ...</b></dt> 
<dd><b>task rc.&lt;name&gt;=&lt;value&gt; ...</b> Specifies individual configuration file overrides.  </dd> 
<dt><b>TASKDATA=/tmp/.task task ...</b></dt> 
<dd>The environment variable overrides the default, and the 'data.location' configuration setting of the task data directory.  </dd>
</dl> <h2>MORE EXAMPLES</h2>
<p>For examples please see the online documentation starting at</p>

<p>&lt;https://taskwarrior.org/docs&gt;</p>
<p>Note that the online documentation can be more detailed and more current than this man page.</p>
 <h2>FILES</h2>
<dl> 
<dt>~/.taskrc</dt> 
<dd>User configuration file - see also <a href="/docs/linux/man/5-taskrc/">taskrc</a>(5). Note that this can be overridden on the command line or by the TASKRC environment variable. Also, if <i>~/.taskrc</i> doesn't exist and XDG_CONFIG_HOME environment variable is defined, taskwarrior will check if $XDG_CONFIG_HOME/task/taskrc exists and attempt to read it  </dd> 
<dt>~/.task</dt> 
<dd>The default directory where task stores its data. The location can be configured in the configuration variable 'data.location', or overridden with the TASKDATA environment variable.  </dd> 
<dt>~/.task/taskchampion.sqlite3</dt> 
<dd>The database file.  </dd>
</dl> <h2>CREDITS &amp; COPYRIGHTS</h2>
<p>Copyright (C) 2006 - 2021 T. Babej, P. Beckingham, F. Hernandez.</p>
<p>Taskwarrior is distributed under the MIT license. See https://www.opensource.org/licenses/mit-license.php for more information.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-taskrc/">taskrc</a>(5),</b> <b><a href="/docs/linux/man/5-task-color/">task-color</a>(5),</b> <b><a href="/docs/linux/man/5-task-sync/">task-sync</a>(5)</b></p>
<p>For more information regarding Taskwarrior, see the following:</p>

<dl> 
<dt>The official site at</dt> 
<dd>&lt;https://taskwarrior.org&gt;  </dd> 
<dt>The official code repository at</dt> 
<dd>&lt;https://github.com/GothenburgBitFactory/taskwarrior&gt;  </dd> 
<dt>You can contact the project by emailing</dt> 
<dd>&lt;support@GothenburgBitFactory.org&gt;  </dd>
</dl> <h2>REPORTING BUGS</h2>
<dl> 
<dt>Bugs in Taskwarrior may be reported to the issue-tracker at</dt> 
<dd>&lt;https://github.com/GothenburgBitFactory/taskwarrior/issues&gt;</dd>
</dl>

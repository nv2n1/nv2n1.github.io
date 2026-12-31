---

title: "taskrc(5)"
name: "taskrc"
section: "5"
letter: "t"
url: "/docs/linux/man/5-taskrc/"
description: "taskrc – Configuration details for the task(1) command"
---

<p>taskrc – Configuration details for the <a href="/docs/linux/man/1-task/">task</a>(1) command</p>
 <h2>SYNOPSIS</h2>
<pre><code>$HOME/.taskrc
task rc:&lt;directory-path&gt;/.taskrc ...
TASKRC=&lt;directory-path&gt;/.taskrc task ...
XDG_CONFIG_HOME=&lt;directory-path&gt;/task/taskrc task ...</code></pre><h2>DESCRIPTION</h2>
<p><b>Taskwarrior</b> obtains its configuration data from a file called <i>.taskrc</i> . This file is normally located in the user's home directory:</p>

<pre>    $HOME/.taskrc</pre>
<p>The default location can be overridden using the <i>rc:</i> attribute when running task:</p>

<pre>    $ task rc:&lt;directory-path&gt;/.taskrc ...</pre>
<p>or using the TASKRC environment variable:</p>

<pre>    $ TASKRC=/tmp/.taskrc task ...</pre>
<p>Additionally, if no ~/.taskrc exists, taskwarrior will check if the XDG_CONFIG_HOME environment variable is defined:</p>

<pre>    $ XDG_CONFIG_HOME=~/.config task ...</pre>
<p>Individual options can be overridden by using the <i>rc.&lt;name&gt;:</i> attribute when running task:</p>

<pre>    $ task rc.&lt;name&gt;:&lt;value&gt; ...</pre>
<p>or</p>

<pre>    $ task rc.&lt;name&gt;=&lt;value&gt; ...</pre>
<p>If <b>Taskwarrior</b> is run without an existing configuration file it will ask if it should create a default, sample <i>.taskrc</i> file in the user's home directory.</p>
<p>The .taskrc file follows a very simple syntax defining name/value pairs:</p>

<pre>    &lt;name&gt; = &lt;value&gt;</pre>
<p>There may be whitespace around &lt;name&gt;, '=' and &lt;value&gt;, and it is ignored. Whitespace within the &lt;value&gt; is left intact. Whitespace is not permitted in comma-separated lists. The entry must be on a single line, no continuations. Values support UTF8 as well as JSON encoding, such as \uNNNN.</p>
<p>Note that Taskwarrior is flexible about the values used to represent Boolean items. You can use &quot;1&quot; to enable, anything else is interpreted as disabled. The values &quot;on&quot;, &quot;yes&quot;, &quot;y&quot; and &quot;true&quot; are also supported.</p>

<pre>    include &lt;file&gt;</pre>
<p>There may be whitespace around 'include' and &lt;file&gt;. The file may be an absolute or relative path, and the special character '~' is expanded to mean $HOME. If relative path is specified, the it will be evaluated as relative with respect to the following directories (listed in order of precedence): 1. the current working directory 2. the directory containing the taskrc file 3. the directories set by the package manager (which usually contain <br/> pre-defined themes)</p>
<p>Note that environment variables are also expanded in paths (and any other taskrc variables).</p>

<pre>    # &lt;comment&gt;</pre>
<p>A comment consists of the character '#', and extends from the '#' to the end of the line. There is no way to comment a multi-line block. There may be blank lines.</p>
<p>Almost every value has a default setting, and an empty .taskrc file is one that makes use of every default. The contents of the .taskrc file therefore represent overrides of the default values. To remove a default value completely there must be an entry like this:</p>

<pre>    &lt;name&gt; =</pre>
<p>This entry overrides the default value with a blank value.</p>
 <h2>EDITING</h2>
<p>You can edit your .taskrc file by hand if you wish, or you can use the 'config' command. To permanently set a value in your .taskrc file, use this command:</p>

<pre>    $ task config nag &quot;You have more urgent tasks.&quot;</pre>
<p>To delete an entry, use this command:</p>

<pre>    $ task config nag</pre>
<p>Taskwarrior will then use the default value. To explicitly set a value to blank, and therefore avoid using the default value, use this command:</p>

<pre>    $ task config nag &quot;&quot;</pre>
<p>Taskwarrior will also display all your settings with this command:</p>

<pre>    $ task show</pre>
<p>and in addition, will also perform a check of all the values in the file, warning you of anything it finds amiss.</p>
 <h2>NESTING CONFIGURATION FILES</h2>
<p>The .taskrc can include other files containing configuration settings by using the <b>include</b> statement:</p>

<pre>    include &lt;path/to/the/configuration/file/to/be/included&gt;</pre>
<p>By using include files you can divide your main configuration file into several ones containing just the relevant configuration data like colors, etc.</p>
<p>There are two excellent uses of includes in your .taskrc, shown here:</p>

<pre>    include holidays.en-US.rc
    include dark-16.theme</pre>
<p>This includes two standard files that are distributed with Taskwarrior, which define a set of US holidays, and set up a 16-color theme to use, to color the reports and calendar.</p>
 <h2>ENVIRONMENT VARIABLES</h2>
<p>These environment variables override defaults, but not command-line arguments.</p>

<dl> 
<dt><b>TASKDATA=~/.task</b></dt> 
<dd>This overrides the default path for the Taskwarrior data.  </dd> 
<dt><b>TASKRC=~/.taskrc</b></dt> 
<dd>This overrides the default RC file.</dd>
</dl>
<p>This environment variable will be checked if <i>~/.taskrc</i> doesn't exist</p>

<dl> 
<dt><b>XDG_CONFIG_HOME=~/.config</b></dt> 
<dd>If set, taskwarrior will look for a <i>$XDG_CONFIG_HOME/task/taskrc</i> file  </dd>
</dl> <h2>CONFIGURATION VARIABLES</h2>
<p>Valid variable names and their default values are:</p>
 <h3>FILES</h3>
<dl> 
<dt><b>data.location=$HOME/.task</b></dt> 
<dd>This is a path to the directory containing all the Taskwarrior data. By default, it is set up to be ~/.task, for example: /home/paul/.task <p>Note that you can use the <b>~</b> shell meta character, which will be properly expanded.</p> <p>Note that the TASKDATA environment variable overrides this setting.</p>  </dd> 
<dt><b>hooks.location=$HOME/.task/hooks</b></dt> 
<dd>This is a path to the hook scripts directory. By default it is ~/.task/hooks.  </dd> 
<dt><b>gc=1</b></dt> 
<dd>Can be used to temporarily suspend rebuilding, so that task IDs don't change. Rebuilding requires read/write access to the database, so disabling `gc` may result in better performance. <p>Note that this should be used in the form of a command line override (task rc.gc=0 ...), and not permanently used in the .taskrc file, as this significantly affects performance in the long term.</p>  </dd> 
<dt><b>purge.on-sync=0</b></dt> 
<dd>If set, old tasks will be purged automatically after each synchronization. Tasks are identified as &quot;old&quot; when they have status &quot;Deleted&quot; and have not been modified for 180 days.  </dd> 
<dt><b>hooks=1</b></dt> 
<dd>This master control switch enables hook script processing. The default value is '1', but certain extensions and environments may need to disable hooks.  </dd> 
<dt><b>exit.on.missing.db=0</b></dt> 
<dd>When set to '1' causes the program to exit if the database (~/.task or rc.data.location or TASKDATA override) is missing. Default value is '0'.  </dd>
</dl> <h3>TERMINAL</h3>
<dl> 
<dt><b>detection=1</b></dt> 
<dd>Determines whether to use ioctl to establish the size of the window you are using, for text wrapping.  </dd> 
<dt><b>limit:25</b></dt> 
<dd>Specifies the desired number of tasks a report should show, if a positive integer is given. The value 'page' may also be used, and will limit the report output to as many lines of text as will fit on screen. Default value is '25'.  </dd> 
<dt><b>defaultwidth=80</b></dt> 
<dd>The width of output used when auto-detection support is not available. Defaults to 80. If set to 0, it is interpreted as infinite width, therefore with no word-wrapping; this is useful when redirecting report output to a file for subsequent handling.  </dd> 
<dt><b>defaultheight=24</b></dt> 
<dd>The height of output used when auto-detection support is not available. Defaults to 24. If set to 0, it is interpreted as infinite height. This is useful when redirecting charts to a file for subsequent handling.  </dd> 
<dt><b>avoidlastcolumn=0</b></dt> 
<dd>Causes the width of the terminal minus one to be used as the full width. This avoids placing color codes in the last column which can cause problems for Cygwin users. Default value is '0'.  </dd> 
<dt><b>hyphenate=1</b></dt> 
<dd>Hyphenates lines when wrapping breaks occur mid-word. Default value is '1'.  </dd> 
<dt><b>editor=editor</b></dt> 
<dd>Specifies which text editor you wish to use for when the <b>task edit &lt;ID&gt;</b> command is used. Taskwarrior will first look for this configuration variable. If found, it is used. Otherwise it will look for the $VISUAL or $EDITOR environment variables, before it defaults to using &quot;editor&quot;.  </dd> 
<dt><b>reserved.lines=1</b></dt> 
<dd>This is the number of lines reserved at the bottom of the screen for the shell prompt. This is only referenced when 'limit:page' is used.  </dd>
</dl> <h3>MISCELLANEOUS</h3>
<dl> 
<dt><b>verbose=1|0|nothing|list...</b></dt> 
<dd>When set to &quot;1&quot; (the default), helpful explanatory comments are added to all output from Taskwarrior. Setting this to &quot;0&quot; means that you would see regular output. <p>The special value &quot;nothing&quot; can be used to eliminate all optional output, which results in only the formatted data being shown, with nothing else. This output is most readily parsed and used by shell scripts.</p> <p>Alternatively, you can specify a comma-separated list of verbosity tokens that control specific occasions when output is generated. This list may contain:</p>  <pre>    blank      Inserts extra blank lines in output, for clarity
    header     Messages that appear before report output (this includes .taskrc/.task overrides and the &quot;[task next]&quot; message)
    footnote   Messages that appear after report output (mostly status messages and change descriptions)
    label      Column labels on tabular reports
    new-id     Provides feedback on any new task with IDs (and UUIDs for new tasks with ID 0, such as new completed tasks).
    new-uuid   Provides feedback on any new task with UUIDs. Overrides new-id. Useful for automation.
    news       Reminds to read new release highlights until the user runs &quot;task news&quot;.
    affected   Reports 'N tasks affected' and similar
    edit       Used the verbose template for the 'edit' command
    special    Feedback when applying special tags
    project    Feedback about project status changes
    sync       Feedback about sync
    filter     Shows the filter used in the command
    context    Show the current context. Displayed in footnote.
    override   Notification when configuration options are overridden
    recur      Notification when a new recurring task instance is created
    default    Notifications about taskwarrior choosing to perform a default action.</pre> <p>The tokens &quot;affected&quot;, &quot;new-id&quot;, &quot;new-uuid&quot;, &quot;project&quot;, &quot;override&quot; and &quot;recur&quot; imply &quot;footnote&quot;.</p> <p>The token &quot;default&quot; implies &quot;header&quot;.</p> <p>Note that the &quot;1&quot; setting is equivalent to all the tokens being specified, and the &quot;nothing&quot; setting is equivalent to none of the tokens being specified.</p> <p>Here are the shortcut equivalents:</p>  <pre>    verbose=on
    verbose=blank,header,footnote,label,new-id,news,affected,edit,special,project,sync,filter,override,recur</pre>  <pre>    verbose=0
    verbose=blank,label,new-id,edit</pre>  <pre>    verbose=nothing
    verbose=</pre> <p>Those additional comments are sent to the standard error for header, footnote and project. The others are sent to standard output.</p>  </dd> 
<dt><b>confirmation=1</b></dt> 
<dd>May be &quot;1&quot; or &quot;0&quot;, and determines whether Taskwarrior will ask for confirmation before deleting a task or performing the undo command. The default value is &quot;1&quot;. Consider leaving this enabled, for safety.  </dd> 
<dt><b>allow.empty.filter=1</b></dt> 
<dd>An empty filter combined with a write command is potentially a way to modify all tasks by mistake, and when this is detected, confirmation is required. Setting this to '0' means that it is an error to use a write command with no filter.  </dd> 
<dt><b>indent.annotation=2</b></dt> 
<dd>Controls the number of spaces to indent annotations when shown beneath the description field. The default value is &quot;2&quot;.  </dd> 
<dt><b>indent.report=0</b></dt> 
<dd>Controls the indentation of the entire report output. Default is &quot;0&quot;.  </dd> 
<dt><b>row.padding=0</b></dt> 
<dd>Controls left and right padding around each row of the report output. Default is &quot;0&quot;.  </dd> 
<dt><b>column.padding=0</b></dt> 
<dd>Controls padding between columns of the report output. Default is &quot;1&quot;.  </dd> 
<dt><b>bulk=3</b></dt> 
<dd>Is a number, defaulting to 3. When this number or greater of tasks are modified in a single command, confirmation will be required, regardless of the value of <b>confirmation</b> variable. The special value bulk=0 is treated as an infinity. <p>This is useful for preventing large-scale unintended changes.</p>  </dd> 
<dt><b>nag=You have more urgent tasks.</b></dt> 
<dd>This may be a string of text, or blank. It is used as a prompt when a task is started of completed, when there are other tasks with a higher urgency. Default value is: 'You have more urgent tasks'. It is a gentle reminder that you are contradicting your own urgency settings.  </dd> 
<dt><b>list.all.projects=0</b></dt> 
<dd>May be &quot;1&quot; or &quot;0&quot;, and determines whether the 'projects' command lists all the project names you have used, or just the ones used in active tasks. The default value is &quot;0&quot;.  </dd> 
<dt><b>summary.all.projects=0</b></dt> 
<dd>If set to &quot;1&quot;, shows all projects in the summary report, even if there are no pending tasks. The default value is &quot;0&quot;.  </dd> 
<dt><b>complete.all.tags=1</b></dt> 
<dd>May be &quot;1&quot; or &quot;0&quot;, and determines whether the tab completion scripts consider all the tag names you have used, or just the ones used in active tasks. The default value is &quot;0&quot;.  </dd> 
<dt><b>list.all.tags=1</b></dt> 
<dd>May be &quot;1&quot; or &quot;0&quot;, and determines whether the 'tags' command lists all the tag names you have used, or just the ones used in active tasks. The default value is &quot;0&quot;.  </dd> 
<dt><b>print.empty.columns=1</b></dt> 
<dd>May be &quot;1&quot; or &quot;0&quot;, and determines whether columns with no data for any task are printed. Defaults to &quot;0&quot;.  </dd> 
<dt><b>search.case.sensitive=1</b></dt> 
<dd>May be &quot;1&quot; or &quot;0&quot;, and determines whether keyword lookup and substitutions on the description and annotations are done in a case sensitive way. Defaults to &quot;1&quot; on most platforms. Defaults to &quot;0&quot; on Cygwin due to older regex library problems with case-insensitivity.  </dd> 
<dt><b>regex=1</b></dt> 
<dd>Controls whether regular expression support is enabled. The default value is &quot;1&quot;.  </dd> 
<dt><b>xterm.title=1</b></dt> 
<dd>Sets the xterm window title when reports are run. Defaults to &quot;0&quot;.  </dd> 
<dt><b>expressions=infix|postfix</b></dt> 
<dd>Sets a preference for infix expressions (1 + 2) or postfix expressions (1 2 +). Defaults to infix.  </dd> 
<dt><b>json.array=1</b></dt> 
<dd>Determines whether the export command encloses the JSON output in '[...]' and adds ',' after each exported task object to create a properly-formed JSON array. With json.array=0, export writes raw JSON objects to STDOUT, one per line. Defaults to &quot;1&quot;.  </dd> 
<dt><b>_forcecolor=1</b></dt> 
<dd>Taskwarrior shuts off color automatically when the output is not sent directly to a TTY. For example, this command:  </dd>
</dl> <p>$ task list &gt; file</p>
<p>will not use any color. To override this, use:</p>

<p>$ task rc._forcecolor=yes list &gt; file</p> <p>Defaults to &quot;0&quot;.</p>

<dl> 
<dt><b>active.indicator=*</b></dt> 
<dd>The character or string to show in the start.active column. Defaults to *.  </dd> 
<dt><b>tag.indicator=+</b></dt> 
<dd>The character or string to show in the tag.indicator column. Defaults to +.  </dd> 
<dt><b>dependency.indicator=D</b></dt> 
<dd>The character or string to show in the depends.indicator column. Defaults to D.  </dd> 
<dt><b>uda.&lt;name&gt;.indicator=U</b></dt> 
<dd>The character or string to show in the &lt;uda&gt;.indicator column. Defaults to U.  </dd> 
<dt><b>recurrence=1</b></dt> 
<dd>Controls whether recurrence is enabled, and whether recurring tasks continue to generate new task instances. Defaults to &quot;1&quot;. <p>If you are syncing multiple clients, then it is advised that you set 'recurrence=1' on your primary client, and 'recurrence=0' on ALL other clients. This is a workaround for a duplication bug.</p>  </dd> 
<dt><b>recurrence.confirmation=prompt</b></dt> 
<dd>Controls whether changes to recurring tasks propagates to other child tasks with or without confirmation. A value of 'yes' means propagate changes without confirmation. A value of 'no' means do not propagate changes and don't ask for confirmation. A value of 'prompt' prompts you every time. Defaults to 'prompt'.  </dd> 
<dt><b>recurrence.indicator=R</b></dt> 
<dd>The character or string to show in the recurrence_indicator column. Defaults to R.  </dd> 
<dt><b>recurrence.limit=1</b></dt> 
<dd>The number of future recurring tasks to show. Defaults to 1. For example, if a weekly recurring task is added with a due date of tomorrow, and recurrence.limit is set to 2, then a report will list 2 pending recurring tasks, one for tomorrow, and one for a week from tomorrow.  </dd> 
<dt><b>abbreviation.minimum=2</b></dt> 
<dd>Minimum length of any abbreviated command/value. This means that &quot;ve&quot;, &quot;ver&quot;, &quot;vers&quot;, &quot;versi&quot;, &quot;versio&quot; will all equate to &quot;version&quot;, but &quot;v&quot; will not. Default is 2.  </dd> 
<dt><b>debug=0</b></dt> 
<dd>Taskwarrior has a debug mode that causes diagnostic output to be displayed. Typically this is not something anyone would want, but when reporting a bug, debug output can be useful. It can also help explain how the command line is being parsed, but the information is displayed in a developer-friendly, not a user-friendly way. <p>Turning debug on automatically sets debug.hooks=1 and debug.parser=1 if they do not already have assigned values. Defaults to &quot;0&quot;.</p>  </dd> 
<dt><b>debug.hooks=0</b></dt> 
<dd>Controls the hook system diagnostic level. Level 0 means no diagnostics. Level 1 shows hook calls. Level 2 also shows exit status and I/O.  </dd> 
<dt><b>debug.parser=0</b></dt> 
<dd>Controls the parser diagnostic level. Level 0 shows no diagnostics. Level 1 shows the final parse tree. Level 2 shows the parse tree from all phases of the parse. Level 3 shows expression evaluation details.  </dd> 
<dt><b>obfuscate=0</b></dt> 
<dd>When set to '1', will replace all report text with 'xxx'. This is useful for sharing report output in bug reports. Default value is '0'.  </dd> 
<dt><b>alias.rm=delete</b></dt> 
<dd>Taskwarrior supports command aliases. This alias provides an alternate name (rm) for the delete command. You can use aliases to provide alternate names for any of the commands. Several commands you may use are actually aliases - the 'history' report, for example, or 'export'.  </dd> 
<dt><b>burndown.cumulative=1</b></dt> 
<dd>May be &quot;1&quot; or &quot;0&quot;, and controls the behaviour of the burndown command. When set to 1, it sums up all completed tasks, otherwise they only get plotted in the interval where the task was completed. Defaults to 1.  </dd>
</dl> <h3>DATES</h3>
<dl> 
<dt><b>dateformat=Y-M-D</b></dt> 
 
<dt><b>dateformat.report=</b></dt> 
 
<dt><b>dateformat.holiday=YMD</b></dt> 
 
<dt><b>dateformat.edit=Y-M-D H:N:S</b></dt> 
 
<dt><b>dateformat.info=Y-M-D H:N:S</b></dt> 
 
<dt><b>dateformat.annotation=</b></dt> 
 
<dt><b>report.X.dateformat=Y-M-D</b></dt> 
<dd>This is a string of characters that defines how Taskwarrior formats date values. The precedence order for the configuration variable is report.X.dateformat then dateformat.report then dateformat for formatting the due dates in reports. If both report.X.dateformat and dateformat.report are not set then dateformat will be applied to the date. Entered dates as well as all other displayed dates in reports are formatted according to dateformat. <p>The default value is the ISO-8601 standard: Y-M-D. The string can contain the characters:</p>  <pre>    m  minimal-digit month,    for example 1 or 12
    d  minimal-digit day,      for example 1 or 30
    y  two-digit year,         for example 09 or 12
    D  two-digit day,          for example 01 or 30
    M  two-digit month,        for example 01 or 12
    Y  four-digit year,        for example 2009 or 2015
    a  short name of weekday,  for example Mon or Wed
    A  long name of weekday,   for example Monday or Wednesday
    b  short name of month,    for example Jan or Aug
    B  long name of month,     for example January or August
    v  minimal-digit week,     for example 3 or 37
    V  two-digit week,         for example 03 or 37
    h  minimal-digit hour,     for example 3 or 21
    n  minimal-digit minutes,  for example 5 or 42
    s  minimal-digit seconds,  for example 7 or 47
    H  two-digit hour,         for example 03 or 21
    N  two-digit minutes,      for example 05 or 42
    S  two-digit seconds,      for example 07 or 47
    J  three-digit Julian day, for example 023 or 365
    j  Julian day,             for example 23 or 365
    w  Week day,               for example 0 for Monday, 5 for Friday</pre>  </dd>
</dl>
<p>The characters 'v', 'V', 'a' and 'A' can only be used for formatting printed dates (not to parse them).</p>

<p>The string may also contain other characters to act as spacers, or formatting. Examples for other values of dateformat:</p>

<pre>    d/m/Y  would use for input and output 24/7/2009
    yMD    would use for input and output 090724
    M-D-Y  would use for input and output 07-24-2009</pre>

<p>Examples for other values of dateformat.report:</p>

<pre>    a D b Y (V)   would emit &quot;Fri 24 Jul 2009 (30)&quot;
    A, B D, Y     would emit &quot;Friday, July 24, 2009&quot;
    wV a Y-M-D    would emit &quot;w30 Fri 2009-07-24&quot;
    yMD.HN        would emit &quot;110124.2342&quot;
    m/d/Y H:N     would emit &quot;1/24/2011 10:42&quot;
    a D b Y H:N:S would emit &quot;Mon 24 Jan 2011 11:19:42&quot;</pre>

<p>Undefined fields are put to their minimal valid values (1 for month and day and 0 for hour, minutes and seconds) when there is at least one more global date field that is set. Otherwise, they are set to the corresponding values of &quot;now&quot;. For example:</p>

<pre>    8/1/2013  with m/d/Y   implies August 1, 2013 at midnight (inferred)
    8/1 20:40 with m/d H:N implies August 1, 2013 (inferred) at 20:40</pre>

<dl> 
<dt><b>date.iso=1</b></dt> 
<dd>Enables ISO-8601 date support. The default value is &quot;1&quot;.  </dd>
</dl> <h3>CALENDAR</h3>
<dl> 
<dt><b>weekstart=Sunday</b></dt> 
<dd>Determines the day a week starts. Valid values are Sunday or Monday only. The default value is &quot;Sunday&quot;.  </dd> 
<dt><b>displayweeknumber=1</b></dt> 
<dd>Determines if week numbers are displayed when using the &quot;task calendar&quot; command. The week number is dependent on the day a week starts. The default value is &quot;1&quot;.  </dd> 
<dt><b>due=7</b></dt> 
<dd>This is the number of days into the future that define when a task is considered due, and is colored accordingly. The default value is 7.  </dd> 
<dt><b>calendar.details=sparse</b></dt> 
<dd>If set to &quot;full&quot; running &quot;task calendar&quot; will display the details of tasks with due dates that fall into the calendar period. The corresponding days will be color-coded in the calendar. If set to &quot;sparse&quot; only the corresponding days will be color coded and no details will be displayed. The displaying of due dates with details is turned off by setting the variable to &quot;none&quot;. The default value is &quot;sparse&quot;.  </dd> 
<dt><b>calendar.details.report=list</b></dt> 
<dd>The report to run when displaying the details of tasks with due dates when running the &quot;task calendar&quot; command. The default value is &quot;list&quot;.  </dd> 
<dt><b>calendar.offset=0</b></dt> 
<dd>If &quot;1&quot; the first month in the calendar report is effectively changed by the offset value specified in calendar.offset.value. It defaults to &quot;0&quot;.  </dd> 
<dt><b>calendar.offset.value=-1</b></dt> 
<dd>The offset value to apply to the first month in the calendar report. The default value is &quot;-1&quot;.  </dd> 
<dt><b>calendar.holidays=none</b></dt> 
<dd>If set to full running &quot;task calendar&quot; will display holidays in the calendar by color-coding the corresponding days. A detailed list with the dates and names of the holidays is also shown. If set to sparse only the days are color-coded and no details on the holidays will be displayed. The displaying of holidays is turned off by setting the variable to none. The default value is &quot;none&quot;.  </dd> 
<dt><b>calendar.legend=1</b></dt> 
<dd>Determines whether the calendar legend is displayed. The default value is &quot;1&quot;.  </dd> 
<dt><b>calendar.monthsperline=N</b></dt> 
<dd>Determines how many months the &quot;task calendar&quot; command renders across the screen. Defaults to however many will fit. If more months than will fit are specified, Taskwarrior will only show as many that will fit.  </dd>
</dl> <h3>JOURNAL ENTRIES</h3>
<dl> 
<dt><b>journal.time=0</b></dt> 
<dd>May be &quot;1&quot; or &quot;0&quot;, and determines whether the 'start' and 'stop' commands should record an annotation when being executed. The default value is &quot;0&quot;. The text of the corresponding annotations is controlled by:  </dd> 
<dt><b>journal.time.start.annotation=Started task</b></dt> 
<dd>The text of the annotation that is recorded when executing the start command and having set journal.time.  </dd> 
<dt><b>journal.time.stop.annotation=Stopped task</b></dt> 
<dd>The text of the annotation that is recorded when executing the stop command and having set journal.time.  </dd> 
<dt><b>journal.info=1</b></dt> 
<dd>When enabled, this setting causes a change log of each task to be displayed by the 'info' command. Default value is &quot;1&quot;.  </dd>
</dl> <h3>HOLIDAYS</h3>
<p>Holidays are entered either directly in the .taskrc file or via an include file that is specified in .taskrc. For single-day holidays the name and the date is required to be given:</p>

<pre>    holiday.towel.name=Day of the towel
    holiday.towel.date=20100525</pre>
<p>For holidays that span a range of days (i.e. vacation), you can use a start date and an end date:</p>

<pre>    holiday.sysadmin.name=System Administrator Appreciation Week
    holiday.sysadmin.start=20100730
    holiday.sysadmin.end=20100805</pre>

<p>Dates are to be entered according to the setting in the dateformat.holiday variable.</p>

<p>The following holidays are computed automatically: Good Friday (goodfriday), Easter (easter), Easter Monday (eastermonday), Ascension (ascension), Pentecost (pentecost). The date for these holidays is the given keyword:</p>

<pre>    holiday.eastersunday.name=Easter
    holiday.eastersunday.date=easter</pre>
<p>Note that the Taskwarrior distribution contains example holiday files that can be included like this:</p>

<pre>    include holidays.en-US.rc</pre>
 <h3>DEPENDENCIES</h3>
<dl> 
<dt><b>dependency.reminder=1</b></dt> 
<dd>Determines whether dependency chain violations generate reminders.  </dd> 
<dt><b>dependency.confirmation=1</b></dt> 
<dd>Determines whether dependency chain repair requires confirmation.  </dd>
</dl> <h3>COLOR CONTROLS</h3>
<dl> 
<dt><b>color=1</b></dt> 
<dd>May be &quot;1&quot; or &quot;0&quot;. Determines whether Taskwarrior uses color. When &quot;0&quot;, will use dashes (-----) to underline column headings.  </dd> 
<dt><b>fontunderline=1</b></dt> 
<dd>Determines if font underlines or ASCII dashes should be used to underline headers, even when color is enabled.</dd>
</dl>
<p>Taskwarrior has a number of coloration rules. They correspond to a particular attribute of a task, such as it being due, or being active, and specifies the automatic coloring of that task. A list of valid colors, depending on your terminal, can be obtained by running the command:</p>

<p><b>task colors</b></p>

<p>Note that no default values are listed here - the defaults now correspond to the dark-256.theme (Linux) and dark-16.theme (other) theme values. The coloration rules are as follows:</p>

<p><b>color.due.today</b> Task is due today
<br/>
<b>color.active</b> Task is started, therefore active.
<br/>
<b>color.scheduled</b> Task is scheduled, therefore ready for work.
<br/>
<b>color.until</b> Task has an expiration date.
<br/>
<b>color.blocking</b> Task is blocking another in a dependency.
<br/>
<b>color.blocked</b> Task is blocked by a dependency.
<br/>
<b>color.overdue</b> Task is overdue (due some time prior to now).
<br/>
<b>color.due</b> Task is coming due.
<br/>
<b>color.project.none</b> Task does not have an assigned project.
<br/>
<b>color.tag.none</b> Task has no tags.
<br/>
<b>color.tagged</b> Task has at least one tag.
<br/>
<b>color.recurring</b> Task is recurring.
<br/>
<b>color.completed</b> Task is completed.
<br/>
<b>color.deleted</b> Task is deleted.</p>

<p>To disable a coloration rule for which there is a default, set the value to nothing, for example:</p><pre>    color.tagged=</pre>

<p>By default, colors produced by rules blend. This has the advantage of conveying additional information, by producing combinations that are not used by any particular rule directly.</p><p>However, color blending can produce highlighting combinations which are not desired. In such cases, use the following option to disable this behaviour:</p> 
<dl> 
<dt><b>rule.color.merge=1</b></dt> 
<dd>Can be &quot;1&quot; or &quot;0&quot;. When &quot;0&quot;, disables merging of colors produced by different color rules. Use if your color scheme produces unpleasing foreground and background combinations. <p>See the <a href="/docs/linux/man/5-task-color/">task-color</a>(5) man pages for color details.</p> </dd>
</dl> <p>Certain attributes like tags, projects and keywords can have their own coloration rules.</p>

<dl> 
<dt><b>color.tag.X=yellow</b></dt> 
<dd>Colors any task that has the tag X.</dd>
</dl>

<dl> 
<dt><b>color.project.X=on green</b></dt> 
<dd>Colors any task assigned to project X.</dd>
</dl>

<dl> 
<dt><b>color.keyword.X=on blue</b></dt> 
<dd>Colors any task where the description or any annotation contains X.</dd>
</dl>

<dl> 
<dt><b>color.uda.X=on green</b></dt> 
<dd>Colors any task that has the user defined attribute X.</dd>
</dl>

<dl> 
<dt><b>color.uda.X.VALUE=on green</b></dt> 
<dd>Colors any task that has the user defined attribute X set to VALUE.</dd>
</dl>

<dl> 
<dt><b>color.uda.X.none=on green</b></dt> 
<dd>Colors any task that does not have the user defined attribute X.</dd>
</dl>

<dl> 
<dt><b>color.error=white on red</b></dt> 
<dd>Colors any of the error messages.</dd>
</dl>

<dl> 
<dt><b>color.warning=bold red</b></dt> 
<dd>Colors any of the warning messages.</dd>
</dl>

<dl> 
<dt><b>color.header=green</b></dt> 
<dd>Colors any of the messages printed prior to the report output.</dd>
</dl>

<dl> 
<dt><b>color.footnote=green</b></dt> 
<dd>Colors any of the messages printed last.</dd>
</dl>

<dl> 
<dt><b>color.summary.bar=on green</b></dt> 
<dd>Colors the summary progress bar. Should consist of a background color.</dd>
</dl>

<dl> 
<dt><b>color.summary.background=on black</b></dt> 
<dd>Colors the summary progress bar. Should consist of a background color.</dd>
</dl>

<dl> 
<dt><b>color.calendar.today=black on cyan</b></dt> 
<dd>Color of today in calendar.</dd>
</dl>

<dl> 
<dt><b>color.calendar.due=black on green</b></dt> 
<dd>Color of days with due tasks in calendar.</dd>
</dl>

<dl> 
<dt><b>color.calendar.due.today=black on magenta</b></dt> 
<dd>Color of today with due tasks in calendar.</dd>
</dl>

<dl> 
<dt><b>color.calendar.overdue=black on red</b></dt> 
<dd>Color of days with overdue tasks in calendar.</dd>
</dl>

<dl> 
<dt><b>color.calendar.scheduled=black on orange</b></dt> 
<dd>Color of days with scheduled tasks in calendar.</dd>
</dl>

<dl> 
<dt><b>color.calendar.weekend=bright white on black</b></dt> 
<dd>Color of weekend days in calendar.</dd>
</dl>

<dl> 
<dt><b>color.calendar.holiday=black on bright yellow</b></dt> 
<dd>Color of holidays in calendar.</dd>
</dl>

<dl> 
<dt><b>color.calendar.weeknumber=black on white</b></dt> 
<dd>Color of weeknumbers in calendar.</dd>
</dl>

<dl> 
<dt><b>color.label=</b></dt> 
<dd>Colors the report labels. Defaults to not use color.</dd>
</dl>

<dl> 
<dt><b>color.label.sort=</b></dt> 
<dd>Colors the report labels for sort columns. Defaults to color.label.</dd>
</dl>

<dl> 
<dt><b>color.alternate=on rgb253</b></dt> 
<dd>Color of alternate tasks. This is to apply a specific color to every other task in a report, which can make it easier to visually separate tasks. This is especially useful when tasks are displayed over multiple lines due to long descriptions or annotations.</dd>
</dl>

<dl> 
<dt><b>color.history.add=on red</b></dt> 

</dl><p><br/>
<b>color.history.done=on green</b>
<br/>
<b>color.history.delete=on yellow</b></p><p>Colors the bars on the ghistory report graphs. Defaults to red, green and yellow bars.</p>

<dl> 
<dt><b>color.burndown.pending=on red</b></dt> 

</dl><p><br/>
<b>color.burndown.started=on yellow</b>
<br/>
<b>color.burndown.done=on green</b></p><p>Colors the bars on the burndown reports graphs. Defaults to red, green and yellow bars.</p>

<dl> 
<dt><b>color.undo.before=red</b></dt> 

</dl><p><br/>
<b>color.undo.after=green</b></p><p>Colors used by the undo command, to indicate the values both before and after a change that is to be reverted.</p><p>Currently not supported.</p>
 
<dl> 
<dt><b>color.sync.added=green</b></dt> 

</dl><p><br/>
<b>color.sync.changed=yellow</b>
<br/>
<b>color.sync.rejected=red</b></p><p>Colors the output of the sync command.</p>

<dl> 
<dt><b>rule.precedence.color=due.today,active,blocking,blocked,overdue,due,</b></dt> 
<dd><b>scheduled,keyword.,project.,tag.,uda.,recurring,</b> <b>tagged,completed,deleted</b></dd>
</dl>
<p>This setting specifies the precedence of the color rules, from highest to lowest. Note that the prefix 'color.' is omitted (for brevity), and that any wildcard value (color.tag.XXX) is shortened to 'tag.', which places all specific tag rules at the same precedence, again for brevity.</p>

<dl> 
<dt><b>color.debug=green</b></dt> 

</dl>
<p>Colors all debug output, if enabled.</p>
 <h3>URGENCY</h3>
<p>The urgency calculation uses a polynomial with several terms, each of which has a configurable coefficient. Those coefficients are:</p>

<dl> 
<dt><b>urgency.blocking.coefficient=8.0</b></dt> 

</dl>
<p>Urgency coefficient for blocking tasks</p><p><b>urgency.blocked.coefficient=-5.0</b></p><p>Urgency coefficient for blocked tasks</p><p><b>urgency.due.coefficient=12.0</b></p><p>Urgency coefficient for due dates</p><p><b>urgency.waiting.coefficient=-3.0</b></p><p>Urgency coefficient for waiting status</p><p><b>urgency.active.coefficient=4.0</b></p><p>Urgency coefficient for active tasks</p><p><b>urgency.scheduled.coefficient=5.0</b></p><p>Urgency coefficient for scheduled tasks</p><p><b>urgency.project.coefficient=1.0</b></p><p>Urgency coefficient for projects</p><p><b>urgency.tags.coefficient=1.0</b></p><p>Urgency coefficient for tags</p><p><b>urgency.annotations.coefficient=1.0</b></p><p>Urgency coefficient for annotations</p><p><b>urgency.age.coefficient=2.0</b></p><p>Urgency coefficient for the age of tasks</p><p><b>urgency.age.max=365</b></p><p>Maximum age in days. After this number of days has elapsed, the urgency of a task won't increase any more because of aging.</p><p><b>urgency.user.tag.&lt;tag&gt;.coefficient=...</b></p><p>Specific tag coefficient.</p><p><b>urgency.user.tag.next.coefficient=15.0</b></p><p>Urgency coefficient for tag 'next'.</p><p><b>urgency.user.project.&lt;project&gt;.coefficient=...</b></p><p>Specific project coefficient.</p><p><b>urgency.user.keyword.&lt;keyword&gt;.coefficient=...</b></p><p>Specific description keyword coefficient.</p><p><b>urgency.uda.&lt;name&gt;.coefficient=...</b></p><p>Presence/absence of UDA data.</p><p><b>urgency.uda.&lt;name&gt;.&lt;value&gt;.coefficient=...</b></p><p>Specific value of UDA data.</p>
<p>The coefficients reflect the relative importance of the various terms in the urgency calculation. These are default values, and may be modified to suit your preferences, but it is important that you carefully consider any modifications.</p>
<p><b>urgency.inherit=0</b></p>
<p>Not actually a coefficient. When enabled, blocking tasks inherit the highest urgency value found in the tasks they block. This is done recursively. It is recommended to set urgency.blocking.coefficient and urgency.blocked.coefficient to 0.0 in order for this setting to be the most useful.</p>
 <h3>DEFAULTS</h3>
<dl> 
<dt><b>default.project=foo</b></dt> 
<dd>Provides a default project name for the <i>task add</i> command, if you don't specify one. The default is blank.  </dd> 
<dt><b>default.due=...</b></dt> 
<dd>Provides a default due date for the <i>task add</i> command, if you don't specify one. You can use a date, or a duration value which is assumed to be relative to 'now'. The default is blank.  </dd> 
<dt><b>default.scheduled=...</b></dt> 
<dd>Provides a default scheduled date for the <i>task add</i> command, if you don't specify one. You can use a date, or a duration value which is assumed to be relative to 'now'. The default is blank.  </dd> 
<dt><b>uda.&lt;name&gt;.default=...</b></dt> 
<dd>Provides default values for UDA fields when using the <i>task add</i> command, if you don't specify values. The default is blank.  </dd> 
<dt><b>default.command=next</b></dt> 
<dd>Provides a default command that is run every time Taskwarrior is invoked with no arguments. For example, if set to:  <pre>    default.command=project:foo list</pre>  </dd>
</dl>
<p>then Taskwarrior will run the &quot;project:foo list&quot; command if no command is specified. This means that by merely typing</p>

<pre>    $ task
    [task project:foo list]
    ID Project Pri Description
     1 foo     H   Design foo
     2 foo         Build foo</pre>
 <h3>REPORTS</h3>
<p>The reports can be customized by using the following configuration variables. The output columns, their labels and the sort order can be set using the corresponding variables for each report. Each report name is used as a &quot;command&quot; name. For example</p>

<dl> 
<dt><b>task overdue</b></dt> 
 
<dt><b>report.X.description</b></dt> 
<dd>The description for report X when running the &quot;task help&quot; command.  </dd> 
<dt><b>report.X.columns</b></dt> 
<dd>This is a comma-separated list of columns and formatting specifiers. See the command 'task columns' for a full list of options and examples.  </dd> 
<dt><b>report.X.context</b></dt> 
<dd>A boolean value representing whether the given report should respect (apply) the currently active context. See CONTEXT section for details about context. Defaults to 1.  </dd> 
<dt><b>report.X.labels</b></dt> 
<dd>The labels for each column that will be used when generating report X. The labels are a comma separated list.  </dd> 
<dt><b>report.X.sort</b></dt> 
<dd>The sort order of the tasks in the generated report X. The sort order is specified by using the column ids post-fixed by a &quot;+&quot; for ascending sort order or a &quot;-&quot; for descending sort order. The sort IDs are separated by commas. For example:  <pre>    report.list.sort=due+,priority-,start.active-,project+</pre> <p>Additionally, after the &quot;+&quot; or &quot;-&quot;, there can be a solidus &quot;/&quot; which indicates that there are breaks after the column values change. For example:</p>  <pre>    report.minimal.sort=project+/,description+</pre> <p>This sort order now specifies that there is a listing break between each project. A listing break is simply a blank line, which provides a visual grouping.</p> <p>A special sort value of &quot;none&quot; indicates that no sorting is required, and tasks will be presented in the order (if any) in which they are selected.</p> <p>A special sort value of &quot;random&quot; indicates that the tasks will be sorted in a random order. Each time a report with 'sort:random' is run, a new random order will be generated.</p>  </dd> 
<dt><b>report.X.filter</b></dt> 
<dd>This adds a filter to the report X so that only tasks matching the filter criteria are displayed in the generated report. <p>There is a special case for 'report.timesheet.filter', which may be specified even though the 'timesheet' report is not very customizable.</p>  </dd> 
<dt><b>report.X.dateformat</b></dt> 
<dd>This adds a dateformat to the report X that will be used by the &quot;due date&quot; column. If it is not set then dateformat.report and dateformat will be used in this order. See the <b>DATES</b> section for details on the sequence placeholders.  </dd> 
<dt><b>report.X.annotations</b></dt> 
<dd>This adds the possibility to control the output of annotations for a task in a report. Deprecated. Use the <b>description</b> column with a format (e.g., <b>description.count</b>) instead.  </dd> 
<dt>Taskwarrior comes with a number of predefined reports, which are:</dt> 
 
<dt><b>next</b></dt> 
<dd>Lists the most important tasks.  </dd> 
<dt><b>long</b></dt> 
<dd>Lists all pending tasks and all data, matching the specified criteria.  </dd> 
<dt><b>list</b></dt> 
<dd>Lists all tasks matching the specified criteria.  </dd> 
<dt><b>ls</b></dt> 
<dd>Short listing of all tasks matching the specified criteria.  </dd> 
<dt><b>minimal</b></dt> 
<dd>Minimal listing of all tasks matching the specified criteria.  </dd> 
<dt><b>newest</b></dt> 
<dd>Shows the newest tasks.  </dd> 
<dt><b>oldest</b></dt> 
<dd>Shows the oldest tasks.  </dd> 
<dt><b>overdue</b></dt> 
<dd>Lists overdue tasks matching the specified criteria.  </dd> 
<dt><b>active</b></dt> 
<dd>Lists active tasks matching the specified criteria.  </dd> 
<dt><b>completed</b></dt> 
<dd>Lists completed tasks matching the specified criteria.  </dd> 
<dt><b>recurring</b></dt> 
<dd>Lists recurring tasks matching the specified criteria.  </dd> 
<dt><b>waiting</b></dt> 
<dd>Lists all waiting tasks matching the specified criteria.  </dd> 
<dt><b>all</b></dt> 
<dd>Lists all tasks matching the specified criteria.  </dd> 
<dt><b>blocked</b></dt> 
<dd>Lists all tasks that have dependencies.  </dd>
</dl> <h3>USER DEFINED ATTRIBUTES</h3>
<p>User defined attributes (UDAs) are an extension mechanism that allows you to define new attributes for Taskwarrior to store and display. One such example is an 'estimate' attribute that could be used to store time estimates associated with a task. This 'estimate' attribute is not built in to Taskwarrior, but with a few simple configuration settings you can instruct Taskwarrior to store this item, and provide access to it for custom reports and filters.</p>
<p>This allows you to augment Taskwarrior to accommodate your workflow, or bend the rules and use Taskwarrior to store and synch data that is not necessarily task-related.</p>
<p>One important restriction is that because this is an open system that allows the definition of any new attribute, Taskwarrior cannot understand the meaning of that attribute. So while Taskwarrior will faithfully store, modify, report, sort and filter your UDA, it does not understand anything about it. For example if you define a UDA named 'estimate', Taskwarrior will not know that this value is weeks, hours, minutes, money, or some other resource count.</p>

<dl> 
<dt><b>uda.&lt;name&gt;.type=string|numeric|uuid|date|duration</b></dt> 

</dl>
<p>Defines a UDA called '&lt;name&gt;', of the specified type.</p>

<dl> 
<dt><b>uda.&lt;name&gt;.label=&lt;column heading&gt;</b></dt> 

</dl>
<p>Provides a default report label for the UDA called '&lt;name&gt;'.</p>

<dl> 
<dt><b>uda.&lt;name&gt;.values=A,B,C</b></dt> 

</dl>
<p>For type 'string' UDAs only, this provides a comma-separated list of acceptable values. In this example, the '&lt;name&gt;' UDA may only contain values 'A', 'B', or 'C', but may also contain no value.</p><p>Note that the order of the value is important, and denotes the sort order from highest ('A') to lowest ('C').</p>
<p>Note that a blank value is permitted.</p> 
<dl> 
<dt><b>uda.&lt;name&gt;.default=...</b></dt> 

</dl>
<p>Provides a default value for the UDA called '&lt;name&gt;'.</p>

<dl> 
<dt><b>Example 'estimate' UDA</b></dt> 
<dd>This example shows an 'estimate' UDA that stores specific values for the size of a task. Note the blank value after 'trivial'.  </dd>
</dl>
<p><b>uda.estimate.type=string</b>
<br/>
<b>uda.estimate.label=Size Estimate</b>
<br/>
<b>uda.estimate.values=huge,large,medium,small,trivial,</b></p>

<p>Note that the value are sorted</p><p> <br/> huge &gt; large &gt; medium &gt; small &gt; trivial &gt; ''</p>  <h3>CONTEXT</h3>
<p>Context setting is a mechanism which allows the user to set a permanent filter, thus avoiding the need to specify one filter repeatedly. More details on usage can be found in the <a href="/docs/linux/man/1-task/">task</a>(1) man page.</p>
<p>The current context is stored in the .taskrc file, along with definitions for all user provided contexts.</p>

<dl> 
<dt><b>context=&lt;name&gt;</b></dt> 

</dl>
<p>Stores the value of the currently active context.</p>

<dl> 
<dt><b>context.&lt;name&gt;.read=&lt;filter&gt;</b></dt> 

</dl><p><br/>
<b>context.&lt;name&gt;.write=&lt;modifications&gt;</b></p><p>Stores the definition of the read or write context with the name &lt;name&gt;. Read context is the default filter applied when the context is active. The write context are the default modifications applied to newly added tasks when the context is active.</p>

<dl> 
<dt><b>context.&lt;name&gt;.rc.&lt;key&gt;=&lt;value&gt;</b></dt> 

</dl>
<p>The rc type allows to override any configuration parameter for the current context, e.g. if the default command for the context home should be changed to home_report, the following statement could be added:</p><p>context.home.rc.default.command=home_report</p> 
 <h3>SYNC</h3>
<p>These configuration settings are used to connect and sync tasks with the task server.</p>
 <h2>CREDITS &amp; COPYRIGHTS</h2>
<p>Copyright (C) 2006 - 2021 T. Babej, P. Beckingham, F. Hernandez.</p>
<p>This man page was originally written by Federico Hernandez.</p>
<p>Taskwarrior is distributed under the MIT license. See https://www.opensource.org/licenses/mit-license.php for more information.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-task/">task</a>(1),</b> <b><a href="/docs/linux/man/5-task-color/">task-color</a>(5),</b> <b><a href="/docs/linux/man/5-task-sync/">task-sync</a>(5)</b></p>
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

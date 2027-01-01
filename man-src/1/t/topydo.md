---
title: "topydo(1)"
name: "topydo"
section: "1"
letter: "t"
url: "/docs/linux/man/1-topydo/"
description: "topydo – An advanced todo.txt terminal utility for managing tasks"
---

<p>topydo – An advanced todo.txt terminal utility for managing tasks</p> <h3>SYNOPSIS</h3>
<p>topydo [-ahv] [-c &lt;config&gt;] [-C &lt;colormode&gt;] [-d &lt;archive&gt;] [-t &lt;todo.txt&gt;] subcommand [help|args]</p>
<p>topydo [--info]</p> <h3>DESCRIPTION</h3>
<p>This is a command line tool for managing and displaying tasking information.</p>
<p>Tasks are stored in a plain text file using the todo.txt format. There are a number of tools, across operating systems, that support collaboratively managing a common tasking file.</p> <h3>OPTIONS</h3>
<dl> 
<dt><i>-info</i></dt> 
<dd>Print out current configuration information for topydo, including the path the executable and the tasking file.</dd> 
<dt><i>-a</i></dt> 
<dd>Do not archive todo items on completion.</dd> 
<dt><i>-c</i></dt> 
<dd>Specify an alternative configuration file.</dd> 
<dt><i>-C</i></dt> 
<dd>Specify color mode (0 = disable, 1 = enable 16 colors, 16 = enable 16 colors, 256 = enable 256 colors, auto (default))</dd> 
<dt><i>-d</i></dt> 
<dd>Specify an alternative archive file (done.txt)</dd> 
<dt><i>-h</i></dt> 
<dd>This help text</dd> 
<dt><i>-t</i></dt> 
<dd>Specify and alternative todo file</dd> 
<dt><i>-v</i></dt> 
<dd>Print the version and exit</dd>
</dl> <h3>BUILT-IN ACTIONS</h3>
<p>Run “topydo help &lt;subcommand&gt; for additional help.</p>
<dl> 
<dt>•</dt> 
<dd><i>add</i>|<i>a</i> “THING I NEED TO DO +project @context”</dd>
</dl> <p>Adds THING I NEED TO DO to your todo.txt file on its own line.</p>
<p>Project and context notation optional.</p>
<p>Quotes optional.</p> <dl> 
<dt>•</dt> 
<dd><i>append</i>|<i>app</i> ITEM# “TEXT TO APPEND”</dd>
</dl> <p>app ITEM# &quot;TEXT TO APPEND&quot;</p>
<p>Adds TEXT TO APPEND to the end of the task on line ITEM#.</p>
<p>Quotes optional.</p> <dl> 
<dt>•</dt> 
<dd><i>del</i>|<i>rm</i> ITEM# [TERM]</dd>
</dl> <p>Deletes the task on line ITEM# in todo.txt.</p>
<p>If TERM specified, deletes only TERM from the task.</p> <dl> 
<dt>•</dt> 
<dd><i>depri</i>|<i>dp</i> ITEM#[, ITEM#, ITEM#, ...]</dd>
</dl> <p>Deprioritizes (removes the priority) from the task(s)</p>
<p>on line ITEM# in todo.txt.</p> <dl> 
<dt>•</dt> 
<dd><i>do</i> ITEM#[, ITEM#, ITEM#, ...]</dd>
</dl> <p>Marks task(s) on line ITEM# as done in todo.txt.</p> <dl> 
<dt>•</dt> 
<dd><i>ls</i> [TERM...]</dd>
</dl> <p>Displays all tasks that contain TERM(s) sorted by priority with line numbers. Each task must match all TERM(s) (logical AND). Hides all tasks that contain TERM(s) preceded by a minus sign (i.e. -TERM). If no TERM specified, lists entire todo.txt.</p> <dl> 
<dt>•</dt> 
<dd><i>listcon</i>|<i>lscon</i> [TERM...]</dd>
</dl> <p>Lists all the task contexts that start with the @ sign in todo.txt. If TERM specified, considers only tasks that contain TERM(s).</p> <dl> 
<dt>•</dt> 
<dd><i>listprojexts</i>|<i>lsprj</i> [TERM...]</dd>
</dl> <p>Lists all the projects (terms that start with a + sign) in todo.txt. If TERM specified, considers only tasks that contain TERM(s).</p> <dl> 
<dt>•</dt> 
<dd><i>postpone</i> ITEM# Postpone the task.</dd> 
<dt>•</dt> 
<dd><i>pri</i> ITEM# PRIORITY</dd>
</dl> <p>Adds PRIORITY to task on line ITEM#. If the task is already prioritized, replaces current priority with new PRIORITY. PRIORITY must be a letter between A and Z.</p> <dl> 
<dt>•</dt> 
<dd><i>revert</i> ITEM#</dd>
</dl> <p>Revert a previous task.</p> <dl> 
<dt>•</dt> 
<dd><i>tag</i> NUMBER# TAG# [#VALUE]</dd>
</dl> <p>Adds the tag to the numbered task, with the value specified. If no value is given, the tag is removed. Use <i>-a</i> to supress changing the tag value if it exists. The option <i>-f</i> will remove user interaction from adding or removing tags. Use <i>-r</i> to indicate that the given value is a relative date - it will be converted to absolute.</p> <h3>TODO.TXT TASK FORMAT</h3>
<p>A todo.txt task is a single line of text, which may contain specially notated words to define metadata for the task. These tags are all optional.</p>
<dl> 
<dt>•</dt> 
<dd>(&lt;PRIORITY&gt;)</dd>
</dl> <p>A task <i>priority</i> can be defined by prepending a single letter in parenthesis, followed by a space. By convention, capital letters are used, with `A' denoting the highest priority.</p> <dl> 
<dt>•</dt> 
<dd>+&lt;PROJECT&gt;</dd>
</dl> <p>A word in the task beginning with “+” defines the <i>project</i> associated with the task. This provides a means to group tasks according to the tasks assocated with a particular effort.</p> <dl> 
<dt>•</dt> 
<dd>@&lt;CONTEXT&gt;</dd>
</dl> <p>A word in the task beginning with the “@” character defines the <i>context</i> associated with the task. Possible contexts are @phone, @email, or @home. This provides a means to group tasks according to the context of when they can be completed.</p> <dl> 
<dt>•</dt> 
<dd>due:&lt;yyyy-mm-dd&gt;</dd>
</dl> <p>Define the due date of the task.</p> <dl> 
<dt>•</dt> 
<dd>x &lt;TASK&gt;</dd>
</dl> <p>A task may be marked complete by prepending an “x” followed by a space. This is used by the utility to remove tasks from active task lists without affecting the line numbers of the remaining tasks.</p> <p>A task may also contain one or two bare dates that define the creation and completion date of the task. A completed task should have the completion date following the “x”.</p>
<p>The core todo.txt format is described in full at https://github.com/todotxt/todo.txt.</p>
<p>The format is extended by topydo with the following features:</p>
<dl> 
<dt>•</dt> 
<dd>rec:[+][n][d|w|m|y]</dd>
</dl> <p>Recur a task upon completion. The <i>+</i> indicates strict recurrance, which bases the new date on the <i>due</i> date. Otherwise, the closing date is used.</p> <dl> 
<dt>•</dt> 
<dd>t:&lt;yyy-mm-dd&gt;</dd>
</dl> <p>The threshold, or start date. Tasks with a threshold date in the future are generally not shown.</p> <h3>CONFIGURATION FILE</h3>
<p>Configuration files may be stored in the following locations:</p>
<dl> 
<dt>•</dt> 
<dd><i>/etc/topydo.conf</i></dd> 
<dt>•</dt> 
<dd><i>~/.config/topydo/config</i></dd> 
<dt>•</dt> 
<dd><i>~/.topydo</i></dd> 
<dt>•</dt> 
<dd><i>.topydo</i> (in the current working directory)</dd> 
<dt>•</dt> 
<dd><i>topydo.conf</i> (in the current working directoy)</dd> 
<dt>•</dt> 
<dd><i>topydo.ini</i> (in the current working directoy)</dd>
</dl>
<p>The files are read in that order, with variables in later files overriding earlier ones.</p>
<p>See the <i>Configuration</i> topic in <i>/usr/share/doc/topydo/docs/index.html</i> for detail on the configuration file format and variables.</p> <h3>SEE ALSO</h3>
<p>todo.txt(1), topydo.conf(5), vitodo(1), edittodo(1), listtodo(1), todo.txt-base(8)</p>
<p>The file <i>/usr/share/doc/topydo/docs/index.html</i> contains extensive information about <i>topydo</i>, including the configuration file format.</p>

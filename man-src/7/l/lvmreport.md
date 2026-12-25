---
title: "lvmreport(7)"
name: "lvmreport"
section: "7"
letter: "l"
url: "/docs/linux/man/7-lvmreport/"
description: "lvmreport – LVM reporting and related features"
---

<p>lvmreport – LVM reporting and related features</p> <h2>DESCRIPTION</h2>
<p>LVM uses single reporting infrastructure that sets standard on LVM command's output and it provides wide range of configuration settings and command line options to customize report and filter the report's output.</p> <h2>USAGE</h2> <h3>Categorization based on reporting facility</h3>
<p>Based on functionality, commands which make use of the reporting infrastructure are divided in two groups:</p>
<dl> 
<dt><b>Report-oriented commands</b></dt> 
<dd>These commands inform about current LVM state and their primary role is to display this information in compendious way. To make a distinction, we will name this report as <b>main report</b>. The set of report-only commands include: pvs, vgs, lvs, pvdisplay, vgdisplay, lvdisplay, lvm devtypes, lvm fullreport. For further information about main report, see <b>Main report specifics</b>.</dd> 
<dt><b>Processing-oriented commands</b></dt> 
<dd>These commands are responsible for changing LVM state and they do not contain any main report as identified for report-oriented commands, they only perform some kind of processing. The set of processing-oriented commands includes: pvcreate, vgcreate, lvcreate, pvchange, vgchange, lvchange, pvremove, vgremove, lvremove, pvresize, vgextend, vgreduce, lvextend, lvreduce, lvresize, lvrename, pvscan, vgscan, lvscan, pvmove, vgcfgbackup, vgck, vgconvert, vgexport, vgimport, vgmknodes.</dd>
</dl><p><br/>
If enabled, so called <b>log report</b> is either displayed solely (for processing-oriented commands) or in addition to main report (for report-oriented commands). The log report contains a log of operations, messages and per-object status with complete object identification collected during LVM command execution. See <b>Log report specifics</b> for more information about this report type.</p><h3>Terms</h3>
<p>When describing reporting functionality and features in this text, we will use terms <b>row</b> and <b>column</b>. By row we mean series of values reported for single entity (for example single PV, VG or LV). Each value from the row then belongs to a column of certain type. The columns have <b>column headings</b> which are short descriptions for the columns. The columns are referenced by <b>column names</b>. Please note that this text is also using term <b>field</b> interchangeably with the term <b>column</b>. Most of the time the term columns is abbreviated as <b>col</b> in configuration.</p> <h3>Common report configuration settings and command line options</h3>
<p>There are common configuration settings and command line options which apply to both <b>main report</b> and <b>log report</b>. Following lists contain all of them, separated into groups based on their use.</p> <h3>Common configuration settings</h3>
<dl> 
<dt>Changing report output format, composition and other output modifiers:</dt> 
<dd>- global/suffix <br/> - global/units <br/> - report/aligned <br/> - report/binary_values_as_numeric <br/> - report/columns_as_rows <br/> - report/compact_output <br/> - report/compact_output_cols <br/> - report/headings <br/> - report/list_item_separator <br/> - report/mark_hidden_devices <br/> - report/output_format <br/> - report/prefixes <br/> - report/quoted <br/> - report/separator <br/> - report/time_format <br/> - report/two_word_unknown_device</dd> 
<dt>Special settings</dt> 
<dd>- report/buffered</dd>
</dl>
<p>This document does not describe these settings in more detail - if you need detailed information, including values which are accepted for the settings, please run <b>lvmconfig --type default --withcomments &lt;setting&gt;</b>. There are more configuration settings in addition to the common set listed above, but they are specific to either <b>main report</b> or <b>log report</b>, see <b>main report specifics</b> and <b>log report specifics</b> for these settings. Besides configuring reports globally by using configuration settings, there are also command line options you can use to extend, override or further specify the report configuration.</p> <h3>Common command line options</h3>
<dl> 
<dt>Definition of the set of fields to use</dt> 

</dl> <dl> 
<dt><b>-o</b>|<b>--options</b> <b><i>FieldSet</i></b></dt> 
<dd>Field set to use. See <b>main report specifics</b> and <b>log report specifics</b> for information about field sets configured with global configuration settings that this option overrides.</dd> 
<dt><b>-o</b>|<b>--options</b> <b>+<i>FieldSet</i></b></dt> 
<dd>Fields to include to current field set. See <b>main report specifics</b> and <b>log report specifics</b> for information about field sets configured with global configuration settings that this option extends.</dd> 
<dt><b>-o</b>|<b>--options</b> <b>-<i>FieldSet</i></b></dt> 
<dd>Fields to exclude from current field set. See <b>main report specifics</b> and <b>log report specifics</b> for information about field sets configured with global configuration settings that this option reduces.</dd> 
<dt><b>-o</b>|<b>--options</b> <b>#</b><i>FieldSet</i></dt> 
<dd>Compaction of unused fields. Overrides report/compact_output_cols configuration setting.</dd>
</dl> <dl> 
<dt>Sorting</dt> 

</dl> <dl> 
<dt><b>-O</b>|<b>--sort</b> <b>+<i>FieldSet</i></b></dt> 
<dd>Fields to sort by in ascending order. See <b>main report specifics</b> and <b>log report specifics</b> for information about field sets configured with global configuration settings that this option overrides.</dd> 
<dt><b>-O</b>|<b>--sort</b> <b>-<i>FieldSet</i></b></dt> 
<dd>Fields to sort by in descending order. See <b>main report specifics</b> and <b>log report specifics</b> for information about fields sets configured with global configuration settings that this options overrides.</dd>
</dl> <dl> 
<dt>Selection</dt> 

</dl> <dl> 
<dt><b>-S</b>|<b>--select</b> <b><i>Selection</i></b></dt> 
<dd>Define selection criteria for report output. For <b>log report</b>, this also overrides log/command_log_selection configuration setting, see also <b>log report specifics</b>.</dd>
</dl> <dl> 
<dt>Changing output format and composition</dt> 

</dl> <dl> 
<dt><b>--reportformat</b></dt> 
<dd>Overrides report/output_format configuration setting.</dd> 
<dt><b>--aligned</b></dt> 
<dd>Overrides report/aligned configuration setting.</dd> 
<dt><b>--binary</b></dt> 
<dd>Overrides report/binary_values_as_numeric configuration setting. TP <b>--headings</b> Overrides report/headings configuration settings.</dd> 
<dt><b>--nameprefixes</b></dt> 
<dd>Overrides report/prefixes configuration setting.</dd> 
<dt><b>--noheadings</b></dt> 
<dd>Overrides report/headings configuration setting.</dd> 
<dt><b>--nosuffix</b></dt> 
<dd>Overrides global/suffix configuration setting.</dd> 
<dt><b>--rows</b></dt> 
<dd>Overrides report/columns_as_rows configuration setting.</dd> 
<dt><b>--separator</b></dt> 
<dd>Overrides report/separator configuration setting.</dd> 
<dt><b>--units</b></dt> 
<dd>Overrides global/units configuration setting.</dd> 
<dt><b>--unquoted</b></dt> 
<dd>Overrides report/quoted configuration setting.</dd>
</dl> <dl> 
<dt>Special options</dt> 

</dl> <dl> 
<dt><b>--configreport <i>ReportName</i></b></dt> 
<dd>This defines the <i>ReportName</i> for which any subsequent <b>-o</b>|<b>--columns</b>, <b>-O</b>|<b>--sort</b> or <b>-S</b>|<b>--select</b> applies to. See also <b>Main report specifics</b> and <b>Log report specifics</b> for possible <i>ReportName</i> values.</dd> 
<dt><b>--logonly</b></dt> 
<dd>When an LVM command contains both <b>main report</b> and <b>log report</b>, this option suppresses the <b>main report</b> output and it causes the <b>log report</b> output to be displayed only.</dd> 
<dt><b>--unbuffered</b></dt> 
<dd>Overrides report/buffered configuration setting.</dd>
</dl> <p>The <i>FieldSet</i> mentioned in the lists above is a set of field names where each field name is delimited by &quot;<b>,</b>&quot; character. Field set definition, sorting and selection may be repeated on command line (<b>-o</b><b>+</b>/<b>-o</b><b>-</b> includes/excludes fields to/from current list, for all the other repeatable options, the last value typed for the option on the command line is used). The <b>Selection</b> is a string with <b>selection criteria</b>, see also <b>Selection</b> paragraph below for more information about constructing these criteria.</p> <h3>Main report specifics</h3>
<p>The <b>main report</b> currently encompasses these distinct subtypes, referenced by their name - <i>ReportName</i> as listed below. The command in parenthesis is representative command that uses the main report subtype by default. Each subtype has its own configuration setting for global field set definition as well as sort field definition (listed below each individual <i>ReportName</i>):</p> <dl> 
<dt><b>pv</b></dt> 
<dd>representing report about Physical Volumes (pvs)</dd>
</dl>
<p>- report/pvs_cols
<br/>
- report/pvs_sort
</p>
<dl> 
<dt><b>pvseg</b></dt> 
<dd>representing report about Physical Volume Segments (pvs --segments)</dd>
</dl>
<p>- report/pvseg_cols
<br/>
- report/pvseg_sort
</p>
<dl> 
<dt><b>vg</b></dt> 
<dd>representing report about Volume Groups (vgs)</dd>
</dl>
<p>- report/vgs_cols
<br/>
- report/vgs_sort</p>
<dl> 
<dt><b>lv</b></dt> 
<dd>representing report about Logical Volumes (lvs)</dd>
</dl>
<p>- report/lvs_cols
<br/>
- report/lvs_sort</p>
<dl> 
<dt><b>seg</b></dt> 
<dd>representing report about Logical Volume Segments (lvs --segments)</dd>
</dl>
<p>- report/segs_cols
<br/>
- report/segs_sort</p>
<dl> 
<dt><b>full</b></dt> 
<dd>representing report combining all of the above as a whole (lvm fullreport)</dd>
</dl>
<p>- report/pvs_cols_full
<br/>
- report/pvs_sort_full
<br/>
- report/pvsegs_cols_full
<br/>
- report/pvseg_sort_full
<br/>
- report/vgs_cols_full
<br/>
- report/vgs_sort_full
<br/>
- report/lvs_cols_full
<br/>
- report/lvs_sort_full
<br/>
- report/segs_cols_full
<br/>
- report/segs_sort_full</p>
<dl> 
<dt><b>devtype</b></dt> 
<dd>representing report about device types (lvm devtypes)</dd>
</dl>
<p>- report/devtypes_cols
<br/>
- report/devtypes_sort</p> <p>Use <b>pvs, vgs, lvs -o help</b> or <b>lvm devtypes -o help</b> to get complete list of fields that you can use for main report. The list of fields in the help output is separated in groups based on which report type they belong to. Note that LVM can change final report type used if fields from different groups are combined together. Some of these combinations are not allowed in which case LVM will issue an error.</p>
<p>For all main report subtypes except <b>full</b>, it's not necessary to use <b>--configreport</b> <i>ReportName</i> to denote which report any subsequent <b>-o</b>, <b>-O</b> or <b>-S</b> option applies to as they always apply to the single main report type. Currently, <b>lvm fullreport</b> is the only command that includes more than one <b>main report</b> subtype. Therefore, the <b>--configreport</b> is particularly suitable for the full report if you need to configure each of its subreports in a different way.</p> <h3>Log report specifics</h3>
<p>You can enable log report with <b>log/report_command_log</b> configuration setting - this functionality is disabled by default. The <b>log report</b> contains a log collected during LVM command execution and then the log is displayed just like any other report known from main report. There is only one log report subtype as shown below together with related configuration settings for fields, sorting and selection:</p> <dl> 
<dt><b>log</b></dt> 
<dd>representing log report <br/> - log/command_log_cols <br/> - log/command_log_sort <br/> - log/command_log_selection</dd>
</dl> <p>You always need to use <b>--configreport log</b> together with <b>-o</b>|<b>--options</b>, <b>-O</b>|<b>--sort</b> or <b>-S</b>|<b>--selection</b> to override configuration settings directly on command line for <b>log report</b>. When compared to <b>main report</b>, in addition to usual configuration settings for report fields and sorting, the <b>log report</b> has also configuration option for selection - <b>report/command_log_selection</b>. This configuration setting is provided for convenience so it's not necessary to use <b>-S</b>|<b>--select</b> on command line each time an LVM command is executed and we need the same selection criteria to be applied for <b>log report</b>. Default selection criteria used for <b>log report</b> are <b>log/command_log_selection=&quot;!(log_type=status &amp;&amp; message=success)&quot;</b>. This means that, by default, <b>log report</b> doesn't display status messages about successful operation and it displays only rows with error, warning, print-type messages and messages about failure states. To see unfiltered command log, use <b>&quot;all&quot;</b> value for the selection. For more information, see <b>log report content</b> below.</p>
<p><b>Log report coverage</b> <br/> Currently, when running LVM commands directly (not in LVM shell), the log report covers command's <b>processing stage</b> which is the moment when LVM entities are iterated and processed one by one. It does not cover any command initialization nor command finalization stage. If there is any message issued out of log report's coverage range, such message goes directly to output, bypassing the <b>log report</b>. By default, that is <b>standard error output</b> for error and warning messages and <b>standard output</b> for common print-like messages.</p>
<p>When running LVM commands in <b>LVM shell</b>, the log report covers the whole LVM command's execution, including command's <b>processing</b> as well as <b>initialization</b> and <b>finalization stage</b>. So from this point of view, the log report coverage is complete for executed LVM commands. Note that there are still a few moments when LVM shell needs to initialize itself before it even enters the main loop in which it executes LVM commands. Also, there is a moment when <b>LVM shell</b> needs to prepare <b>log report</b> properly for next command executed in the shell and then, after the command's run, the shell needs to display the log report for that recently executed command. If there is a failure or any other message issued during this time, the LVM will bypass <b>log report</b> and display messages on output directly.</p>
<p>For these reasons and for completeness, it's not possible to rely fully on <b>log report</b> as the only indicator of LVM command's status and the only place where all messages issued during LVM command execution are collected. You always need to check whether the command has not failed out of log report's range by checking the non-report output too.</p>
<p>To help with this, LVM can separate output which you can then redirect to any <b>custom file descriptor</b> that you prepare before running an LVM command or LVM shell and then you make LVM to use these file descriptors for different kinds of output by defining environment variables with file descriptor numbers. See also <b>LVM_OUT_FD</b>, <b>LVM_ERR_FD</b> and <b>LVM_REPORT_FD</b> environment variable description in <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8) man page.</p>
<p>Also note that, by default, reports use the same file descriptor as common print-like messages, which is <b>standard output</b>. If you plan to use <b>log report</b> in your scripts or any external tool, you should use <b>LVM_OUT_FD</b>, <b>LVM_ERR_FD</b> and <b>LVM_REPORT_FD</b> to separate all output types to different file descriptors. For example, with bash, that would be:</p>

<p>LVM_OUT_FD=3 LVM_ERR_FD=4 LVM_REPORT_FD=5 &lt;lvm command&gt; 3&gt;out_file 4&gt;err_file 5&gt;report_file</p>
<p>Where the &lt;lvm_command&gt; is either direct LVM command or LVM shell. You can collect all three types of output in particular files then.</p>
<p><b>Log report content</b></p>
<p>Each item in the log report consists of these set of fields providing various information:</p>
<dl> 
<dt>Basic information (mandatory):</dt> 

</dl> <dl> 
<dt><i>log_seq_num</i></dt> 
<dd>Item sequence number. The sequence number is unique for each log item and it increases in the order of the log items as they appeared during LVM command execution.</dd> 
<dt><i>log_type</i></dt> 
<dd>Type of log for the item. Currently, these types are used:</dd>
</dl> <dl> 
<dt><b>status</b></dt> 
<dd>for any status information that is logged</dd> 
<dt><b>print</b></dt> 
<dd>for any common message printed while the log is collected</dd> 
<dt><b>error</b></dt> 
<dd>for any error message printed while the log is collected</dd> 
<dt><b>warn</b></dt> 
<dd>for any warning message printed while the log is collected</dd>
</dl> <dl> 
<dt><i>log_context</i></dt> 
<dd>Context of the log for the item. Currently, two contexts are identified:</dd>
</dl> <dl> 
<dt><b>shell</b></dt> 
<dd>for the log collected in the outermost code before and after executing concrete LVM commands</dd> 
<dt><b>processing</b></dt> 
<dd>for the log collected while processing LVM entities during LVM command execution</dd>
</dl> <dl> 
<dt>Message (mandatory):</dt> 

</dl> <dl> 
<dt><i>log_message</i></dt> 
<dd>Any message associated with current item. For <b>status</b> log type, the message contains either <b>success</b> or <b>failure</b> denoting current state. For <b>print</b>, <b>error</b> and <b>warn</b> log types, the message contains the exact message of that type that got issued.</dd>
</dl> <dl> 
<dt>Object information (used only if applicable):</dt> 

</dl> <dl> 
<dt><i>log_object_type field</i></dt> 
<dd>Type of the object processed. Currently, these object types are recognized:</dd>
</dl> <dl> 
<dt><b>cmd</b></dt> 
<dd>for command as a whole</dd> 
<dt><b>orphan</b></dt> 
<dd>for processing group of PVs not in any VG yet</dd> 
<dt><b>pv</b></dt> 
<dd>for PV processing</dd> 
<dt><b>label</b></dt> 
<dd>for direct PV label processing (without VG metadata)</dd> 
<dt><b>vg</b></dt> 
<dd>for VG processing</dd> 
<dt><b>lv</b></dt> 
<dd>for LV processing</dd>
</dl> <dl> 
<dt><i>log_object_name</i></dt> 
<dd>Name of the object processed.</dd> 
<dt><i>log_object_id</i></dt> 
<dd>ID of the object processed.</dd> 
<dt><i>log_object_group</i></dt> 
<dd>A group where the processed object belongs to.</dd> 
<dt><i>log_object_group_id</i></dt> 
<dd>An ID of a group where the processed object belongs to.</dd>
</dl> <dl> 
<dt>Numeric status (used only if applicable):</dt> 

</dl> <dl> 
<dt><i>log_errno</i></dt> 
<dd>Error number associated with current item.</dd> 
<dt><i>log_ret_code</i></dt> 
<dd>Return code associated with current item.</dd>
</dl> <p>You can also run <b>lvm --configreport log -o help</b> to display complete list of fields that you may use for the <b>log report</b>.</p> <h3>Selection</h3>
<p>Selection is used for a report to display only rows that match <b>selection criteria</b>. All rows are displayed with the additional <b>selected</b> field (<b>-o selected</b>) displaying 1 if the row matches the <i>Selection</i> and 0 otherwise. The <b>selection criteria</b> are a set of <b>statements</b> combined by <b>logical and grouping operators</b>. The <b>statement</b> consists of a <b>field</b> name for which a set of valid <b>values</b> is defined using <b>comparison operators</b>. For complete list of fields names that you can use in selection, see the output of <b>lvm -S help</b>. The help output also contains type of values that each field displays enclosed in brackets.</p>
<p><b>List of operators recognized in selection criteria</b></p>
 <dl> 
<dt>Comparison operators (<i>cmp_op</i>)</dt> 

</dl> <dl> 
<dt><b>=~</b></dt> 
<dd>matching regular expression.</dd> 
<dt><b>!~</b></dt> 
<dd>not matching regular expression.</dd> 
<dt><b>=</b></dt> 
<dd>equal to.</dd> 
<dt><b>!=</b></dt> 
<dd>not equal to.</dd> 
<dt><b>&gt;=</b></dt> 
<dd>greater than or equal to.</dd> 
<dt><b>&gt;</b></dt> 
<dd>greater than</dd> 
<dt><b>&lt;=</b></dt> 
<dd>less than or equal to.</dd> 
<dt><b>&lt;</b></dt> 
<dd>less than.</dd>
</dl> <dl> 
<dt>Binary logical operators (<i>cmp_log</i>)</dt> 

</dl> <dl> 
<dt><b>&amp;&amp;</b></dt> 
<dd>all fields must match</dd> 
<dt><b>,</b></dt> 
<dd>all fields must match</dd> 
<dt><b>||</b></dt> 
<dd>at least one field must match</dd> 
<dt><b>#</b></dt> 
<dd>at least one field must match</dd>
</dl> <dl> 
<dt>Unary logical operators</dt> 

</dl> <dl> 
<dt><b>!</b></dt> 
<dd>logical negation</dd>
</dl> <dl> 
<dt>Grouping operators</dt> 

</dl> <dl> 
<dt><b>(</b></dt> 
<dd>left parenthesis</dd> 
<dt><b>)</b></dt> 
<dd>right parenthesis</dd> 
<dt><b>[</b></dt> 
<dd>list start</dd> 
<dt><b>]</b></dt> 
<dd>list end</dd> 
<dt><b>{</b></dt> 
<dd>list subset start</dd> 
<dt><b>}</b></dt> 
<dd>list subset end</dd>
</dl> <p><b>Field types and selection operands</b></p>
<p>Field type restricts the set of operators and values that you may use with the field when defining selection criteria. You can see field type for each field if you run <b>lvm -S help</b> where you can find the type name enclosed in square brackets. Currently, LVM recognizes these field types in reports:</p> <dl> 
<dt><b>string</b></dt> 
<dd>for set of characters (for each string field type, you can use either string or regular expression - regex for the value used in selection criteria)</dd> 
<dt><b>string list</b></dt> 
<dd>for set of strings</dd> 
<dt><b>number</b></dt> 
<dd>for integer value</dd> 
<dt><b>size</b></dt> 
<dd>for integer or floating point number with size unit suffix (see also <b><a href="/docs/linux/man/8-lvcreate/">lvcreate</a></b>(8) man page and description for &quot;-L|--size&quot; option for the list of recognized suffixes)</dd> 
<dt><b>percent<b> for floating point number with or without % suffix</b></b></dt> 
<dd>(e.g. 50 or 50%)</dd> 
<dt><b>time</b></dt> 
<dd>for time values</dd>
</dl> <p>When using <b>string list</b> in selection criteria, there are several ways how LVM can match string list fields from report, depending on what list grouping operator is used and what item separator is used within that set of items. Also, note that order of items does not matter here.</p>
<dl> 
<dt>•</dt> 
<dd><b>matching the set strictly</b> where all items must match - use [ ], e.g. [&quot;a&quot;,&quot;b&quot;,&quot;c&quot;]</dd> 
<dt>•</dt> 
<dd><b>matching a subset of the set</b> - use { } with &quot;,&quot; or &quot;&amp;&amp;&quot; as item delimiter, e.g. {&quot;a&quot;,&quot;b&quot;,&quot;c&quot;}</dd> 
<dt>•</dt> 
<dd><b>matching an intersection with the set</b> - use { } with &quot;#&quot; or &quot;||&quot; as item delimiter, e.g. {&quot;a&quot; || &quot;b&quot; || &quot;c&quot;}</dd>
</dl>
<p>When using <b>time</b> in your selection criteria, LVM can recognize various time formats using standard, absolute or freeform expressions. For examples demonstrating time expressions in selection criteria, see <b>EXAMPLES</b> section.</p>
<dl> 
<dt>•</dt> 
<dd><b>Standard time format</b></dd>
</dl> <dl> 
<dt>-</dt> 
<dd>date</dd>
</dl> <p>YYYY-MM-DD
<br/>
YYYY-MM, auto DD=1
<br/>
YYYY, auto MM=01 and DD=01</p> <dl> 
<dt>-</dt> 
<dd>time</dd>
</dl> <p>hh:mm:ss
<br/>
hh:mm, auto ss=0
<br/>
hh, auto mm=0, auto ss=0</p> <dl> 
<dt>-</dt> 
<dd>timezone</dd>
</dl> <p>+hh:mm or -hh:mm
<br/>
+hh or -hh</p> <p>The full date/time specification is YYYY-MM-DD hh:mm:ss. Users are able to leave date/time parts from right to left. Whenever these parts are left out, a range is assumed automatically with second granularity. For example:</p>

<pre>&quot;2015-07-07 9:51&quot; means range of &quot;2015-07-07 9:51:00&quot; - &quot;2015-07-07 9:51:59&quot;
&quot;2015-07&quot; means range of &quot;2015-07-01 0:00:00&quot; - &quot;2015-07-31 23:59:59&quot;
&quot;2015&quot; means range of &quot;2015-01-01 0:00:00&quot; - &quot;2015-12-31 23:59:59&quot;</pre> <dl> 
<dt>•</dt> 
<dd><b>Absolute time format</b> <br/> Absolute time is defined as number of seconds since the Epoch (1970:01:01 00:00 +00:00).</dd>
</dl> <dl> 
<dt>-</dt> 
<dd>@seconds</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>Freeform time format</b></dd>
</dl> <ul> <li>weekday names (&quot;Sunday&quot; - &quot;Saturday&quot; or abbreviated as &quot;Sun&quot; - &quot;Sat&quot;)</li> <li>labels for points in time (&quot;noon&quot;, &quot;midnight&quot;)</li> <li>labels for a day relative to current day (&quot;today&quot;, &quot;yesterday&quot;)</li> <li>points back in time with relative offset from today (N is a number)</li>
</ul> <dl> 
 
<dd>&quot;N&quot; &quot;seconds&quot; / &quot;minutes&quot; / &quot;hours&quot; / &quot;days&quot; / &quot;weeks&quot; / &quot;years&quot; &quot;ago&quot;</dd> 
 
<dd>&quot;N&quot; &quot;secs&quot; / &quot;mins&quot; / &quot;hrs&quot; ... &quot;ago&quot;</dd> 
 
<dd>&quot;N&quot; &quot;s&quot; / &quot;m&quot; / &quot;h&quot; ... &quot;ago&quot;</dd>
</dl> <ul> <li>time specification either in hh:mm:ss format or with AM/PM suffixes</li> <li>month names (&quot;January&quot; - &quot;December&quot; or abbreviated as &quot;Jan&quot; - &quot;Dec&quot;)</li>
</ul> <p><b>Informal grammar specification</b></p>
<ul> <li><b>STATEMENT = column <i>cmp_op</i> VALUE |</b> <b>STATEMENT <i>log_op</i> STATEMENT |</b> <b>(STATEMENT) | !(STATEMENT)</b></li> <li><b>VALUE = [VALUE <i>log_op</i> VALUE]</b> <br/> For list-based types: string list. Matches strictly. The log_op must always be of one type within the whole list value.</li> <li><b>VALUE = {VALUE <i>log_op</i> VALUE}</b> <br/> For list-based types: string list. Matches a subset. The log_op must always be of one type within the whole list value.</li> <li><b>VALUE</b> = <b>value</b> <br/> For scalar types: number, size, percent, string (or string regex).</li>
</ul> <h2>EXAMPLES</h2> <h3>Basic usage</h3>
<p>We start our examples with default configuration - <b><a href="/docs/linux/man/8-lvmconfig/">lvmconfig</a></b>(8) is helpful command to display configuration settings which are currently used, including all configuration related to reporting. We will use it throughout examples below to display current configuration.</p>

<pre># lvmconfig --type full global/units global/suffix \
   report/output_format  report/compact_output \
   report/compact_output_cols report/aligned \
   report/headings report/separator \
   report/list_item_separator report/prefixes \
   report/quoted report/columns_as_rows \
   report/binary_values_as_numeric report/time_format \
   report/mark_hidden_devices report/two_word_unknown_device \
   report/buffered
units=&quot;h&quot;
suffix=1
output_format=&quot;basic&quot;
compact_output=0
compact_output_cols=&quot;&quot;
aligned=1
headings=1
separator=&quot; &quot;
list_item_separator=&quot;,&quot;
prefixes=0
quoted=1
columns_as_rows=0
binary_values_as_numeric=0
time_format=&quot;%Y-%m-%d %T %z&quot;
mark_hidden_devices=1
two_word_unknown_device=0
buffered=1</pre>
<p>Also, we start with simple LVM layout with two PVs (/dev/sda, /dev/sdb), VG (vg) and two LVs (lvol0 and lvol1) in the VG. We display all possible reports as single commands here, see also <b><a href="/docs/linux/man/8-pvs/">pvs</a></b>(8), <b><a href="/docs/linux/man/8-vgs/">vgs</a></b>(8), <b><a href="/docs/linux/man/8-lvs/">lvs</a></b>(8) man pages for more information. The field set for each report type is configured with configuration settings as we already mentioned in <b>main report specifics</b> section in this man page.</p>

<pre># lvmconfig --type full report/pvs_cols report/pvs_sort \
   report/pvsegs_cols report/pvsegs_sort report/vgs_cols \
   report/vgs_sort report/lvs_cols report/lvs_sort \
   report/segs_cols report/segs_sort
pvs_cols=&quot;pv_name,vg_name,pv_fmt,pv_attr,pv_size,pv_free&quot;
pvs_sort=&quot;pv_name&quot;
pvsegs_cols=&quot;pv_name,vg_name,pv_fmt,pv_attr,pv_size,pv_free,
             pvseg_start,pvseg_size&quot;
pvsegs_sort=&quot;pv_name,pvseg_start&quot;
vgs_cols=&quot;vg_name,pv_count,lv_count,snap_count,vg_attr,vg_size,vg_free&quot;
vgs_sort=&quot;vg_name&quot;
lvs_cols=&quot;lv_name,vg_name,lv_attr,lv_size,pool_lv,origin,move_pv,
          mirror_log,copy_percent,convert_lv&quot;
lvs_sort=&quot;vg_name,lv_name&quot;
segs_cols=&quot;lv_name,vg_name,lv_attr,stripes,segtype,seg_size&quot;
segs_sort=&quot;vg_name,lv_name,seg_start&quot;</pre>

<pre># pvs
  PV         VG Fmt  Attr PSize   PFree
  /dev/sda   vg lvm2 a--  100.00m 88.00m
  /dev/sdb   vg lvm2 a--  100.00m 92.00m</pre>
<pre># pvs --segments
  PV         VG Fmt  Attr PSize   PFree  Start SSize
  /dev/sda   vg lvm2 a--  100.00m 88.00m     0     1
  /dev/sda   vg lvm2 a--  100.00m 88.00m     1     1
  /dev/sda   vg lvm2 a--  100.00m 88.00m     2     1
  /dev/sda   vg lvm2 a--  100.00m 88.00m     3    22
  /dev/sdb   vg lvm2 a--  100.00m 92.00m     0     1
  /dev/sdb   vg lvm2 a--  100.00m 92.00m     1     1
  /dev/sdb   vg lvm2 a--  100.00m 92.00m     2    23</pre>
<pre># vgs
  VG #PV #LV #SN Attr   VSize   VFree
  vg   2   2   0 wz--n- 200.00m 180.00m</pre>
<pre># lvs
  LV    VG Attr       LSize Pool Origin Move Log Cpy%Sync Convert
  lvol0 vg -wi-a----- 4.00m
  lvol1 vg rwi-a-r--- 4.00m                      100.00</pre>
<pre># lvs --segments
  LV    VG Attr       #Str Type   SSize
  lvol0 vg -wi-a-----    1 linear 4.00m
  lvol1 vg rwi-a-r---    2 raid1  4.00m</pre>
<p>We will use <b>report/lvs_cols</b> and <b>report/lvs_sort</b> configuration settings to define our own list of fields to use and to sort by that is different from defaults. You can do this for other reports in same manner with <b>report/{pvs,pvseg,vgs,seg}_{cols,sort}</b> configuration settings. Also note that in the example below, we don't display the &quot;lv_time&quot; field even though we're using it for sorting - this is allowed.</p>

<pre># lvmconfig --type full report/lvs_cols report/lvs_sort
lvs_cols=&quot;lv_name,lv_size,origin,pool_lv,copy_percent&quot;
lvs_sort=&quot;-lv_time&quot;</pre>
<pre># lvs
  LV    LSize Origin Pool Cpy%Sync
  lvol1 4.00m             100.00
  lvol0 4.00m</pre>
<p>You can use <b>-o</b>|<b>--options</b> command line option to override current configuration directly on command line.</p>

<pre># lvs -o lv_name,lv_size
  LV    LSize
  lvol1 4.00m
  lvol0 4.00m</pre>
<pre># lvs -o+lv_layout
  LV    LSize Origin Pool Cpy%Sync Layout
  lvol1 4.00m             100.00   raid,raid1
  lvol0 4.00m                      linear</pre>
<pre># lvs -o-origin
  LV    LSize Pool Cpy%Sync
  lvol1 4.00m      100.00
  lvol0 4.00m</pre>
<pre># lvs -o lv_name,lv_size,origin -o+lv_layout -o-origin -O lv_name
  LV    LSize Layout
  lvol0 4.00m linear
  lvol1 4.00m raid,raid1</pre>
<p>You can obtain the same information with single command where all the information about PVs, PV segments, LVs and LV segments are obtained per VG under a single VG lock for consistency, see also <b>lvm fullreport</b>(8) man page for more information. The fullreport has its own configuration settings to define field sets to use, similar to individual reports as displayed above, but configuration settings have &quot;_full&quot; suffix now. This way, it's possible to configure different sets of fields to display and to sort by for individual reports as well as the full report.</p>

<pre># lvmconfig --type full report/pvs_cols_full \
   report/pvs_sort_full report/pvsegs_cols_full \
   report/pvsegs_sort_full report/vgs_cols_full \
   report/vgs_sort_full report/lvs_cols_full \
   report/lvs_sort_full report/segs_cols_full \
   report/segs_sort_full
pvs_cols_full=&quot;pv_name,vg_name&quot;
pvs_sort_full=&quot;pv_name&quot;
pvsegs_cols_full=&quot;pv_name,pvseg_start,pvseg_size&quot;
pvsegs_sort_full=&quot;pv_uuid,pvseg_start&quot;
vgs_cols_full=&quot;vg_name&quot;
vgs_sort_full=&quot;vg_name&quot;
lvs_cols_full=&quot;lv_name,vg_name&quot;
lvs_sort_full=&quot;vg_name,lv_name&quot;
segs_cols_full=&quot;lv_name,seg_start,seg_size&quot;
segs_sort_full=&quot;lv_uuid,seg_start&quot;</pre>

<pre># lvm fullreport
  VG
  vg
  PV         VG
  /dev/sda   vg
  /dev/sdb   vg
  LV    VG
  lvol0 vg
  lvol1 vg
  PV         Start SSize
  /dev/sda       0     1
  /dev/sda       1     1
  /dev/sda       2     1
  /dev/sda       3    22
  /dev/sdb       0     1
  /dev/sdb       1     1
  /dev/sdb       2    23
  LV    Start SSize
  lvol0    0  4.00m
  lvol1    0  4.00m</pre> <h3>Automatic output compaction</h3>
<p>If you look at the lvs output above, you can see that the report also contains fields for which there is no information to display (e.g. the columns under &quot;Origin&quot; and &quot;Pool&quot; heading - the &quot;origin&quot; and &quot;pool_lv&quot; fields). LVM can automatically compact report output so such fields are not included in final output. To enable this feature and to compact all fields, use <b>report/compact_output=1</b> in your configuration.</p>

<pre># lvmconfig --type full report/compact_output
compact_output=1</pre>
<pre># lvs
  LV    LSize Cpy%Sync
  lvol1 4.00m 100.00
  lvol0 4.00m</pre>
<pre># lvs vg/lvol0
  LV    LSize
  lvol0 4.00m</pre>
<p>Alternatively, you can define which fields should be compacted by configuring <b>report/compact_output_cols</b> configuration setting (or <b>-o</b>|<b>--options</b> <b>#</b> command line option).</p>

<pre># lvmconfig --type full report/compact_output report/compact_output_cols
compact_output=0
compact_output_cols=&quot;origin&quot;</pre>
<pre># lvs
  LV    LSize Pool Cpy%Sync
  lvol1 4.00m      100.00
  lvol0 4.00m</pre>
<pre># lvs vg/lvol0
  LV    LSize Pool
  lvol0 4.00m</pre>
<pre># lvs -o#pool_lv
  LV    LSize Origin Cpy%Sync
  lvol1 4.00m        100.00
  lvol0 4.00m</pre>
<p>We will use <b>report/compact_output=1</b> for subsequent examples.</p> <h3>Further formatting options</h3>
<p>By default, LVM displays sizes in reports in human-readable form which means that the most suitable unit is used so it's easy to read. You can use <b>report/units</b> configuration setting (or <b>--units</b> option directly on command line) and <b>report/suffix</b> configuration setting (or <b>--nosuffix</b> command line option) to change this.</p>

<pre># lvs --units b --nosuffix
  LV    LSize   Cpy%Sync
  lvol1 4194304 100.00
  lvol0 4194304</pre>
<p>If you want to configure whether report headings are displayed or not, use <b>report/headings</b> configuration settings (or <b>--noheadings</b> command line option).</p>

<pre># lvs --noheadings
  lvol1 4.00m 100.00
  lvol0 4.00m</pre>
<p>In some cases, it may be useful to display report content as key=value pairs where key here is actually the field name. Use <b>report/prefixes</b> configuration setting (or <b>--nameprefixes</b> command line option) to switch between standard output and the key=value output. The key=value pair is the output that is suitable for use in scripts and for other tools to parse easily. Usually, you also don't want to display headings with the output that has these key=value pairs.</p>

<pre># lvs --noheadings --nameprefixes
  LVM2_LV_NAME='lvol1' LVM2_LV_SIZE='4.00m' LVM2_COPY_PERCENT='100.00'
  LVM2_LV_NAME='lvol0' LVM2_LV_SIZE='4.00m' LVM2_COPY_PERCENT=''</pre>
<p>To define whether quotation marks in key=value pairs should be used or not, use <b>report/quoted</b> configuration setting (or <b>--unquoted</b> command line option).</p>

<pre># lvs --noheadings --nameprefixes --unquoted
  LVM2_LV_NAME=lvol1 LVM2_LV_SIZE=4.00m LVM2_COPY_PERCENT=100.00
  LVM2_LV_NAME=lvol0 LVM2_LV_SIZE=4.00m LVM2_COPY_PERCENT=</pre>
<p>For easier parsing, you can even transpose the report so each column now becomes a row in the output. This is done with <b>report/output_as_rows</b> configuration setting (or <b>--rows</b> command line option).</p>

<pre># lvs --noheadings --nameprefixes --unquoted --rows
  LVM2_LV_NAME=lvol1 LVM2_LV_NAME=lvol0
  LVM2_LV_SIZE=4.00m LVM2_LV_SIZE=4.00m
  LVM2_COPY_PERCENT=100.00 LVM2_COPY_PERCENT=</pre>
<p>Use <b>report/separator</b> configuration setting (or <b>--separator</b> command line option) to define your own field separator to use.</p>

<pre># lvs --noheadings --nameprefixes --unquoted --separator &quot; | &quot;
  LVM2_LV_NAME=lvol1 | LVM2_LV_SIZE=4.00m | LVM2_COPY_PERCENT=100.00
  LVM2_LV_NAME=lvol0 | LVM2_LV_SIZE=4.00m | LVM2_COPY_PERCENT=</pre>
<p>If you are using your own separator, the columns in the output are not aligned by default. Use <b>report/aligned</b> configuration setting (or <b>--aligned</b> command line option) for LVM to add extra spaces in report to align the output properly.</p>

<pre># lvs --separator &quot; | &quot;
  LV | LSize | Cpy%Sync
  lvol1 | 4.00m | 100.00
  lvol0 | 4.00m |</pre>
<pre># lvs --separator &quot; | &quot; --aligned
  LV    | LSize | Cpy%Sync
  lvol1 | 4.00m | 100.00
  lvol0 | 4.00m |</pre>
<p>Let's display one more field in addition (&quot;lv_tags&quot; in this example) for the lvs report output.</p>

<pre># lvs -o+lv_tags
  LV    LSize Cpy%Sync LV Tags
  lvol1 4.00m 100.00
  lvol0 4.00m          tagA,tagB</pre>
<p>The &quot;LV Tags&quot; column in the example above displays two list values, separated by &quot;,&quot; character for LV lvol0. If you need different list item separator, use <b>report/list_item_separator</b> configuration setting its definition.</p>

<pre># lvmconfig --type full report/list_item_separator
list_item_separator=&quot;;&quot;</pre>
<pre># lvs -o+tags
  LV    LSize Cpy%Sync LV Tags
  lvol1 4.00m 100.00
  lvol0 4.00m          tagA;tagB</pre>
<p>But let's still use the original &quot;,&quot; character for list_item_separator for subsequent examples.</p>
<p>Format for any of time values displayed in reports can be configured with <b>report/time_format</b> configuration setting. By default complete date and time is displayed, including timezone.</p>

<pre># lvmconfig --type full report/time_format
time_format=&quot;%Y-%m-%d %T %z&quot;</pre>
<pre># lvs -o+time
  LV    LSize Cpy%Sync CTime
  lvol1 4.00m 100.00   2016-08-29 12:53:36 +0200
  lvol0 4.00m          2016-08-29 10:15:17 +0200</pre>
<p>We can change time format in similar way as we do when using <b><a href="/docs/linux/man/1-date/">date</a></b>(1) command or <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) function (<b>lvmconfig --type default --withcomments report/time_format</b> will give you complete list of available formatting options). In the example below, we decided to use %s for number of seconds since Epoch (1970-01-01 UTC).</p>

<pre># lvmconfig --type full report/time_format
time_format=&quot;%s&quot;</pre>
<pre># lvs
  LV    Attr       LSize Cpy%Sync LV Tags   CTime
  lvol1 rwi-a-r--- 4.00m 100.00             1472468016
  lvol0 -wi-a----- 4.00m          tagA,tagB 1472458517</pre>
<p>The <b>lvs</b> does not display hidden LVs by default - to include these LVs in the output, you need to use <b>-a|--all</b> command line option. Names for these hidden LVs are displayed within square brackets.</p>

<pre># lvs -a
  LV               LSize Cpy%Sync
  lvol1            4.00m 100.00
  [lvol1_rimage_0] 4.00m
  [lvol1_rmeta_0]  4.00m
  [lvol1_rimage_1] 4.00m
  [lvol1_rmeta_1]  4.00m
  lvol0            4.00m</pre>
<p>You can configure LVM to display the square brackets for hidden LVs or not with <b>report/mark_hidden_devices</b> configuration setting.</p>

<pre># lvmconfig --type full report/mark_hidden_devices
mark_hidden_devices=0</pre>
<pre># lvs -a
  LV             LSize Cpy%Sync
  lvol1          4.00m 100.00
  lvol1_rimage_0 4.00m
  lvol1_rmeta_0  4.00m
  lvol1_rimage_1 4.00m
  lvol1_rmeta_1  4.00m
  lvol0          4.00m</pre>
<p>It's not recommended to use LV marks for hidden devices to decide whether the LV is the one to use by end users or not. Please, use &quot;lv_role&quot; field instead which can report whether the LV is &quot;public&quot; or &quot;private&quot;. The private LVs are used by LVM only and they should not be accessed directly by end users.</p>

<pre># lvs -a -o+lv_role
  LV             LSize Cpy%Sync Role
  lvol1          4.00m 100.00   public
  lvol1_rimage_0 4.00m          private,raid,image
  lvol1_rmeta_0  4.00m          private,raid,metadata
  lvol1_rimage_1 4.00m          private,raid,image
  lvol1_rmeta_1  4.00m          private,raid,metadata
  lvol0          4.00m          public</pre>
<p>Some of the reporting fields that LVM reports are of binary nature. For such fields, it's either possible to display word representation of the value (this is used by default) or numeric value (0/1 or -1 in case the value is undefined).</p>

<pre># lvs -o+lv_active_locally
  LV    LSize Cpy%Sync ActLocal
  lvol1 4.00m 100.00   active locally
  lvol0 4.00m          active locally</pre>
<p>We can change the way how these binary values are displayed with <b>report/binary_values_as_numeric</b> configuration setting.</p>

<pre># lvmconfig --type full report/binary_values_as_numeric
binary_values_as_numeric=1</pre>
<pre># lvs -o+lv_active_locally
  LV    LSize Cpy%Sync ActLocal
  lvol1 4.00m 100.00            1
  lvol0 4.00m                   1</pre>
<p>In certain cases, you may find it more useful to report full column names instead of abbreviated column names in report headings. To do this, use <b>report/headings=2</b> configuration setting (or <b>--headings full</b> or <b>--headings 2</b> command line option). The full column names are the exact names that you also use in <i>FieldSet</i> for <b>-o|--options</b>. These names are unambiguous, without spaces (one word only) and they also make it easier to match the output with requested <i>FieldSet</i>:</p>

<pre># lvs -o+seg_start,seg_start_pe
  LV    VG LSize Cpy%Sync Start Start
  lvol0 vg 4.00m             0      0
  lvol1 vg 4.00m 100.00      0      0
# lvs --headings full -o+seg_start,seg_start_pe
  lv_name vg_name lv_size copy_percent seg_start seg_start_pe
  lvol0   vg        4.00m                     0             0
  lvol1   vg        4.00m 100.00              0             0</pre> <h3>Changing output format</h3>
<p>LVM can output reports in different formats - use <b>report/output_format</b> configuration setting (or <b>--reportformat</b> command line option) to switch the report output format.</p>

<p>Currently, LVM supports these output formats:</p>
<p>- <b>&quot;basic&quot;</b> (all the examples we used above used this format),
<br/>
- <b>&quot;json&quot;</b>,
<br/>
- <b>&quot;json_std&quot;</b>.</p>
<p>For example:</p>
<pre># lvs -o lv_name,lv_size --reportformat json
  {
      &quot;report&quot;: [
          {
              &quot;lv&quot;: [
                  {&quot;lv_name&quot;:&quot;lvol1&quot;, &quot;lv_size&quot;:&quot;4.00m&quot;},
                  {&quot;lv_name&quot;:&quot;lvol0&quot;, &quot;lv_size&quot;:&quot;4.00m&quot;}
              ]
          }
      ]
  }</pre>
<p>The <b>json_std</b> output format is more compliant with JSON standard and compared to the original <b>json</b> format:</p>
<p>- it does not use double quotes around numeric values,
<br/>
- numeric values are always expressed as numbers, not reserved strings
<br/> representing them (this also means that report/binary_values_as_numeric=1
<br/> setting is forced)
<br/>
- it uses 'null' for undefined numeric values,
<br/>
- it prints string list as proper JSON array of strings instead of a single string.</p>
<p>Note that some configuration settings and command line options have no effect with certain report formats. For example, with <b>json</b> or <b>json_std</b> output, it doesn't have any meaning to use <b>report/aligned</b> (<b>--aligned</b>), <b>report/noheadings</b> (<b>--noheadings</b>), <b>report/columns_as_rows</b> (<b>--rows</b>) or <b>report/buffered</b> (<b>--unbuffered</b>). All these configuration settings and command line options are ignored if using the <b>json</b> or <b>json_std</b> report output format.</p> <h3>Selection</h3>
<p>If you need to select only specific rows from report, you can use LVM's report selection feature. If you call <b>lvm -S help</b>, you'll get quick help on selection. The help contains list of all fields that LVM can use in reports together with its type enclosed in square brackets. The example below contains a line from lvs -S help.</p>

<pre># lvs -S help
    ...
    lv_size                - Size of LV in current units. [size]
    ...</pre>
<p>This line tells you that the &quot;lv_size&quot; field is of &quot;size&quot; type. If you look at the bottom of the help output, you can see section about &quot;Selection operators&quot; and its &quot;Comparison operators&quot;.</p>

<pre># lvs -S help
 ...
Selection operators
-------------------
Comparison operators:
   =~  - Matching regular expression. [regex]
   !~  - Not matching regular expression. [regex]
    =  - Equal to. [number, size, percent, string, string list, time]
   !=  - Not equal to. [number, size, percent, string, string_list, time]
   &gt;=  - Greater than or equal to. [number, size, percent, time]
    &gt;  - Greater than. [number, size, percent, time]
   &lt;=  - Less than or equal to. [number, size, percent, time]
    &lt;  - Less than. [number, size, percent, time]
since  - Since specified time (same as '&gt;='). [time]
after  - After specified time (same as '&gt;'). [time]
until  - Until specified time (same as '&lt;='). [time]
before - Before specified time (same as '&lt;'). [time]
 ...</pre>
<p>Here you can match comparison operators that you may use with the &quot;lv_size&quot; field which is of type &quot;size&quot; - it's =, !=, &gt;=, &gt;, &lt;= and &lt;. You can find applicable comparison operators for other fields and other field types the same way.</p>
<p>To demonstrate selection functionality in LVM, we will create more LVs in addition to lvol0 and lvol1 we used in our previous examples.</p>

<pre># lvs -o name,size,origin,snap_percent,tags,time
  LV    LSize Origin Snap%  LV Tags        CTime
  lvol4 4.00m lvol2  24.61                 2016-09-09 16:57:44 +0200
  lvol3 4.00m lvol2  5.08                  2016-09-09 16:56:48 +0200
  lvol2 8.00m               tagA,tagC,tagD 2016-09-09 16:55:12 +0200
  lvol1 4.00m                              2016-08-29 12:53:36 +0200
  lvol0 4.00m               tagA,tagB      2016-08-29 10:15:17 +0200</pre>
<p>When selecting size and percent fields, we don't need to use units. For sizes, default &quot;m&quot; (for MiB) is used - this is the same behaviour as already used for LVM commands when specifying sizes (e.g. lvcreate -L). For percent fields, &quot;%&quot; is assumed automatically if it's not specified. The example below also demonstrates how several criteria can be combined together.</p>

<pre># lvs -o name,size,snap_percent -S 'size=8m'
  LV    LSize
  lvol2 8.00m</pre>
<pre># lvs -o name,size,snap_percent -S 'size=8'
  LV    LSize
  lvol2 8.00m</pre>
<pre># lvs -o name,size,snap_percent -S 'size &lt; 5000k'
  LV    LSize Snap%
  lvol4 4.00m 24.61
  lvol3 4.00m 5.08
  lvol1 4.00m
  lvol0 4.00m</pre>
<pre># lvs -o name,size,snap_percent -S 'size &lt; 5000k &amp;&amp; snap_percent &gt; 20'
  LV    LSize Snap%
  lvol4 4.00m 24.61</pre>
<pre># lvs -o name,size,snap_percent \
    -S '(size &lt; 5000k &amp;&amp; snap_percent &gt; 20%) || name=lvol2'
  LV    LSize Snap%
  lvol4 4.00m 24.61
  lvol2 8.00m</pre>
<p>You can also use selection together with processing-oriented commands.</p>

<pre># lvchange --addtag test -S 'size &lt; 5000k'
  Logical volume vg/lvol1 changed.
  Logical volume vg/lvol0 changed.
  Logical volume vg/lvol3 changed.
  Logical volume vg/lvol4 changed.</pre>
<pre># lvchange --deltag test -S 'tags = test'
  Logical volume vg/lvol1 changed.
  Logical volume vg/lvol0 changed.
  Logical volume vg/lvol3 changed.
  Logical volume vg/lvol4 changed.</pre>
<p>LVM can recognize more complex values used in selection criteria for string list and time field types. For string lists, you can match whole list strictly, its subset or intersection. Let's take &quot;lv_tags&quot; field as an example - we select only rows which contain &quot;tagA&quot; within tags field. We're using { } to denote that we're interested in subset that matches. If the subset has only one item, we can leave out { }.</p>

<pre># lvs -o name,tags -S 'tags={tagA}'
  LV    LV Tags
  lvol2 tagA,tagC,tagD
  lvol0 tagA,tagB</pre>
<pre># lvs -o name,tags -S 'tags=tagA'
  LV    LV Tags
  lvol2 tagA,tagC,tagD
  lvol0 tagA,tagB</pre>
<p>Depending on whether we use &quot;&amp;&amp;&quot; (or &quot;,&quot;) or &quot;||&quot; ( or &quot;#&quot;) as delimiter for items in the set we define in selection criterion for string list, we either match subset (&quot;&amp;&amp;&quot; or &quot;,&quot;) or even intersection (&quot;||&quot; or &quot;#&quot;).</p>

<pre># lvs -o name,tags -S 'tags={tagA,tagC,tagD}'
  LV    LV Tags
  lvol2 tagA,tagC,tagD</pre>
<pre># lvs -o name,tags -S 'tags={tagA || tagC || tagD}'
  LV    LV Tags
  lvol2 tagA,tagC,tagD
  lvol0 tagA,tagB</pre>
<p>To match the complete set, use [ ] with &quot;&amp;&amp;&quot; (or &quot;,&quot;) as delimiter for items. Also note that the order in which we define items in the set is not relevant.</p>

<pre># lvs -o name,tags -S 'tags=[tagA]'</pre>
<pre># lvs -o name,tags -S 'tags=[tagB,tagA]'
  LV    LV Tags
  lvol0 tagA,tagB</pre>
<p>If you use [ ] with &quot;||&quot; (or &quot;#&quot;), this is exactly the same as using { }.</p>

<pre># lvs -o name,tags -S 'tags=[tagA || tagC || tagD]'
  LV    LV Tags
  lvol2 tagA,tagC,tagD
  lvol0 tagA,tagB</pre>
<p>To match a set with no items, use &quot;&quot; to denote this (note that we have output compaction enabled so the &quot;LV Tags&quot; column is not displayed in the example below because it's blank and so it gets compacted).</p>

<pre># lvs -o name,tags -S 'tags=&quot;&quot;'
  LV
  lvol4
  lvol3
  lvol1</pre>
<pre># lvs -o name,tags -S 'tags!=&quot;&quot;'
  LV    LV Tags
  lvol2 tagA,tagC,tagD
  lvol0 tagA,tagB</pre>
<p>When doing selection based on time fields, we can use either standard, absolute or freeform time expressions in selection criteria. Examples below are using standard forms.</p>

<pre># lvs -o name,time
  LV    CTime
  lvol4 2016-09-09 16:57:44 +0200
  lvol3 2016-09-09 16:56:48 +0200
  lvol2 2016-09-09 16:55:12 +0200
  lvol1 2016-08-29 12:53:36 +0200
  lvol0 2016-08-29 10:15:17 +0200</pre>
<pre># lvs -o name,time -S 'time since &quot;2016-09-01&quot;'
  LV    CTime
  lvol4 2016-09-09 16:57:44 +0200
  lvol3 2016-09-09 16:56:48 +0200
  lvol2 2016-09-09 16:55:12 +0200</pre>
<pre># lvs -o name,time -S 'time since &quot;2016-09-09 16:56&quot;'
  LV    CTime
  lvol4 2016-09-09 16:57:44 +0200
  lvol3 2016-09-09 16:56:48 +0200</pre>
<pre># lvs -o name,time -S 'time since &quot;2016-09-09 16:57:30&quot;'
  LV    CTime
  lvol4 2016-09-09 16:57:44 +0200</pre>
<pre># lvs -o name,time \
    -S 'time since &quot;2016-08-29&quot; &amp;&amp; time until &quot;2016-09-09 16:55:12&quot;'
  LV    CTime
  lvol2 2016-09-09 16:55:12 +0200
  lvol1 2016-08-29 12:53:36 +0200
  lvol0 2016-08-29 10:15:17 +0200</pre>
<pre># lvs -o name,time \
    -S 'time since &quot;2016-08-29&quot; &amp;&amp; time before &quot;2016-09-09 16:55:12&quot;'
  LV    CTime
  lvol1 2016-08-29 12:53:36 +0200
  lvol0 2016-08-29 10:15:17 +0200</pre>
<p>Time operators have synonyms: &quot;&gt;=&quot; for since, &quot;&lt;=&quot; for until, &quot;&gt;&quot; for &quot;after&quot; and &quot;&lt;&quot; for &quot;before&quot;.</p>

<pre># lvs -o name,time \
    -S 'time &gt;= &quot;2016-08-29&quot; &amp;&amp; time &lt;= &quot;2016-09-09 16:55:30&quot;'
  LV    CTime
  lvol2 2016-09-09 16:55:12 +0200
  lvol1 2016-08-29 12:53:36 +0200
  lvol0 2016-08-29 10:15:17 +0200</pre>
<pre># lvs -o name,time \
    -S 'time since &quot;2016-08-29&quot; &amp;&amp; time &lt; &quot;2016-09-09 16:55:12&quot;'
  LV    CTime
  lvol1 2016-08-29 12:53:36 +0200
  lvol0 2016-08-29 10:15:17 +0200</pre>
<p>Example below demonstrates using absolute time expression.</p>

<pre># lvs -o name,time --config report/time_format=&quot;%s&quot;
  LV    CTime
  lvol4 1473433064
  lvol3 1473433008
  lvol2 1473432912
  lvol1 1472468016
  lvol0 1472458517</pre>
<pre># lvs -o name,time -S 'time since @1473433008'
  LV    CTime
  lvol4 2016-09-09 16:57:44 +0200
  lvol3 2016-09-09 16:56:48 +0200</pre>
<p>Examples below demonstrates using freeform time expressions.</p>

<pre># lvs -o name,time -S 'time since &quot;2 weeks ago&quot;'
  LV    CTime
  lvol4 2016-09-09 16:57:44 +0200
  lvol3 2016-09-09 16:56:48 +0200
  lvol2 2016-09-09 16:55:12 +0200
  lvol1 2016-08-29 12:53:36 +0200
  lvol0 2016-08-29 10:15:17 +0200</pre>
<pre># lvs -o name,time -S 'time since &quot;1 week ago&quot;'
  LV    CTime
  lvol4 2016-09-09 16:57:44 +0200
  lvol3 2016-09-09 16:56:48 +0200
  lvol2 2016-09-09 16:55:12 +0200</pre>
<pre># lvs -o name,time -S 'time since &quot;2 weeks ago&quot;'
  LV    CTime
  lvol1 2016-08-29 12:53:36 +0200
  lvol0 2016-08-29 10:15:17 +0200</pre>
<pre># lvs -o name,time -S 'time before &quot;1 week ago&quot;'
  LV    CTime
  lvol1 2016-08-29 12:53:36 +0200
  lvol0 2016-08-29 10:15:17 +0200</pre>
<pre># lvs -o name,time -S 'time since &quot;68 hours ago&quot;'
  LV    CTime
  lvol4 2016-09-09 16:57:44 +0200
  lvol3 2016-09-09 16:56:48 +0200
  lvol2 2016-09-09 16:55:12 +0200</pre>
<pre># lvs -o name,time -S 'time since &quot;1 year 3 months ago&quot;'
  LV    CTime
  lvol4 2016-09-09 16:57:44 +0200
  lvol3 2016-09-09 16:56:48 +0200
  lvol2 2016-09-09 16:55:12 +0200
  lvol1 2016-08-29 12:53:36 +0200
  lvol0 2016-08-29 10:15:17 +0200</pre> <h3>Command log reporting</h3>
<p>As described in <b>categorization based on reporting facility</b> section at the beginning of this document, both <b>report-oriented</b> and <b>processing-oriented</b> LVM commands can report the command log if this is enabled with <b>log/report_command_log</b> configuration setting. Just like any other report, we can set the set of fields to display (<b>log/command_log_cols</b>) and to sort by (<b>log/command_log_sort</b>) for this report.</p>

<pre># lvmconfig --type full log/report_command_log log/command_log_cols \
   log/command_log_sort log/command_log_selection
report_command_log=1
command_log_cols=&quot;log_seq_num,log_type,log_context,log_object_type,
                  log_object_name,log_object_group,log_message,
                  log_errno,log_ret_code&quot;
command_log_sort=&quot;log_seq_num&quot;
command_log_selection=&quot;!(log_type=status &amp;&amp; message=success)&quot;</pre>
<pre># lvs
  Logical Volume
  ==============
  LV    LSize Cpy%Sync
  lvol1 4.00m 100.00
  lvol0 4.00m</pre>
<pre>  Command Log
  ===========
  Seq LogType Context ObjType ObjName ObjGrp  Msg     Errno RetCode</pre>
<p>As you can see, the command log is empty (it contains only field names). By default, LVM uses selection on the command log report and this case no row matched the selection criteria, see also <b>log report specifics</b> section in this document for more information. We're displaying complete log report in the example below where we can see that both LVs lvol0 and lvol1 were successfully processed as well as the VG vg they are part of.</p>

<pre># lvmconfig --type full log/command_log_selection
command_log_selection=&quot;all&quot;</pre>
<pre># lvs
  Logical Volume
  ==============
  LV    LSize Cpy%Sync
  lvol1 4.00m 100.00
  lvol0 4.00m</pre>
<pre>  Command Log
  ===========
  Seq LogType Context    ObjType ObjName ObjGrp  Msg     Errno RetCode
    1 status  processing lv      lvol0   vg      success     0       1
    2 status  processing lv      lvol1   vg      success     0       1
    3 status  processing vg      vg              success     0       1</pre>
<pre># lvchange -an vg/lvol1
  Command Log
  ===========
  Seq LogType Context    ObjType ObjName ObjGrp  Msg     Errno RetCode
    1 status  processing lv      lvol1   vg      success     0       1
    2 status  processing vg      vg              success     0       1</pre> <h3>Handling multiple reports per single command</h3>
<p>To configure the log report directly on command line, we need to use <b>--configreport</b> option before we start any <b>-o</b>|<b>--options</b>, <b>-O</b>|<b>--sort</b> or <b>-S</b>|<b>--select</b> that is targeted for log report.</p>

<pre># lvs -o lv_name,lv_size --configreport log -o log_object_type, \
   log_object_name,log_message,log_ret_code
  Logical Volume
  ==============
  LV    LSize
  lvol1 4.00m
  lvol0 4.00m</pre>
<pre>  Command Log
  ===========
  ObjType ObjName Msg     RetCode
  lv      lvol0   success       1
  lv      lvol1   success       1
  vg      vg      success       1</pre>
<p>The <b>lvm fullreport</b>, with or without log report, consists of several reports - the <b>--configreport</b> is also used to target particular subreport here.</p>
<p>Below is an extended example with <b>lvm fullreport</b> to illustrate combination of various options. The report output is in JSON format. Also, we configure &quot;vg&quot;, &quot;pvseg&quot;, &quot;seg&quot; and &quot;log&quot; subreport to contain only specified fields. For the &quot;pvseg&quot; subreport, we're interested only in PV names having &quot;sda&quot; in their name. For the &quot;log&quot; subreport we're interested only in log lines related to either &quot;lvol0&quot; object or object having &quot;sda&quot; in its name. Also, for the log subreport we define ordering to be based on &quot;log_object_type&quot; field.</p>

<pre># lvm fullreport --reportformat json \
   --configreport vg -o vg_name,vg_size \
   --configreport pvseg -o pv_name,pvseg_start \
                        -S 'pv_name=~sda' \
   --configreport seg -o lv_name,seg_start \
   --configreport log -o log_object_type,log_object_name \
                      -O log_object_type \
                      -S 'log_object_name=lvol0 || \
                          log_object_name=~sda'
  {
      &quot;report&quot;: [
          {
              &quot;vg&quot;: [
                  {&quot;vg_name&quot;:&quot;vg&quot;, &quot;vg_size&quot;:&quot;200.00m&quot;}
              ]
              ,
              &quot;pv&quot;: [
                  {&quot;pv_name&quot;:&quot;/dev/sda&quot;, &quot;vg_name&quot;:&quot;vg&quot;},
                  {&quot;pv_name&quot;:&quot;/dev/sdb&quot;, &quot;vg_name&quot;:&quot;vg&quot;}
              ]
              ,
              &quot;lv&quot;: [
                  {&quot;lv_name&quot;:&quot;lvol0&quot;, &quot;vg_name&quot;:&quot;vg&quot;},
                  {&quot;lv_name&quot;:&quot;lvol1&quot;, &quot;vg_name&quot;:&quot;vg&quot;}
              ]
              ,
              &quot;pvseg&quot;: [
                  {&quot;pv_name&quot;:&quot;/dev/sda&quot;, &quot;pvseg_start&quot;:&quot;0&quot;},
                  {&quot;pv_name&quot;:&quot;/dev/sda&quot;, &quot;pvseg_start&quot;:&quot;1&quot;},
                  {&quot;pv_name&quot;:&quot;/dev/sda&quot;, &quot;pvseg_start&quot;:&quot;2&quot;},
                  {&quot;pv_name&quot;:&quot;/dev/sda&quot;, &quot;pvseg_start&quot;:&quot;3&quot;}
              ]
              ,
              &quot;seg&quot;: [
                  {&quot;lv_name&quot;:&quot;lvol0&quot;, &quot;seg_start&quot;:&quot;0 &quot;},
                  {&quot;lv_name&quot;:&quot;lvol1&quot;, &quot;seg_start&quot;:&quot;0 &quot;}
              ]
          }
      ]
      ,
      &quot;log&quot;: [
          {&quot;log_object_type&quot;:&quot;lv&quot;, &quot;log_object_name&quot;:&quot;lvol0&quot;},
          {&quot;log_object_type&quot;:&quot;lv&quot;, &quot;log_object_name&quot;:&quot;lvol0&quot;},
          {&quot;log_object_type&quot;:&quot;pv&quot;, &quot;log_object_name&quot;:&quot;/dev/sda&quot;},
          {&quot;log_object_type&quot;:&quot;pv&quot;, &quot;log_object_name&quot;:&quot;/dev/sda&quot;},
      ]
  }</pre> <h3>Report extensions for LVM shell</h3>
<p>As already stated in <b>log report coverage</b> paragraph under <b>log report specifics</b> in this documentation, when using <b>LVM shell</b> the <b>log report</b> coverage is wider. There's also special command designed to query last command's log report in the <b>LVM shell</b> - the <b>lastlog</b> command.</p>
<p>The example below illustrates a situation where we called lvs command. After that, we inspected the log report with the <b>lastlog</b>, without any selection so all the log report is displayed on output. Then we called <b>lastlog</b> further, giving various selection criteria. Then we ran unknown LVM command &quot;abc&quot; for which the log report displays appropriate failure state.</p>

<pre># lvm
lvm&gt; lvs
  Logical Volume
  ==============
  LV    LSize Cpy%Sync
  lvol1 4.00m 100.00
  lvol0 4.00m</pre>
<pre>  Command Log
  ===========
  Seq LogType Context    ObjType ObjName ObjGrp  Msg     Errno RetCode
    1 status  processing lv      lvol0   vg      success     0       1
    2 status  processing lv      lvol1   vg      success     0       1
    3 status  processing vg      vg              success     0       1
    4 status  shell      cmd     lvs             success     0       1</pre>
<pre>lvm&gt; lastlog
  Command Log
  ===========
  Seq LogType Context    ObjType ObjName ObjGrp  Msg     Errno RetCode
    1 status  processing lv      lvol0   vg      success     0       1
    2 status  processing lv      lvol1   vg      success     0       1
    3 status  processing vg      vg              success     0       1
    4 status  shell      cmd     lvs             success     0       1</pre>
<pre>lvm&gt; lastlog -S log_object_type=lv
  Command Log
  ===========
  Seq LogType Context    ObjType ObjName ObjGrp  Msg     Errno RetCode
    1 status  processing lv      lvol0   vg      success     0       1
    2 status  processing lv      lvol1   vg      success     0       1</pre>
<pre>lvm&gt; lastlog -S log_context=shell
  Command Log
  ===========
  Seq LogType Context ObjType ObjName ObjGrp  Msg     Errno RetCode
    4 status  shell   cmd     lvs             success     0       1</pre>
<pre>lvm&gt; abc
  Command Log
  ===========
  Seq LogType Context ObjType ObjName ObjGrp  Msg                                 Errno RetCode
    1 error   shell   cmd     abc             No such command 'abc'.  Try 'help'.    -1       0
    2 status  shell   cmd     abc             failure                                -1       2</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8), <b><a href="/docs/linux/man/8-lvmconfig/">lvmconfig</a></b>(8), <b>lvm fullreport</b>(8), <b><a href="/docs/linux/man/8-lvcreate/">lvcreate</a></b>(8), <br/> <b><a href="/docs/linux/man/8-lvs/">lvs</a></b>(8), <b><a href="/docs/linux/man/8-pvs/">pvs</a></b>(8), <b><a href="/docs/linux/man/8-vgs/">vgs</a></b>(8),</p>
<p><b><a href="/docs/linux/man/1-date/">date</a></b>(1), <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3)</p>

---
title: "kw-report(1)"
name: "kw-report"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kw-report/"
description: "kw-report – Display user reports -"
---

<p>kw-report - Display user reports -</p> <h2>SYNOPSIS</h2>
<pre><code>kw (r | report) [--year [&lt;year&gt;]] [--output &lt;file-path&gt; ] [--verbose]
kw (r | report) [--month [&lt;year&gt;/&lt;month&gt;]] [--output &lt;file-path&gt;] [--verbose]
kw (r | report) [--week [&lt;year&gt;/&lt;month&gt;/&lt;day&gt;]] [--output &lt;file-path&gt;] [--verbose]
kw (r | report) [--day [&lt;year&gt;/&lt;month&gt;/&lt;day&gt;]] [--output &lt;file-path&gt;] [--verbose]</code></pre><h2>DESCRIPTION</h2>
<p><b>kw</b> keeps track of some data operations; the most prominent example is the Pomodoro feature. This feature intends to keep all procedures related to data processing that will end up as a report for the user.</p>
<p>Another help feature is the <b>--statistics | -s</b> option that keeps track of metadata regarding utilization of features. This data is used to show <b>kw</b> usage statistics. In summary, this feature keeps track of:</p> <dl> 
<dt>1.</dt> 
<dd><b>Build</b></dd> 
<dt>2.</dt> 
<dd><b>Deploy</b> (included list and uninstall)</dd>
</dl><p>For all the data tracked by <b>kw</b>, users can retrieve the total amount of time spent by a specific command, the average time consumed by the feature and the shortest and highest time required for executing the feature. All of this information can be retrieved by the <b>--statistics | -s</b> option, the suboptions define the levels of granularity.</p>
<p>The collection of the data processed and displayed by <b>--statistics</b> is optional and can be disabled by disabling <b>disable_statistics_data_track</b> option in <b>kworkflow.config</b>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--day[=&lt;year&gt;/&lt;month&gt;/&lt;day&gt;]:</b></dt> 
<dd>Display day summary. Users have the option to search a specific date by passing an argument that follows the <i>&lt;year&gt;/&lt;month&gt;/&lt;day&gt;</i> format. Not passing anything and gets info about today.</dd> 
<dt><b>--week[=&lt;year&gt;/&lt;month&gt;/&lt;day&gt;]:</b></dt> 
<dd>Shows the week summary. If a user does not pass any parameter kw will show the current week statistics. However, users can pass a random date <i>&lt;year&gt;/&lt;month&gt;/&lt;day&gt;</i> and let <b>kw</b> take care to provide a summary related to the week related to the target date.</dd> 
<dt><b>--month[=&lt;year&gt;/&lt;month&gt;]:</b></dt> 
<dd>This option shows a report regarding a specific month. Users can search for data related to a specific month by providing a parameter in the <i>&lt;year&gt;/&lt;month&gt;</i> format. If the user does not pass any parameter, <b>kw</b> displays the current month data.</dd> 
<dt><b>--year[=&lt;year&gt;]:</b></dt> 
<dd>Exhibits the current year summary if the user does not specify <i>&lt;year&gt;</i>.</dd> 
<dt><b>--all:</b></dt> 
<dd>Display all information for the current date. You can choose the date and range with date options.</dd> 
<dt><b>--pomodoro:</b></dt> 
<dd>Display current date pomodoro report. You can choose the date and range with date options.</dd> 
<dt><b>--statistics:</b></dt> 
<dd>Display statistics for the current date. You can choose the date and range with date options.</dd> 
<dt><b>--output &lt;file-path&gt;:</b></dt> 
<dd>Save the output of the report to <i>&lt;file-path&gt;</i>.</dd> 
<dt><b>--verbose:</b></dt> 
<dd>Display commands executed under the hood.</dd>
</dl><h2>EXAMPLES</h2>
<p>First of all, for these examples, we suppose that you have the disable_statistics_data_track option in your kworkflow.config enabled for a while.</p>
<p>You can see data related to your kw usage by using the report option, see some examples below:</p> 
<pre>kw report
kw report --day
kw report --week
kw report --month
kw report --year
kw report --all --day
kw report --all --week
kw report --all --month
kw report --all --year
kw report --pomodoro --day
kw report --pomodoro --week
kw report --pomodoro --month
kw report --pomodoro --year
kw report --statistics --day
kw report --statistics --week
kw report --statistics --month
kw report --statistics --year
</pre>
<p>You can also request a specific day, week, month, or year. For example:</p> 
<pre>kw report --day=2020/05/12
kw report --week=2020/02/29
kw report --month=2020/04
kw report --year=1984
kw report --all --day=2020/05/12
kw report --all --week=2020/02/29
kw report --all --month=2020/04
kw report --all --year=1984
kw report --pomodoro --day=2020/05/12
kw report --pomodoro --week=2020/02/29
kw report --pomodoro --month=2020/04
kw report --pomodoro --year=1984
kw report --statistics --day=2020/05/12
kw report --statistics --week=2020/02/29
kw report --statistics --month=2020/04
kw report --statistics --year=1984
</pre>

---
title: "timew-hints(7)"
name: "timew-hints"
section: "7"
letter: "t"
url: "/docs/linux/man/7-timew-hints/"
description: "timew-hints – Timewarrior hints"
---

<p>timew-hints – Timewarrior hints</p>  <h2>DESCRIPTION</h2>
<p>Timewarrior supports hints, which are single-word command line features that start with a colon like this:</p>
 <pre>:week</pre> <p>Hints serve several purposes. This example is a shortcut for the date range that defines the current week.</p>
<p>Other hints, such as:</p>
 <pre>:quiet</pre> <p>are ways to control the behavior of Timewarrior, in this case eliminating all forms of feedback, for purposes of automation.</p>
<p>The supported hints are:</p>
 <pre>:quiet         Turns off all feedback. For automation
:debug         Runs in debug mode, shows many runtime details
:yes           Overrides confirmation by answering 'yes' to the questions</pre>  <pre>:color         Force color on, even if not connected to a TTY
:nocolor       Force color off, even if connected to a TTY
:blank         Leaves tracked time out of a report
:fill          Expand time to fill surrounding available gap
:adjust        Automatically correct overlaps
:ids           Displays interval ID numbers in the summary report</pre> <p>Range hints provide convenient shortcuts to date ranges:</p>
 <pre>:all           All tracked time
:yesterday     The 24 hours of the previous day
:day / :today  The 24 hours of the current day
:week          This week
:fortnight     This week and the one before
:month         This month
:quarter       This quarter
:year          This year
:lastweek      Last week
:lastmonth     Last month
:lastquarter   Last quarter
:lastyear      Last year
:monday        Previous monday
:tuesday       Previous tuesday
:wednesday     Previous wednesday
:thursday      Previous thursday
:friday        Previous friday
:saturday      Previous saturday
:sunday        Previous sunday</pre>

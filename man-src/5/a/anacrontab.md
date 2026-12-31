---
title: "anacrontab(5)"
name: "anacrontab"
section: "5"
letter: "a"
url: "/docs/linux/man/5-anacrontab/"
description: "/etc/anacrontab – configuration file for anacron"
---

<p>/etc/anacrontab – configuration file for anacron</p> <h2>DESCRIPTION</h2>
<p>The file <i>/etc/anacrontab</i> describes the jobs controlled by <b><a href="/docs/linux/man/8-anacron/">anacron</a></b>(8). Its lines can be of three kinds: job-description lines, environment assignments, or empty lines.</p>
<p>Job-description lines are of one of these four forms:</p>
<p> <br/> period delay job-identifier command</p>
<p> <br/> @period_name delay job-identify command</p>
<p> <br/> period delay job-identify/hash command</p>
<p> <br/> @period_name delay job-identify/hash command</p>
<p>The <i>period</i> is specified in days, the <i>delay</i> in minutes. The <i>job-identifier</i> can contain any non-blank character, except slashes. It is used to identify the job in Anacron messages, and as the name for the job's timestamp file. The <i>job-identifier</i> can be followed by a forward slash (<b>/</b>) and a hash. The <i>hash</i> verifies that a file in the command has not changed before running a job. The <i>command</i> can be any shell command. The fields can be separated by blank spaces or tabs. <i>period_name</i> can be set to <b>daily,</b> <b>weekly,</b> <b>monthly,</b> or <b>yearly</b>. This will ensure jobs are only run once a day, once every seven days, and once a month—no matter the number of days in this month or the previous month; or analogously for the year.</p>
<p>Environment assignment lines are of the form:</p>
<p> <br/> VAR = VALUE</p>
<p>Spaces around <i>VAR</i> are removed. No spaces around <i>VALUE</i> are allowed (unless you want them to be part of the value). The assignment takes effect from the next line to the end of the file, or to the next assignment of the same variable.</p>
<p>Empty lines are either blank lines, line containing white-space only, or lines with white-space followed by a '#' followed by an arbitrary comment.</p>
<p>You can continue a line onto the next line by ending it with a back slash (<b>\</b>).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-anacron/">anacron</a></b>(8)</p>
<p>The Anacron <i>README</i> file.</p> <h2>AUTHOR</h2>
<p>Itai Tzur &lt;itzur@actcom.co.il&gt;</p>
<p>Currently maintained by Lance Lin &lt;lq27267@gmail.com&gt;.</p>

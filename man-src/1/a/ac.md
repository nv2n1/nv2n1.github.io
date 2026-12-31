---

title: "ac(1)"
name: "ac"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ac/"
description: "ac – print statistics about users' connect time"
---

<p>ac – print statistics about users' connect time</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>ac</b></dt> 
<dd>[ <b>-d</b> | <b>--daily-totals</b> ] [ <b>-y</b> | <b>--print-year</b> ] <br/> [ <b>-p</b> | <b>--individual-totals</b> ] [ <i>people</i> ] <br/> [ <b>-f</b> | <b>--file</b> <i>filename</i> ] [ <b>-a</b> | <b>--all-days</b> ] <br/> [ <b>--complain</b> ] [ <b>--reboots</b> ] [ <b>--supplants</b> ] <br/> [ <b>--timewarps</b> ] [ <b>--compatibility</b> ] <br/> [ <b>--tw-leniency</b> <i>num</i> ] [ <b>--tw-suspicious</b> <i>num</i> ] <br/> [ <b>-z</b> | <b>--print-zeros</b> ] [ <b>--debug</b> ] <br/> [ <b>-V</b> | <b>--version</b> ] [ <b>-h</b> | <b>--help</b> ]</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>ac</b> prints out a report of connect time (in hours) based on the logins/logouts in the current <i>wtmp</i> file. A total is also printed out.</p>
<p>The accounting file <i>wtmp</i> is maintained by <b><a href="/docs/linux/man/8-init/">init</a></b>(8) and <b><a href="/docs/linux/man/1-login/">login</a></b>(1). Neither <b>ac</b> nor <b>login</b> creates the <i>wtmp</i> if it doesn't exist, no accounting is done. To begin accounting, create the file with a length of zero.</p>
<p>NOTE: The <i>wtmp</i> file can get really big, really fast. You might want to trim it every once and a while.</p>
<p>GNU <b>ac</b> works nearly the same UNIX <b>ac</b>, though it's a little smarter in several ways. You should therefore expect differences in the output of GNU <b>ac</b> and the output of <b>ac</b>'s on other systems. Use the command <b>info</b><i> accounting</i> to get additional information.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d, --daily-totals</b></dt> 
<dd>Print totals for each day rather than just one big total at the end. The output looks like this: <br/> Jul 3 total 1.17 <br/> Jul 4 total 2.10 <br/> Jul 5 total 8.23 <br/> Jul 6 total 2.10 <br/> Jul 7 total 0.30</dd> 
<dt><b>-p, --individual-totals</b></dt> 
<dd>Print time totals for each user in addition to the usual everything-lumped-into-one value. It looks like: <br/> bob 8.06 <br/> goff 0.60 <br/> maley 7.37 <br/> root 0.12 <br/> total 16.15</dd> 
<dt><i>people</i></dt> 
<dd>Print out the sum total of the connect time used by all of the users included in <i>people.</i> Note that <i>people</i> is a space separated list of valid user names; wildcards are not allowed.</dd> 
<dt><b>-f, --file </b><i>filename</i></dt> 
<dd>Read from the file <i>filename</i> instead of the system's <i>wtmp</i> file.</dd> 
<dt><b>--complain</b></dt> 
<dd>When the <i>wtmp</i> file has a problem (a time-warp, missing record, or whatever), print out an appropriate error.</dd> 
<dt><b>--reboots</b></dt> 
<dd>Reboot records are NOT written at the time of a reboot, but when the system restarts; therefore, it is impossible to know exactly when the reboot occurred. Users may have been logged into the system at the time of the reboot, and many <b>ac's</b> automatically count the time between the login and the reboot record against the user (even though all of that time shouldn't be, perhaps, if the system is down for a long time, for instance). If you want to count this time, include the flag. *For vanilla <b>ac</b> compatibility, include this flag.*</dd> 
<dt><b>--supplants</b></dt> 
<dd>Sometimes, a logout record is not written for a specific terminal, so the time that the last user accrued cannot be calculated. If you want to include the time from the user's login to the next login on the terminal (though probably incorrect), include this you want to include the time from the user's login to the next login on the terminal (though probably incorrect), include this flag. *For vanilla <b>ac</b> compatibility, include this flag.*</dd> 
<dt><b>--timewarps</b></dt> 
<dd>Sometimes, entries in a <i>wtmp</i> file will suddenly jump back into the past without a clock change record occurring. It is impossible to know how long a user was logged in when this occurs. If you want to count the time between the login and the time warp against the user, include this flag. *For vanilla <b>ac</b> compatibility, include this flag.*</dd> 
<dt><b>--compatibility</b></dt> 
<dd>This is shorthand for typing out the three above options.</dd> 
<dt><b>-a, --all-days</b></dt> 
<dd>If we're printing daily totals, print a record for every day instead of skipping intervening days where there is no login activity. Without this flag, time accrued during those intervening days gets listed under the next day where there is login activity.</dd> 
<dt><b>--tw-leniency</b><i> num</i></dt> 
<dd>Set the time warp leniency to <i>num</i> seconds. Records in <i>wtmp</i> files might be slightly out of order (most notably when two logins occur within a one-second period - the second one gets written first). By default, this value is set to 60. If the program notices this problem, time is not assigned to users unless the <b>--timewarps</b> flag is used.</dd> 
<dt><b>--tw-suspicious</b><i> num</i></dt> 
<dd>Set the time warp suspicious value to <i>num</i> seconds. If two records in the <i>wtmp</i> file are farther than this number of seconds apart, there is a problem with the <i>wtmp</i> file (or your machine hasn't been used in a year). If the program notices this problem, time is not assigned to users unless the <b>--timewarps</b> flag is used.</dd> 
<dt><b>-y, --print-year</b></dt> 
<dd>Print year when displaying dates.</dd> 
<dt><b>-z, --print-zeros</b></dt> 
<dd>If a total for any category (save the grand total) is zero, print it. The default is to suppress printing.</dd> 
<dt><b>--debug</b></dt> 
<dd>Print verbose internal information.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print the version number of <b>ac</b> to standard output and quit.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Prints the usage string and default locations of system files to standard output and exits.</dd>
</dl> <h2>FILES</h2>
<p><i>wtmp</i></p>
<p>The system wide login record file. See <b><a href="/docs/linux/man/5-wtmp/">wtmp</a></b>(5) for further details.</p> <h2>AUTHOR</h2>
<p>The GNU accounting utilities were written by Noel Cragg &lt;noel@gnu.ai.mit.edu&gt;. The man page was adapted from the accounting texinfo page by Susan Kleinmann &lt;sgk@sgk.tiac.net&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-login/">login</a></b>(1), <b><a href="/docs/linux/man/5-wtmp/">wtmp</a></b>(5), <b><a href="/docs/linux/man/8-init/">init</a></b>(8), <b><a href="/docs/linux/man/8-sa/">sa</a></b>(8)</p>

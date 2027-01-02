---
title: "nngoback(1)"
name: "nngoback"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nngoback/"
description: "nngoback – make news articles unread on a day-by-day basis (nn)"
---

<p>nngoback – make news articles unread on a day-by-day basis (nn)</p> <h2>SYNOPSIS</h2>
<pre><code>nngoback [ -NQvi ] [-d] days [ group ]...</code></pre><h2>DESCRIPTION</h2>
<p><i>nngoback</i> will rewind the .newsrc record file of <b>nn</b>(1) one or more <i>days</i>. It can be used to rewind all groups, or only a specified set of <i>groups</i>. In other words, <i>nngoback</i> can mark news articles which have arrived on the system during the last <i>days</i> days unread.</p>
<p>Only <i>subscribed</i> groups that occur in the current presentation sequence are rewound. That means that if no <i>group</i> arguments are specified, all groups occurring in the sequence defined in the <i>init</i> file will be rewound. Otherwise, only the groups specified on the argument line will be rewound.</p>
<p>When a group is rewound, the information about selections, partially read digests etc. are discarded. It will print notifications about this unless the -<b>Q</b> (quiet) option is used.</p>
<p>If the -<b>i</b> (interactive) option is specified, <i>nngoback</i> will report for each how many articles <i>can be</i> marked unread, and ask for confirmation before going back in that group.</p>
<p>If the -<b>v</b> (verbose) option is specified, <i>nngoback</i> will report how many articles are marked unread.</p>
<p>If the -<b>N</b> (no-update) option is specified, <i>nngoback</i> will perform the entire goback operation, but not update the .newsrc file.</p>
<p>If you are not up-to-date with your news reading, you can also use <b>nngoback</b> to catch up to only have the last few days of news waiting to be read in the following way: <br/> nn -a0 <br/> nngoback 3 <br/> The <b>nn</b> command will mark all articles in all groups as read (answer <i>all</i> to the catch-up question.) The following <b>nngoback</b> will then make the last three days of news unread again.</p>
<p>Examples:</p>
<dl> 
<dt>nngoback 0</dt> 
<dd>Mark the articles which have arrived today as unread.</dd> 
<dt>nngoback 1</dt> 
<dd>Mark the articles which have arrived yesterday and today as unread.</dd> 
<dt>nngoback 6</dt> 
<dd>Mark the articles which have arrived during the last week as unread.</dd>
</dl>
<p>You cannot go more than 14 days back with <i>nngoback</i>. (You can change this limit as described below.)</p> <h2>THE BACK_ACT DAEMON</h2>
<p>It is a prerequisite for the use of <i>nngoback</i> that the script <b>back_act</b> is executed at an appropriate time once (and only once) every day. Preferably this is done by <b>cron</b> right before the bacth of news for `today' is received. <b>back_act</b> will maintain copies of the active file for the last 14 days.</p>
<p>Optionally, the <b>back_act</b> program accepts a single numerical argument specifying how many copies of the active file it should maintain. This is useful if news is expired after 7 days, in which case keeping more than 7 days of active file copies is wasteful.</p> <h2>FILES</h2>
<p>~/.newsrc	The record of read articles. <br/> ~/.newsrc.goback	The original rc file before goback. <br/> $db/active.<i>N</i>	The <i>N</i> days `old' active file. <br/> $master/back_act	Script run by cron to maintain old active files. <br/>
</p> <h2>SEE ALSO</h2>
<p>nn(1), nncheck(1), nngrab(1), nngrep(1), nnpost(1), nntidy(1) <br/> nnadmin(1M), nnusage(1M), nnmaster(8)</p> <h2>NOTES</h2>
<p><b>nngoback</b> does not check the age of the `old' active files; it will blindly believe that active.0 was created today, and that active.7 is really seven days old! Therefore, the <i>back_act</i> script should be run once and only once every day for <i>nngoback</i> to work properly.</p>
<p>The days are counted relative to the time the active files were copied.</p> <h2>AUTHOR</h2>
<p>Kim F. Storm, Texas Instruments A/S, Denmark <br/> E-mail: storm@texas.dk</p>

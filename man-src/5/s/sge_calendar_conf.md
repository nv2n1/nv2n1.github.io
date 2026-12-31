---
title: "sge_calendar_conf(5)"
name: "sge_calendar_conf"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sge_calendar_conf/"
description: "calendar_conf – Grid Engine calendar configuration file format"
---

<p>calendar_conf – Grid Engine calendar configuration file format</p> <h2>DESCRIPTION</h2>
<p><i>calendar_conf</i> defines the format of the Grid Engine calendar configuration. The definition of calendars is used to specify &quot;on duty&quot; and &quot;off duty&quot; time periods for Grid Engine queues on a time of day, day of week, or day of year basis. Various calendars can be implemented, and the appropriate calendar definition for a certain class of jobs can be attached to a queue.</p>
<p><i>calendar_conf</i> entries can be added, modified and displayed with the <b>-Acal</b>, <b>-acal</b>, <b>-Mcal</b>, <b>-mcal</b>, <b>-scal</b> and <b>-scall</b> options to <i><a href="/docs/linux/man/1-qconf/">qconf</a></i>(1) or with the calendar configuration dialog of the graphical user interface <i><a href="/docs/linux/man/1-qmon/">qmon</a></i>(1).</p>
<p>Note that jobs may be dispatched incorrectly into calendar windows which are too short unless resource reservation is turned on by setting <b>max_reservation</b> in <i><a href="/docs/linux/man/5-sched_conf/">sched_conf</a></i>(5).</p>
<p>Note, Grid Engine allows backslashes (\) to escape newline characters. The backslash and the newline are replaced with a space (&quot; &quot;) character before any interpretation.</p> <h2>FORMAT</h2>
<p>A configuration comprises three lines of this form, whose contents are described in the following sections:</p>

<pre>	<b>calendar_name</b>  <i>calendar_name</i>
	<b>yesr</b>  <i>year</i>
	<b>day</b>  <i>day</i></pre> <h3>calendar_name</h3>
<p>The name of the calendar to be used when attaching it to queues, or when administering the calendar definition. See <i>calendar_name</i> in <i><a href="/docs/linux/man/5-sge_types/">sge_types</a></i>(5) for a precise definition of valid calendar names.</p> <h3>year</h3>
<p>The queue status definition on a day of the year basis. This field generally will specify on which days of a year (and optionally at which times on those days) a queue, to which the calendar is attached, will change to a certain state. The syntax of the <i>year</i> field is defined as follows:</p>

<pre><i>year</i> :=
	<b>NONE</b>
	| <i>year_day_range_list</i><b>=</b><i>daytime_range_list</i>[<b>=</b><i>state</i>]
	| <i>year_day_range_list</i><b>=</b>[<i>daytime_range_list</i><b>=</b>]<i>state</i>
	| <i>state</i></pre>
<p>Where</p>
<ul> <li><b>NONE</b> means no definition is made on the year basis;</li> <li>If a definition is made on the year basis, at least one of <i>year_day_range_list</i>, <i>daytime_range_list</i> and <i>state</i> always have to be present;</li> <li>All day long is assumed if <i>daytime_range_list</i> is omitted;</li> <li>Switching the queue to &quot;off&quot; (i.e. disabling it) is assumed if <i>state</i> is omitted;</li> <li>The queue is assumed to be enabled for days neither referenced implicitly (by omitting the <i>year_day_range_list</i>) nor explicitly.</li>
</ul>
<p>The syntactical components are defined as follows:</p>

<pre>	<i>year_day_range_list</i> := 	{<i>yearday</i><b>-</b><i>yearday</i> | <i>yearday</i>},...
	<i>daytime_range_list</i> := 	<i>hour</i>[<b>:</b><i>minute</i>][<b>:</b><i>second</i>]<b>-</b><i>hour</i>[<b>:</b><i>minute</i>][<b>:</b><i>second</i>],...
	<i>state</i> := 	<b>on</b> | <b>off</b> | <b>suspended</b>
	<i>year_day</i> :=	<i>month_day</i><b>.</b><i>month</i><b></b><b>.</b><b></b><i>year</i><b></b>
<b>	</b><i>month_day</i><b> :=	</b><b>1</b><b> | </b><b>2</b><b> | ... | </b><b>31</b><b></b>
<b>	</b><i>month</i><b> :=	</b><b>jan</b><b> | </b><b>feb</b><b> | ... | </b><b>dec</b><b> | </b><b>1</b><b> | </b><b>2</b><b> | ... | </b><b>12</b><b></b>
<b>	</b><i>year</i><b> :=	</b><b>1970</b><b> | </b><b>1971</b><b> | ... | </b><b>2037</b><b></b></pre> <h3>week</h3>
<p>The queue status definition on a day of the week basis. This field generally will specify on which days of the week (and optionally at which times on those days) a queue to which the calendar is attached will change to a certain state. The syntax of the <i>week</i> field is defined as follows:</p>

<pre><i>week</i>:=
	<b>NONE</b> 
	| <i>week_day_range_list</i>[<b>=</b><i>daytime_range_list</i>][<b>=</b><i>state</i>]
	| [<i>week_day_range_list</i><b>=</b>]<i>daytime_range_list</i>[<b>=</b><i>state</i>]
	| [<i>week_day_range_list</i><b>=</b>][<i>daytime_range_list</i><b>=</b>]<i>state</i> ...</pre>
<p>where</p>
<ul> <li>NONE means, no definition is made on the week basis;</li> <li>If a definition is made on the week basis, at least one of <i>week_day_range_list</i>, <i>daytime_range_list</i> and <i>state</i> always have to be present;</li> <li>Every day in the week is assumed if <i>week_day_range_list</i> is omitted;</li> <li>Syntax and semantics of <i>daytime_range_list</i> and <i>state</i> are identical to the definition given for the year field above;</li> <li>The queue is assumed to be enabled for days neither referenced implicitly (by omitting the <i>week_day_range_list</i>) nor explicitly.</li>
</ul>
<p>and where <i>week_day_range_list</i> is defined as</p>

<pre>	<i>week_day_range_list</i> := 	{<i>weekday</i><b>-</b><i>weekday</i> | <i>weekday</i>},...
	<i>week_day</i> := 	<b>mon</b> | <b>tue</b> | <b>wed</b> | <b>thu</b> | <b>fri</b> | <b>sat</b> | <b>sun</b></pre>
<p>With week_day ranges the <i>week_day</i> identifiers must be different.</p> <h2>SEMANTICS</h2>
<p>Successive entries to the <i>year</i> and <i>week</i> fields (separated by blanks) are combined in accordance with the following rule:</p>
<dl> 
<dt>•</dt> 
<dd><b>off</b> areas are overridden by overlapping <b>on</b> and <b>suspended</b> areas and <b>suspended</b> areas are overridden by <b>on</b> areas.</dd>
</dl>
<p>Hence an entry of the form</p>

<pre>	week 	12-18 tue=13-17=on</pre>
<p>means that queues referencing the corresponding calendar are disabled for the entire week from 12.00-18.00, with the exception of Tuesday between 13.00-17.00, when the queues are available.</p>

<ul> <li>Area overriding occurs only within a year/week basis. If a year entry exists for a day, then only the year calendar is taken into account, and no area overriding is done with a possibly conflicting week area.  </li> <li>The second time specification in a <i>daytime_range_list</i> may be before the first one and treated as expected. Thus an entry of the form  <pre>	year 	12.03.2004=12-11=off </pre> <p>causes the queue(s) be disabled on 12.03.2004 from 00:00:00 - 10:59:59 and 12:00:00 - 23:59:59.</p> </li>
</ul> <h2>EXAMPLES</h2>
<p>(The following examples are contained in the directory <i>$SGE_ROOT/util/resources/calendars</i>.)</p>
<ul> <li>Night, weekend and public holiday calendar: <p>On public holidays &quot;night&quot; queues are explicitly enabled. On working days queues are disabled between 6.00 and 20.00. Saturday and Sunday are implicitly handled as enabled times:</p>  <pre>	calendar_name 	night
	year 	1.1.1999,6.1.1999,28.3.1999,30.3.1999-
	31.3.1999,18.5.1999-19.5.1999,3.10.1999,25.12.1999,26
	.12.1999=on
	week 	mon-fri=6-20</pre>  </li> <li>Day calendar: <p>On public holidays &quot;day&quot;-queues are disabled. On working days such queues are closed during the night between 20.00 and 6.00, i.e. the queues are also closed on Monday from 0.00 to 6.00 and on Friday from 20.00 to 24.00. On Saturday and Sunday the queues are disabled.</p>  <pre>	calendar_name 	day
	year 	1.1.1999,6.1.1999,28.3.1999,30.3.1999-
	31.3.1999,18.5.1999-19.5.1999,3.10.1999,25.12.1999,26
	.12.1999
	week 	mon-fri=20-6 sat-sun</pre>  </li> <li>Night, weekend and public holiday calendar with suspension: <p>Essentially the same scenario as the first example but queues are suspended instead of switching them &quot;off&quot;.</p>  <pre>	calendar_name 	night_s
	year 	1.1.1999,6.1.1999,28.3.1999,30.3.1999-
	31.3.1999,18.5.1999-19.5.1999,3.10.1999,25.12.1999,26
	.12.1999=on
	week 	mon-fri=6-20=suspended</pre>  </li> <li>Day calendar with suspension: <p>Essentially the same scenario as the second example, but queues are suspended instead of switching them &quot;off&quot;.</p>  <pre>	calendar_name 	day_s
	year 	1.1.1999,6.1.1999,28.3.1999,30.3.1999-
	31.3.1999,18.5.1999-19.5.1999,3.10.1999,25.12.1999,26
	.12.1999=suspended
	week 	mon-fri=20-6=suspended sat-sun=suspended</pre>  </li> <li>Weekend calendar with suspension, ignoring public holidays: <p>Settings are only done on the week basis, with no settings on the year basis (keyword &quot;NONE&quot;).</p>  <pre>	calendar_name 	weekend_s
	year 	NONE
	week 	sat-sun=suspended</pre>  </li>
</ul> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1), <i>sge__types</i>(1), <i><a href="/docs/linux/man/1-qconf/">qconf</a></i>(1), <i><a href="/docs/linux/man/5-queue_conf/">queue_conf</a></i>(5).</p> <h2>COPYRIGHT</h2>
<p>See <i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1) for a full statement of rights and permissions.</p>

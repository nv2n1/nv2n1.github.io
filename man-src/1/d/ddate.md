---

title: "ddate(1)"
name: "ddate"
section: "1"
letter: "d"
url: "/docs/linux/man/1-ddate/"
description: "ddate – convert Gregorian dates to Discordian dates"
---

<p>ddate – convert Gregorian dates to Discordian dates</p> <h2>SYNOPSIS</h2>
<pre><code>ddate [+format] [date]</code></pre><h2>DESCRIPTION</h2>
<p><b>ddate</b> prints the date in Discordian date format.</p>
<p>If called with no arguments, <b>ddate</b> will get the current system date, convert this to the Discordian date format and print this on the standard output. Alternatively, a Gregorian date may be specified on the command line, in the form of a numerical day, month and year.</p>
<p>If a format string is specified, the Discordian date will be printed in a format specified by the string. This mechanism works similarly to the format string mechanism of <b><a href="/docs/linux/man/1-date/">date</a>(1),</b> only almost completely differently. The fields are:</p>
<dl> 
<dt>%A</dt> 
<dd>Full name of the day of the week (i.e., Sweetmorn)</dd> 
<dt>%a</dt> 
<dd>Abbreviated name of the day of the week (i.e., SM)</dd> 
<dt>%B</dt> 
<dd>Full name of the season (i.e., Chaos)</dd> 
<dt>%b</dt> 
<dd>Abbreviated name of the season (i.e., Chs)</dd> 
<dt>%d</dt> 
<dd>Ordinal number of day in season (i.e., 23)</dd> 
<dt>%e</dt> 
<dd>Cardinal number of day in season (i.e., 23rd)</dd> 
<dt>%H</dt> 
<dd>Name of current Holyday, if any</dd> 
<dt>%N</dt> 
<dd>Magic code to prevent rest of format from being printed unless today is a Holyday.</dd> 
<dt>%n</dt> 
<dd>Newline</dd> 
<dt>%t</dt> 
<dd>Tab</dd> 
<dt>%X</dt> 
<dd>Number of days remaining until X-Day. (Not valid if the SubGenius options are not compiled in.)</dd> 
<dt>%{</dt> 
 
<dt>%}</dt> 
<dd>Used to enclose the part of the string which is to be replaced with the words &quot;St. Tib's Day&quot; if the current day is St. Tib's Day.</dd> 
<dt>%.</dt> 
<dd>Try it and see.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>% ddate
Sweetmorn, Bureaucracy 42, 3161 YOLD</pre>
<pre>% ddate +'Today is %{%A, the %e of %B%}, %Y. %N%nCelebrate %H'
Today is Sweetmorn, the 42nd of Bureaucracy, 3161.</pre>
<pre>% ddate +&quot;It's %{%A, the %e of %B%}, %Y. %N%nCelebrate %H&quot; 26 9 1995
It's Prickle-Prickle, the 50th of Bureaucracy, 3161.
Celebrate Bureflux</pre>
<pre>% ddate +&quot;Today's %{%A, the %e of %B%}, %Y. %N%nCelebrate %H&quot; 29 2 1996
Today's St. Tib's Day, 3162.
</pre> <h2>BUGS</h2>
<p><b><a href="/docs/linux/man/1-ddate/">ddate</a>(1)</b> will produce undefined behavior if asked to produce the date for St. Tib's day and its format string does not contain the St. Tib's Day delimiters %{ and %}.</p>
 <h2>NOTE</h2>
<p>After `X-Day' passed without incident, the Church of the SubGenius declared that it had got the year upside down - X-Day is actually in 8661 AD rather than 1998 AD. Thus, the True X-Day is Cfn 40, 9827.</p>
 <h2>AUTHOR</h2>
<p>Original program by Druel the Chaotic aka Jeremy Johnson (mpython@gnu.ai.mit.edu) <br/> Major rewrite by Lee H:. O:. Smith, KYTP, aka Andrew Bulhak (acb@dev.null.org) <br/> Gregorian B.C.E. dates fixed by Chaplain Nyan the Wiser, aka Dan Dart (ntw@dandart.co.uk) <br/> Five tons of flax.</p>
 <h2>DISTRIBUTION POLICY</h2>
<p>Public domain. All rites reversed.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-date/">date</a>(1), <br/> http://www.subgenius.com/ <br/> Malaclypse the Younger, <i>Principia Discordia, Or How I Found Goddess And What I Did To Her When I Found Her</i></p>
 <h2>AVAILABILITY</h2>
<p>The ddate command is available from https://github.com/bo0ts/ddate.</p>

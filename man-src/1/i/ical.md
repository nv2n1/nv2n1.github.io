---

title: "ical(1)"
name: "ical"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ical/"
description: "ical – A Hijri/Islamic calendar (and converter)"
---

<p>ical – A Hijri/Islamic calendar (and converter)</p> <h2>SYNOPSIS</h2>
<pre><code>ical [--gregorian yyyymmdd] [--hijri yyyymmdd] [--umm_alqura] [--fixed_view] [--dual] [--help]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ical</b> program is a Hijri/Islamic calendar displayer. It utilizes and includes a Gregorian to Hijri (and vice-versa) date converter. The application uses and offers multiple calculation methods with not all of them agreeing at all times. The reason for this multiplicity is due to not having one agreed upon method and so various entities develop and advocate their calculations.</p>
<p><b>ical</b> is able to comprehend and calculate both pre-epoch or pre-Hijrah, denoted as &quot;B.H&quot;, as well as post-epoch or post-Hijrah, denoted as &quot;A.H&quot;, dates. <b>ical</b> also utilizes Gregorian's pre-epoch &quot;B.C&quot; and post-epoch &quot;A.D&quot; dates and notes them per its output. When entering pre-epoch years, negative numbers ought to be utilized.</p>
<p><b>ical</b> when run without any command-line options uses the host machine's Gregorian date and converts it to Hijri to display that month's view. Entries enclosed by [] denote exact day specified.</p> <h2>OPTIONS</h2>
<p><b>ical</b> follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of all options is noted below:</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options</dd> 
<dt><b>-g, --gregorian <i>yyyymmdd</i></b></dt> 
<dd>Specify the Gregorian date to be converted where 'y' stands for year, 'm' for month and 'd' for day</dd> 
<dt><b>-hi, --hijri <i>yyyymmdd</i></b></dt> 
<dd>Specify the Hijri date to be converted where 'y' stands for year, 'm' for month and 'd' for day</dd> 
<dt><b>-u, --umm_alqura</b></dt> 
<dd>Specify to use the Umm Al-Qura calculation method (used mostly in Saudi Arabia)</dd> 
<dt><b>-f, --fixed_view</b></dt> 
<dd>Show a fixed week view (ie. start on Sun and end on Sat) else default to showing the preferred week view of the resulting calendar (Gregorian starts on Sunday, Hijri starts on Saturday)</dd> 
<dt><b>-d, --dual</b></dt> 
<dd>Show both conversion from and to calendar months simultaneously</dd>
</dl> <h2>BACKGROUND</h2>
<p>The Hijri calendar is used in most of the Arab world and is the symbolic calendar of the Islamic faithed worldwide. This calendar is known as the &quot;Hijri&quot; (based on the word &quot;Hijrah&quot; - denoting migration in Arabic) to signal Prophet Mohammed's (PBUH) migration from Makkah to Medinah on Thursday, July 15, 622 AD (Julian).</p>
<p>The Islamic Hijri calendar is strictly lunar (ie. moon-based) with twelve lunar months which do not correspond or track their solar counterparts (the Gregorian calendar is a solar or sun-based calendar). Lunar years and thus Hijri years are, on average, about 354 days long resulting in a Hijri year being roughly about 11 days shorter than its Gregorian counterpart.</p>
<p>There is much discussion and confusion regarding how best to track the Hijri calendar. A great deal of that confusion is based on the fact that many relay on a human moon sighting to denote the start (or end) of a month (each month of the Hijri calendar starts when a new moon's crescent is observed or is made visible at sunset) as opposed to using an empirical mathematic certainty. The methods presented in this application and its underlying ITL library are strictly arithmetic in nature and do NOT take moon-phases into consideration (in short, observational approximation is not used).</p> <h2>LIMITATIONS</h2>
<p>There is currently no Umm Al-Qura support.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs on the web using http://bugs.arabeyes.org</p> <h2>AUTHOR</h2>
<p>Written by Nadim Shaikli as part of the Arabeyes.org project.</p> <h2>COPYRIGHT</h2>
<p><b>ical</b> is subject to the GNU General Public License (GPL). <br/> Copyright © 2005, Arabeyes, Nadim Shaikli.</p> <h2>SEE ALSO</h2>
<p>The ITL (Islamic Tools Library). It is the underlying requirement for <b>ical</b> to function. The ITL library was created and is hosted at <b>www.arabeyes.org</b>.</p>

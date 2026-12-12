---

title: "ipraytime(1)"
name: "ipraytime"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ipraytime/"
description: "ipraytime – An Islamic Prayer Times Calculator"
---

<p> ipraytime &#8211; An Islamic Prayer Times Calculator</p>
<h2>SYNOPSIS</h2>
<p> <code>ipraytime</code> [<code>--date</code> yyyymmdd<i>]</i> [<code>--latitude</code> real_num<i>]</i> [<code>--longitude</code> real_num<i>]</i> [<code>--utcdiff</code> real_num<i>]</i> [<code>--method</code> int_num<i>]</i> [<code>--ishaangle</code> real_num<i>]</i> [<code>--fajrangle</code> real_num<i>]</i> [<code>--dst</code> int_num<i>]</i> [<code>--dst-start</code> yyyymmdd<i>]</i> [<code>--dst-end</code> yyyymmdd<i>]</i> [<code>--round</code> int_num<i>]</i> [<code>--extreme</code> int_num<i>]</i> [<code>--sea-level</code> int_num<i>]</i> [<code>--month</code> [int_num]<i>]</i> [<code>--year</code> [int_num]<i>]</i> [<code>--file</code> pref_file<i>]</i> [<code>--end</code>] [<code>--brief</code>] [<code>--help</code>]</p>
<h2>DESCRIPTION</h2>
<p> The <code>ipraytime</code> program is a generator of Islamic prayer time schedules for any given location. <code>ipraytime</code> also calculates the appropriate Qibla direction (heading towards the Kabaa) based on the given location. <code>ipraytime</code> in its single day format is also capable of calculating Imsaak times (ie. the times when one is to start fasting). <code>ipraytime</code> is also capable of generating a schedule for an entire month or year based on command-line arguments. The program is also able to print the schedules for the rest of the current month so as to skip days that have already passed. <code>ipraytime</code> also has a minimalistic option to simply show a one liner of the prayer times in its single day format. </p>
<p> <code>ipraytime</code> has multiple ways of conveying info and settings to it. The order of precedence (from highest to lowest) is, the command-line followed by the environment variable setting (IPT_DATA) to the data being presented in <code>ipraytime</code>&#8216;s RC file (<i>~/.iprayrc</i>) in one&#8217;s home directory. If none of the above is found, <code>ipraytime</code> defaults to using Makkah&#8217;s location with the host machine&#8217;s current date settings.</p>
<h2>OPTIONS</h2>
<p> <code>ipraytime</code> follows the usual GNU command line syntax, with long options starting with two dashes (`-&#8216;). A summary of all options is noted below:</p>
<dl>
<dt><code>-h, --help</code></dt>
<dd> Show summary of options</dd>
<dt><code>-d, --date </code><i>yyyymmdd</i></dt>
<dd> Specify the Gregorian date to use where `y&#8217; stands for year, `m&#8217; for month and `d&#8217; for day</dd>
<dt><code>-lat, --latitude </code><i>real_num</i></dt>
<dd> Specify the latitude setting to use during calculations. The value could be any real number</dd>
<dt><code>-lon, --longitude </code><i>real_num</i></dt>
<dd> Specify the longitude setting to use during calculations. The value could be any real number</dd>
<dt><code>-sea, --sea-level </code><i>real_num</i></dt>
<dd> Specify height above Sea level (in meters)</dd>
<dt><code>-u, --utcdiff </code><i>real_num</i></dt>
<dd> Specify the difference between the specified timezone and that of GMT/UTC. The value could be any real number</dd>
<dt><code>-a, --anglemethod </code><i>[int_num]</i></dt>
<dd> Specify which angle method calculation to use. The angle methods that are currently supported by <i>ipraytime</i> are,</dd>
<dl>
<dl>
<dt><code>1</code></dt>
<dd> Egyptian General Authority of Survey<br/>
&nbsp;&nbsp;Fajr/Isha Angle&nbsp;&nbsp;&nbsp;: 20/18<br/>
&nbsp;&nbsp;Used in&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;: Africa, Indonesia, Iraq,&nbsp;<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Jordan, Lebanon, Malaysia,<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Singapore, Syria,<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Parts of the USA</dd>
<dt><code>2</code></dt>
<dd> University of Islamic Sciences, Karachi (Shaf&#8217;i)<br/>
&nbsp;&nbsp;Fajr/Isha Angle&nbsp;&nbsp;&nbsp;: 18/18<br/>
&nbsp;&nbsp;Used in&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;: Iran, Kuwait,<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Parts of Europe</dd>
<dt><code>3</code></dt>
<dd> University of Islamic Sciences, Karachi (Hanafi)<br/>
&nbsp;&nbsp;Fajr/Isha Angle&nbsp;&nbsp;&nbsp;: 18/18<br/>
&nbsp;&nbsp;Used in&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;: Afghanistan, Bangladesh,<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;India</dd>
<dt><code>4</code></dt>
<dd> Islamic Society of North America<br/>
&nbsp;&nbsp;Fajr/Isha&nbsp;&nbsp;Angle&nbsp;&nbsp;: 15/15<br/>
&nbsp;&nbsp;Used in&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;: Canada, Parts of UK,<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Parts of USA</dd>
<dt><code>5</code></dt>
<dd> Muslim World League (MWL)<br/>
&nbsp;&nbsp;Fajr/Isha&nbsp;&nbsp;Angle&nbsp;&nbsp;: 18/17<br/>
&nbsp;&nbsp;Used in&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;: Parts of Europe,<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Far East, Parts of USA</dd>
<dt><code>6</code></dt>
<dd> Umm Al-Qurra University<br/>
&nbsp;&nbsp;Fajr/Isha Angl e&nbsp;&nbsp;: 19/0<br/>
&nbsp;&nbsp;Isha Interval&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;: 90 minutes from Al-Maghrib<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;prayer but set to 120<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;during Ramadan.<br/>
&nbsp;&nbsp;Used in&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;: Saudi Arabia</dd>
<dt><code>7</code></dt>
<dd> Fixed Isha Angle Interval (always 90)<br/>
&nbsp;&nbsp;Fajr/Isha Angle&nbsp;&nbsp;&nbsp;: 19.5/0<br/>
&nbsp;&nbsp;Isha Interval&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;: 90 minutes from Al-Maghrib<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;prayer<br/>
&nbsp;&nbsp;Used in&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;: Bahrain, Oman, Qatar, UAE</dd>
<dt><code>8</code></dt>
<dd> Egyptian General Authority of Survey (Egypt)<br/>
&nbsp;&nbsp;Fajr/Isha Angle&nbsp;&nbsp;&nbsp;: 19.5/17.5<br/>
&nbsp;&nbsp;Used in&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;: Egypt</dd></dl>
</dl>
<dt><code>-fa, --fajrangle </code><i>[real_num]</i></dt>
<dd> Specify which angle to use for Fajr. Will override the one set by the &#8211;anglemethod.</dd>
<dt><code>-ia, --ishaangle </code><i>[real_num]</i></dt>
<dd> Specify which angle to use for Isha. Will override the one set by the &#8211;anglemethod.</dd>
<dt><code>-s, --dst </code><i>[int_num]</i></dt>
<dd> By default, <code>ipraytime</code> uses the host&#8217;s machine timezone information to determine whether daylight saving time is in effect or not. If this information is unavailable or not accurate, this option provides the means to explicitly set the DST status. Set this to 0 to completely disable daylight saving time. Set it to 1 to always add one hour to the computed prayer times.</dd></dl>
<p> <code>-ss, --dst-start </code><i>yyyymmdd</i><br/>
 <code>-se, --dst-end </code><i>yyyymmdd</i> </p>
<dl>
<dd> Specify a range of dates where day light saving time is in effect for your location. For example:</dd></dl>
<dl>
<dl>
<dt>ipraytime &#8211;dst-start 20040328 &#8211;dst-end 20041029</dt>
</dl>
</dl>
<dl>
<dt><code>-m, --month </code><i>[int_num]</i></dt>
<dd> Specify to print either current month&#8217;s schedule or the passed-in value&#8217;s month schedule.</dd>
<dt><code>-y, --year </code><i>[int_num]</i></dt>
<dd> Specify to print either current year&#8217;s schedule or the passed-in value&#8217;s year schedule.</dd>
<dt><code>-f, --file </code><i>pref_file</i></dt>
<dd> Specify filename to load which contains user&#8217;s settings and preferences.</dd>
<dt><code>-e, --end</code></dt>
<dd> Specify to continue with schedule printing until the end of specified month.</dd>
<dt><code>-b, --brief</code></dt>
<dd> Specify to print a brief one-liner output for single day mode.</dd>
<dt><code>-h12, --regular-hour</code></dt>
<dd> Display the prayer times in regular time instead of military time.</dd>
<dt><code>-r, --round </code><i>[int_num]</i></dt>
<dd> Specify a method for rounding seconds. The supported methods are,</dd>
<dl>
<dl>
<dt><code>0</code></dt>
<dd> No Rounding. Completely ignore the computed seconds value.</dd>
<dt><code>1</code></dt>
<dd> Regular Rounding. If seconds are equal to 30 or above, add 1 minute.</dd>
<dt><code>2</code></dt>
<dd> Special Rounding. Similar to regular rounding but we always round down for Shurooq and Imsaak times. (This is the default method)</dd>
<dt><code>3</code></dt>
<dd> Aggressive Rounding. Similar to Special Rounding but we add 1 minute if the seconds value are equal to 1 second or more.</dd></dl>
</dl>
<dt><code>-x, --extreme </code><i>[int_num]</i></dt>
<dd> Specify a method for prayer times calculations at high (49+) or extreme (66+) latitudes. Prayer times calculations relies heavily on astronomical events. At these latitudes some of those events do not occur at all, or are impossible to precisely calculate using conventional means. For example, at certain locations the sun never moves below the horizon to the position of the amount of Fajr angle degrees specified, therefore there will be no real Fajr time at that location. The supported extreme methods are:</dd>
<dl>
<dd>
<p> <code>Note:</code> Methods that have the <code>If Invalid</code> keyword are applied only when <code>ipraytime</code> is unable to calculate these times. Methods that have the <code>Always</code> keyword are applied always.</p>
</dd><dl>
<dt><code>0</code></dt>
<dd> None. If unable to calculate, leave as 99:99</dd>
<dt><code>1</code></dt>
<dd> Nearest Latitude (Aqrab Al-Bilaad): All prayers [Always]</dd>
<dt><code>2</code></dt>
<dd> Nearest Latitude (Aqrab Al-Bilaad): Fajr and Isha [Always]</dd>
<dt><code>3</code></dt>
<dd> Nearest Latitude (Aqrab Al-Bilaad): All prayers [If Invalid]</dd>
<dt><code>4</code></dt>
<dd> Nearest Good Day (Aqrab Al-Ayyam): All prayers [Always]</dd>
<dt><code>5</code></dt>
<dd> Nearest Good Day (Aqrab Al-Ayyam): All prayers [If Invalid] (This is the default method)</dd></dl>
<p> <code>Note: </code> All the extreme methods following below do not have a proof in traditional Shari&#8217;a (Fiqh) resources. These methods were introduced by modern day Muslim scholars and scientists for practical reasons only.</p>
<dl>
<dt><code>6</code></dt>
<dd> Seventh of Night: Fajr and Isha [Always]</dd>
<dt><code>7</code></dt>
<dd> Seventh of Night: Fajr and Isha [If Invalid]</dd>
<dt><code>8</code></dt>
<dd> Seventh of Day: Fajr and Isha [Always]</dd>
<dt><code>9</code></dt>
<dd> Seventh of Day: Fajr and Isha [If Invalid]</dd>
<dt><code>10</code></dt>
<dd> Half of the Night: Fajr and Isha [Always]</dd>
<dt><code>11</code></dt>
<dd> Half of the Night: Fajr and Isha [If Invalid]</dd></dl>
<p> <code>Note: </code> To use the next two methods, you will need to specify <code>FajrInterval</code> and <code>IshaInterval</code> in your configuration file.</p>
<dl>
<dt><code>12</code></dt>
<dd> Minutes from Shorooq/Maghrib: Fajr and Isha [Always]</dd>
<dt><code>13</code></dt>
<dd> Minutes from Shorooq/Maghrib: Fajr and Isha [If invalid]</dd></dl>
</dl>
</dl>
<h2>CONFIGURATION</h2>
<p> <code>ipraytime</code> is capable of loading settings from a configuration file (<i>~/.iprayrc</i>). The default location of the configuration file can be changed using the &#8211;file option. The content of the file should be in the following syntax, `variable_string: value&#8217;. See the EXAMPLES section for usage examples. Below is a list of all supported settings which can be used in the configuration file:</p>
<h3>Location Settings</h3>
<dl>
<dt><code>City</code></dt>
<dd> Specifies an informational city name string to be displayed for reference</dd>
<dt><code>Latitude</code></dt>
<dd> Specify the latitude setting to use during calculations. The value could be any real number</dd>
<dt><code>Longitude</code></dt>
<dd> Specify the longitude setting to use during calculations. The value could be any real number</dd>
<dt><code>UTC</code></dt>
<dd> Specify the difference between the specified timezone and that of GMT/UTC. The value could be any real number</dd>
<dt><code>SeaLevel</code></dt>
<dd> Specify height above Sea level (in meters)</dd>
<dt><code>Pressure</code></dt>
<dd> Specify the atmospheric pressure in millibars. The default value is 1010.</dd>
<dt><code>Temperature</code></dt>
<dd> Specify the temperature in Celsius degree. The default value is 10.</dd></dl>
<h3>Calculation Method Settings</h3>
<dl>
<dt><code>AngleMethod</code></dt>
<dd> Specify which angle method calculation to use. The value needs to be a positive integer of one of the supported methods. See the &#8211;anglemethod option for more information.</dd>
<dt><code>Mathhab</code></dt>
<dd> Specify which mathhab to use in one&#8217;s calculations. The current supported value are 1 for Shaf&#8217;i and 2 for Hanafi</dd>
<dt><code>OffsetList</code></dt>
<dd> Specify a list of values in minutes to add or subtract any amount of minutes from the daily computed prayer times. For example, If you want to add 30 seconds to Maghrib and subtract 2 minutes from Isha, you will set this option to `0 0 0 0 0.5 -2&#8242;.</dd>
<dt><code>FajrAngle</code></dt>
<dd> Specify the fajr angle to use during calculations. Will override the values of the specified method.</dd>
<dt><code>IshaAngle</code></dt>
<dd> Specify the isha angle to use during calculations. Will override the values of the specified method.</dd>
<dt><code>ImsaakAngle</code></dt>
<dd> Specify imsaak and fajr angle difference. The default value is 1.5 degrees.</dd>
<dt><code>FajrInterval</code></dt>
<dd> Specify the number of minutes between fajr and shorooq. This should be a positive integer.</dd>
<dt><code>IshaInterval</code></dt>
<dd> Specify the number of minutes between Isha and Maghrib. This should be a positive integer.</dd>
<dt><code>ImsaakInterval</code></dt>
<dd> Specify a difference in minutes between imsaak and fajr. The default Imsaak interval from fajr is 10 minutes if the FajrInterval is set.</dd>
<dt><code>ExtremeMethod</code></dt>
<dd> Specify which method to use for high and extreme latitudes. The value needs to be an integer of one of the supported extreme methods. See descriptions of the &#8211;extreme option for a list of the supported methods.</dd>
<dt><code>NearestLatitude</code></dt>
<dd> Specify the latitude Used for the `Nearest Latitude&#8217; extreme methods. The default is at 48.5 degrees.</dd>
<dt><code>RoundMethod</code></dt>
<dd> Specify which method to use for rounding seconds. The value needs to be an integer of one of the supported rounding methods. See the &#8211;round option for a list of the supported methods.</dd></dl>
<h3>Daylight Saving Time Settings</h3>
<dl>
<dt><code>DST</code></dt>
<dd> Specify the current DST status. Set this to 0 to completely disable daylight saving time. Or set it to 1 to always add one hour to the computed prayer times. See the &#8211;dst option for more information.</dd>
<dt><code>DST-Start</code></dt>
<dd> Specify the start date when daylight saving time adjustment is in effect for your location. This value should be a valid date in yyyymmdd form</dd>
<dt><code>DST-End</code></dt>
<dd> Specify the date when daylight saving time adjustment period ends. This value should be a valid date in yyyymmdd form</dd></dl>
<h3>Display Settings</h3>
<dl>
<dt><code>HourFormat</code></dt>
<dd> Specify a time format for displaying the prayer times. The value should be 12 (regular time) or 24 (military time)</dd></dl>
<h2>ENVIRONMENT</h2>
<dl>
<dt><code>IPT_DATA</code></dt>
<dd> One means to pass-in the various required settings is via this variable. The format of the variable needs to be &quot;LocationName Latitude Longitude UTCdiff AngleMethodNumber&quot;. For instance, setenv IPT_DATA &quot;Dubai 25.25 55.3 4 2&quot;</dd></dl>
<h2>FILES</h2>
<p> <i>~/.iprayrc</i> User configuration file.</p>
<h2>EXAMPLES</h2>
<dl>
<dt>A sample (<code>~/.iprayrc</code>) showing how options are set:</dt>
<dd>
<pre>
City: Brussels, Belguim
Latitude: 50.8333
Longitude: 4.3333
UTC: 1
AngleMethod: 2
Mathhab: 1
OffsetList: 0 0 1 2.21 3 -1
</pre>
</dd><dt>Examples of using the command line options:</dt>
<dd>
<pre>
ipraytime -y 2007
ipraytime -lat 29.5000 -lon 47.7500 -u 3 --anglemethod 2 -d 20071229 -h12
</pre>
</dd></dl>
<h2>REPORTING BUGS</h2>
<p> Report bugs on the web using <a rel="nofollow" href="http://bugs.arabeyes.org">http://bugs.arabeyes.org</a></p>
<h2>AUTHORS</h2>
<p> Written by Nadim Shaikli and Thamer Mahmoud. Part of the Arabeyes.org project.</p>
<h2>COPYRIGHT</h2>
<p> <code>ipraytime</code> is subject to the GNU General Public License (GPL).<br/>
 Copyright &#169; 2005, Arabeyes, Nadim Shaikli.</p>
<h2>SEE ALSO</h2>
<p> The ITL library (libitl) from the Islamic Tools and Libraries project. It is the underlying requirement for <code>ipraytime</code> to function. The ITL library was created and is hosted at <code><a rel="nofollow" href="http://www.arabeyes.org">www.arabeyes.org</a></code>. </p>

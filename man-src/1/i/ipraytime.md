---

title: "ipraytime(1)"
name: "ipraytime"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ipraytime/"
description: "ipraytime – An Islamic Prayer Times Calculator"
---

<p>ipraytime – An Islamic Prayer Times Calculator</p> <h2>SYNOPSIS</h2>
<pre><code>ipraytime [--date yyyymmdd] [--latitude real_num] [--longitude real_num] [--utcdiff real_num] [--method int_num] [--ishaangle real_num] [--fajrangle real_num] [--dst int_num] [--dst-start yyyymmdd] [--dst-end yyyymmdd] [--round int_num] [--extreme int_num] [--sea-level int_num] [--month [int_num]] [--year [int_num]] [--file pref_file] [--end] [--brief] [--help]</code></pre><h2>DESCRIPTION</h2>
<p><b>ipraytime</b> is a generator of Islamic prayer times for any given location. It is capable of generating daily, monthly, and yearly schedules based on user specified settings. In its single day output format, it can calculate the appropriate Qibla direction (heading towards the Kabaa) and Imsaak time (the time when one is to start fasting). <b>ipraytime</b> also has a minimalistic option to show a brief one-liner showing prayer times for a single day.</p>
<p><b>ipraytime</b> is configured using a file in the user's home directory (<i>~/.iprayrc</i>). For configuration and usage samples, see the <b>EXAMPLES</b> section below. It is also possible to specify settings using an environment variable (IPT_DATA) or through passing arguments to the command line (which takes precedent over all other settings). If none of the above is found, <b>ipraytime</b> defaults to using Makkah's location with the host machine's current date settings.</p> <h2>OPTIONS</h2>
<p>A summary of all command-line arguments and configuration options are noted below:</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-d, --date <i>yyyymmdd</i></b></dt> 
<dd>Specify the Gregorian date to use where `y' stands for year, `m' for month and `d' for day.</dd> 
<dt><b>-lat, --latitude <i>real_num</i></b></dt> 
<dd>Specify the latitude setting to use during calculations. The value could be any real number.</dd> 
<dt><b>-lon, --longitude <i>real_num</i></b></dt> 
<dd>Specify the longitude setting to use during calculations. The value could be any real number.</dd> 
<dt><b>-sea, --sea-level <i>real_num</i></b></dt> 
<dd>Specify height above Sea level (in meters).</dd> 
<dt><b>-u, --utcdiff <i>real_num</i></b></dt> 
<dd>Specify the difference between the specified timezone and that of GMT/UTC. The value could be any real number.</dd> 
<dt><b>-a, --anglemethod <i>[int_num]</i></b></dt> 
<dd>Specify which angle method calculation to use. The angle methods that are currently supported by <i>ipraytime</i> are,</dd>
</dl> <dl> 
<dt><b>1</b></dt> 
<dd>Egyptian General Authority of Survey <br/> Fajr/Isha Angle : 20/18 <br/> Used in : Africa, Indonesia, Iraq, <br/> Jordan, Lebanon, Malaysia, <br/> Singapore, Syria, <br/> Parts of the USA</dd> 
<dt><b>2</b></dt> 
<dd>University of Islamic Sciences, Karachi (Shaf'i) <br/> Fajr/Isha Angle : 18/18 <br/> Used in : Iran, Kuwait, <br/> Parts of Europe</dd> 
<dt><b>3</b></dt> 
<dd>University of Islamic Sciences, Karachi (Hanafi) <br/> Fajr/Isha Angle : 18/18 <br/> Used in : Afghanistan, Bangladesh, <br/> India</dd> 
<dt><b>4</b></dt> 
<dd>Islamic Society of North America <br/> Fajr/Isha Angle : 15/15 <br/> Used in : Canada, Parts of UK, <br/> Parts of USA</dd> 
<dt><b>5</b></dt> 
<dd>Muslim World League (MWL) <br/> Fajr/Isha Angle : 18/17 <br/> Used in : Parts of Europe, <br/> Far East, Parts of USA</dd> 
<dt><b>6</b></dt> 
<dd>Umm Al-Qurra University <br/> Fajr/Isha Angl e : 19/0 <br/> Isha Interval : 90 minutes from Al-Maghrib <br/> prayer but set to 120 <br/> during Ramadan. <br/> Used in : Saudi Arabia</dd> 
<dt><b>7</b></dt> 
<dd>Fixed Isha Angle Interval (always 90) <br/> Fajr/Isha Angle : 19.5/0 <br/> Isha Interval : 90 minutes from Al-Maghrib <br/> prayer <br/> Used in : Bahrain, Oman, Qatar, UAE</dd> 
<dt><b>8</b></dt> 
<dd>Egyptian General Authority of Survey (Egypt) <br/> Fajr/Isha Angle : 19.5/17.5 <br/> Used in : Egypt</dd> 
<dt><b>9</b></dt> 
<dd>Om Al-Qurra University (Ramadan) <br/> Fajr/Isha Angle : 19/0 <br/> Isha Interval : 120 minutes from Al-Maghrib <br/> prayer <br/> Used in : Saudi Arabia (during Ramadan)</dd> 
<dt><b>10</b></dt> 
<dd>Moonsighting Committee Worldwide (MWC) <br/> Fajr/Isha Angle : 18/18 (used for comparison) <br/> Fajr and Isha calculated with different values based on the season <br/> Used in : parts of the United States, parts of the UK</dd> 
<dt><b>11</b></dt> 
<dd>Morocco Awqaf Ministry <br/> Fajr/Isha Angle : 19/17 <br/> Zuhr Offset : 5 min <br/> Maghrib Offset : 5 min <br/> Used in : Morocco</dd>
</dl> <dl> 
<dt><b>-fa, --fajrangle <i>[real_num]</i></b></dt> 
<dd>Specify which angle to use for Fajr. Will override the one set by the --anglemethod.</dd> 
<dt><b>-ia, --ishaangle <i>[real_num]</i></b></dt> 
<dd>Specify which angle to use for Isha. Will override the one set by the --anglemethod.</dd> 
<dt><b>-s, --dst <i>[int_num]</i></b></dt> 
<dd>By default, <b>ipraytime</b> uses the host's machine timezone information to determine whether daylight saving time is in effect or not. If this information is unavailable or not accurate, this option provides the means to explicitly set the DST status. Set this to 0 to completely disable daylight saving time. Set it to 1 to always add one hour to the computed prayer times.</dd>
</dl>
<p><b>-ss, --dst-start <i>yyyymmdd</i></b> <br/> <b>-se, --dst-end <i>yyyymmdd</i></b> <br/>
</p>
<p>Specify a range of dates where day light saving time is in effect for your location. For example:</p> <dl> 
<dt>ipraytime --dst-start 20040328 --dst-end 20041029</dt> 

</dl> <dl> 
<dt><b>-m, --month <i>[int_num]</i></b></dt> 
<dd>Specify to print either current month's schedule or the passed-in value's month schedule.</dd> 
<dt><b>-y, --year <i>[int_num]</i></b></dt> 
<dd>Specify to print either current year's schedule or the passed-in value's year schedule.</dd> 
<dt><b>-f, --file <i>pref_file</i></b></dt> 
<dd>Specify filename to load which contains user's settings and preferences.</dd> 
<dt><b>-e, --end</b></dt> 
<dd>Specify to continue with schedule printing until the end of specified month.</dd> 
<dt><b>-b, --brief</b></dt> 
<dd>Specify to print a brief one-liner output for single day mode.</dd> 
<dt><b>-h12, --regular-hour</b></dt> 
<dd>Display the prayer times in regular time instead of military time.</dd> 
<dt><b>-r, --round <i>[int_num]</i></b></dt> 
<dd>Specify a method for rounding seconds. The supported methods are,</dd>
</dl> <dl> 
<dt><b>0</b></dt> 
<dd>No Rounding. Completely ignore the computed seconds value.</dd> 
<dt><b>1</b></dt> 
<dd>Regular Rounding. If seconds are equal to 30 or above, add 1 minute.</dd> 
<dt><b>2</b></dt> 
<dd>Special Rounding. Similar to regular rounding but we always round down for Shurooq and Imsaak times. (This is the default method).</dd> 
<dt><b>3</b></dt> 
<dd>Aggressive Rounding. Similar to Special Rounding but we add 1 minute if the seconds value are equal to 1 second or more.</dd>
</dl> <dl> 
<dt><b>-x, --extreme <i>[int_num]</i></b></dt> 
<dd>Specify a method for prayer times calculations at high (49+) or extreme (66+) latitudes. Prayer times calculations relies heavily on astronomical events. At these latitudes some of those events do not occur at all, or are impossible to precisely calculate using conventional means. For example, at certain locations the sun never moves below the horizon to the position of the amount of Fajr angle degrees specified, therefore there will be no real Fajr time at that location. The supported extreme methods are:</dd>
</dl> <p><b>Note:</b> Methods that have the <b>If Invalid</b> keyword are applied only when <b>ipraytime</b> is unable to calculate these times. Methods that have the <b>Always</b> keyword are applied always.</p>
<dl> 
<dt><b>0</b></dt> 
<dd>None. If unable to calculate, leave as 99:99</dd> 
<dt><b>1</b></dt> 
<dd>Nearest Latitude (Aqrab Al-Bilaad): All prayers [Always]</dd> 
<dt><b>2</b></dt> 
<dd>Nearest Latitude (Aqrab Al-Bilaad): Fajr and Isha [Always]</dd> 
<dt><b>3</b></dt> 
<dd>Nearest Latitude (Aqrab Al-Bilaad): All prayers [If Invalid]</dd> 
<dt><b>4</b></dt> 
<dd>Nearest Good Day (Aqrab Al-Ayyam): All prayers [Always]</dd> 
<dt><b>5</b></dt> 
<dd>Nearest Good Day (Aqrab Al-Ayyam): All prayers [If Invalid] (This is the default method)</dd>
</dl>
<p><b>Note:</b> All the extreme methods following below do not have a proof in traditional Shari'a (Fiqh) resources. These methods were introduced by modern day Muslim scholars and scientists for practical reasons only.</p>
<dl> 
<dt><b>6</b></dt> 
<dd>Seventh of Night: Fajr and Isha [Always]</dd> 
<dt><b>7</b></dt> 
<dd>Seventh of Night: Fajr and Isha [If Invalid]</dd> 
<dt><b>8</b></dt> 
<dd>Seventh of Day: Fajr and Isha [Always]</dd> 
<dt><b>9</b></dt> 
<dd>Seventh of Day: Fajr and Isha [If Invalid]</dd> 
<dt><b>10</b></dt> 
<dd>Half of the Night: Fajr and Isha [Always]</dd> 
<dt><b>11</b></dt> 
<dd>Half of the Night: Fajr and Isha [If Invalid]</dd>
</dl>
<p><b>Note:</b> To use the next two methods, you will need to specify <b>FajrInterval</b> and <b>IshaInterval</b> in your configuration file.</p>
<dl> 
<dt><b>12</b></dt> 
<dd>Minutes from Shorooq/Maghrib: Fajr and Isha [Always]</dd> 
<dt><b>13</b></dt> 
<dd>Minutes from Shorooq/Maghrib: Fajr and Isha [If invalid]</dd> 
<dt><b>14</b></dt> 
<dd>Nearest Good Day: Fajr and Ishaa if either is invalid</dd> 
<dt><b>15</b></dt> 
<dd>Angle based: Fajr and Ishaa if invalid</dd>
</dl> <h2>CONFIGURATION</h2>
<p><b>ipraytime</b> is capable of loading settings from a configuration file (<i>~/.iprayrc</i>). The default location of the configuration file can be changed using the --file option. The content of the file should be in the following syntax `variable_string: value'. See the <b>EXAMPLES</b> section for usage examples. Below is a list of all the supported settings which can be used in the configuration file:</p> <h3>Location Settings</h3>
<dl> 
<dt><b>City</b></dt> 
<dd>Specifies an informational city name string to be displayed for reference.</dd> 
<dt><b>Latitude</b></dt> 
<dd>Specify the latitude setting to use during calculations. The value could be any real number.</dd> 
<dt><b>Longitude</b></dt> 
<dd>Specify the longitude setting to use during calculations. The value could be any real number.</dd> 
<dt><b>UTC</b></dt> 
<dd>Specify the difference between the specified timezone and that of GMT/UTC. The value could be any real number.</dd> 
<dt><b>SeaLevel</b></dt> 
<dd>Specify height above Sea level (in meters).</dd> 
<dt><b>Pressure</b></dt> 
<dd>Specify the atmospheric pressure in millibars. The default value is 1010.</dd> 
<dt><b>Temperature</b></dt> 
<dd>Specify the temperature in Celsius degree. The default value is 10.</dd>
</dl> <h3>Calculation Method Settings</h3>
<dl> 
<dt><b>AngleMethod</b></dt> 
<dd>Specify which angle method calculation to use. The value needs to be a positive integer of one of the supported methods. See the --anglemethod option for more information.</dd> 
<dt><b>Mathhab</b></dt> 
<dd>Specify which mathhab to use in one's calculations. The current supported value are 1 for Shaf'i and 2 for Hanafi.</dd> 
<dt><b>OffsetList</b></dt> 
<dd>Specify a list of values in minutes to add or subtract any amount of minutes from the daily computed prayer times. For example, If you want to add 30 seconds to Maghrib and subtract 2 minutes from Isha, you will set this option to `0 0 0 0 0.5 -2'.</dd> 
<dt><b>FajrAngle</b></dt> 
<dd>Specify the fajr angle to use during calculations. Will override the values of the specified method.</dd> 
<dt><b>IshaAngle</b></dt> 
<dd>Specify the isha angle to use during calculations. Will override the values of the specified method.</dd> 
<dt><b>ImsaakAngle</b></dt> 
<dd>Specify imsaak and fajr angle difference. The default value is 1.5 degrees.</dd> 
<dt><b>FajrInterval</b></dt> 
<dd>Specify the number of minutes between fajr and shorooq. This should be a positive integer.</dd> 
<dt><b>IshaInterval</b></dt> 
<dd>Specify the number of minutes between Isha and Maghrib. This should be a positive integer.</dd> 
<dt><b>ImsaakInterval</b></dt> 
<dd>Specify a difference in minutes between imsaak and fajr. The default Imsaak interval from fajr is 10 minutes if the FajrInterval is set.</dd> 
<dt><b>ExtremeMethod</b></dt> 
<dd>Specify which method to use for high and extreme latitudes. The value needs to be an integer of one of the supported extreme methods. See descriptions of the --extreme option for a list of the supported methods.</dd> 
<dt><b>NearestLatitude</b></dt> 
<dd>Specify the latitude Used for the `Nearest Latitude' extreme methods. The default is at 48.5 degrees.</dd> 
<dt><b>RoundMethod</b></dt> 
<dd>Specify which method to use for rounding seconds. The value needs to be an integer of one of the supported rounding methods. See the --round option for a list of the supported methods.</dd>
</dl> <h3>Daylight Saving Time Settings</h3>
<p>By default, <b>ipraytime</b> uses the host's machine timezone information to determine whether daylight saving time is in effect or not. If this information is unavailable or not accurate, these options provide the means to explicitly set the DST status.</p>
<dl> 
<dt><b>DST</b></dt> 
<dd>Specify the current DST status. Set this to 0 to completely disable daylight saving time. Set it to 1 to always add one hour to the computed prayer times.</dd> 
<dt><b>DST-Start</b></dt> 
<dd>Specify the start date when daylight saving time adjustment is in effect for your location. This value should be a valid date in yyyymmdd form.</dd> 
<dt><b>DST-End</b></dt> 
<dd>Specify the date when daylight saving time adjustment period ends. This value should be a valid date in yyyymmdd form.</dd>
</dl> <h3>Display Settings</h3>
<dl> 
<dt><b>HourFormat</b></dt> 
<dd>Specify a time format for displaying the prayer times. The value should be 12 (regular time) or 24 (military time).</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>IPT_DATA</b></dt> 
<dd>One means to pass-in the various required settings is via this variable. The format of the variable needs to be &quot;LocationName Latitude Longitude UTCdiff AngleMethodNumber&quot;. For instance, <pre>setenv IPT_DATA &quot;Dubai 25.25 55.3 4 2&quot;</pre> </dd>
</dl> <h2>FILES</h2>
<p><i>~/.iprayrc</i> User configuration file.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>A sample (<b>~/.iprayrc</b>) showing how options are set:</dt> 
<dd> <pre>City: Brussels, Belguim
Latitude: 50.8333
Longitude: 4.3333
UTC: 1
AngleMethod: 2
Mathhab: 1
OffsetList: 0 0 1 2.21 3 -1</pre> </dd> 
<dt>Examples of using the command-line options:</dt> 
<dd> <pre>ipraytime -y 2007
ipraytime -f /home/user/.iprayrc-Oman
ipraytime -lat 29.5000 -lon 47.7500 -u 3 --anglemethod 2 -d 20071229 -h12
    </pre> </dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs on the web using http://bugs.arabeyes.org</p> <h2>AUTHORS</h2>
<p>Written by Nadim Shaikli and Thamer Mahmoud. Part of the Arabeyes.org project.</p> <h2>COPYRIGHT</h2>
<p><b>ipraytime</b> is subject to the GNU General Public License (GPL). <br/> Copyright © 2005, Arabeyes, Nadim Shaikli. <br/> Copyright © 2005-2010 Thamer Mahmoud</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ireminder/">ireminder</a></b>(1) - Prayer time reminder script that uses <b>ipraytime</b>.</p>

<p>The ITL library (libitl) from the Islamic Tools and Libraries project. It is the underlying requirement for <b>ipraytime</b> to function. The ITL library was created and is hosted at <b>www.arabeyes.org</b>.</p>

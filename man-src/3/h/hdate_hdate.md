---
title: "hdate_Hdate(3)"
name: "hdate_hdate"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hdate_hdate/"
description: "hdate::Hdate – Hdate class."
---

<p>hdate::Hdate – <b>Hdate</b> class.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;hdatepp.h&gt;</code></pre><h3>Public Member Functions</h3><p>Hdate () Hdate constructor. ~Hdate () Hdate destructor. void set_gdate (int d, int m, int y) compute date structure from the Gregorian date void set_hdate (int d, int m, int y) compute date structure from the Hebrew date void set_jd (int jd) compute date structure from the Julian day char * get_format_date (int s) get formatted hebrew date. char * get_day_of_week_string (int s) get name of week day. char * get_month_string (int s) get name month. char * get_hebrew_month_string (int s) get name hebrew month. char * get_holyday_string (int s) get name hebrew holiday. int get_holyday_type () get the hebrew holiday type. char * get_parasha_string (int s) get name hebrew parasha. char * get_hebrew_year_string () get name hebrew year. char * get_hebrew_day_string () get name hebrew hebrew day of the month int get_parasha () get parash number int get_holyday () get holiday number int get_gday () get Gregorian day of the month int get_gmonth () get Gregorian month int get_gyear () get Gregorian year int get_hday () get Hebrew day of the month int get_hmonth () get Hebrew month int get_hyear () get Hebrew year int get_day_of_the_week () get the day of the week int get_size_of_year () get the size of the Hebrew year in days int get_new_year_day_of_the_week () get the day of the week of hebrew new years int get_julian () get the Julian day number int get_days () get the number of days sice Tishrey I int get_weeks () get the number of weeks sice Tishrey I void set_location (double in_latitude, double in_longitude, int in_tz) set location int get_sunrise () sunrise time int get_sunset () sunset time int get_first_light () first light time int get_talit () talit time int get_first_stars () first stars time int get_three_stars () three stars time int get_sun_hour () sun light hour time int get_midday () midday hour time char * get_translator_string () name of translator void set_diaspora () set this hdate object to use diaspora holidays and dates void set_israel () set this hdate object to use israel holidays and dates</p><h2>Detailed Description</h2>
<p><b>Hdate</b> class.</p>
<p>class for Hebrew/Gregorian date conversions</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>hdate::Hdate::Hdate () [inline]<b></b></h3>
<p><b>Hdate</b> constructor.</p> <h3>hdate::Hdate::~Hdate () [inline]<b></b></h3>
<p><b>Hdate</b> destructor.</p> <h2>Member Function Documentation</h2> <h3>void hdate::Hdate::set_gdate (int d, int m, int y) [inline]<b></b></h3>
<p>compute date structure from the Gregorian date</p>
<p><b>Parameters:</b></p>
<p><i>d</i> Day of month 1..31
<br/>
<i>m</i> Month 1..12 , if m or d is 0 return current date.
<br/>
<i>y</i> Year in 4 digits e.g. 2001</p> <h3>void hdate::Hdate::set_hdate (int d, int m, int y) [inline]<i></i></h3>
<p>compute date structure from the Hebrew date</p>
<p><b>Parameters:</b></p>
<p><i>d</i> Day of month 1..31
<br/>
<i>m</i> Month 1..14 , if m or d is 0 return current date.
<br/>
<i>y</i> Year in 4 digits e.g. 5731</p> <h3>void hdate::Hdate::set_jd (int jd) [inline]<i></i></h3>
<p>compute date structure from the Julian day</p>
<p><b>Parameters:</b></p>
<p><i>jd</i> the julian day number.</p> <h3>char* hdate::Hdate::get_format_date (int s) [inline]<i></i></h3>
<p>get formatted hebrew date.</p>
<p>return the short ( e.g. '1 Tishrey' ) or long (e.g. 'Tuesday 18 Tishrey 5763 Hol hamoed Sukot' ) formatted date.</p>
<p><b>Parameters:</b></p>
<p><i>s</i> short flag.</p>
<p><b>Returns:</b></p>
<p>a static string of foramted date</p> <h3>char* hdate::Hdate::get_day_of_week_string (int s) [inline]<b></b></h3>
<p>get name of week day.</p>
<p><b>Parameters:</b></p>
<p><i>s</i> short flag true - returns a short string: sun, false returns: sunday.</p>
<p><b>Returns:</b></p>
<p>a static string of the day of the week</p> <h3>char* hdate::Hdate::get_month_string (int s) [inline]<b></b></h3>
<p>get name month.</p>
<p><b>Parameters:</b></p>
<p><i>s</i> short flag true - returns a short string: Mar, false returns: March.</p>
<p><b>Returns:</b></p>
<p>a static string of month name</p> <h3>char* hdate::Hdate::get_hebrew_month_string (int s) [inline]<b></b></h3>
<p>get name hebrew month.</p>
<p><b>Parameters:</b></p>
<p><i>s</i> short flag true - returns a short string.</p>
<p><b>Returns:</b></p>
<p>a static string of hebrew month name</p> <h3>char* hdate::Hdate::get_holyday_string (int s) [inline]<b></b></h3>
<p>get name hebrew holiday.</p>
<p><b>Parameters:</b></p>
<p><i>s</i> short flag true - returns a short string.</p>
<p><b>Returns:</b></p>
<p>a static string of hebrew holiday name</p> <h3>int hdate::Hdate::get_holyday_type () [inline]<b></b></h3>
<p>get the hebrew holiday type.</p>
<p><b>Returns:</b></p>
<p>the holiday type (1- regular holyday, 2- three regels, 3- tzom, 0- no holiday)</p> <h3>char* hdate::Hdate::get_parasha_string (int s) [inline]<b></b></h3>
<p>get name hebrew parasha.</p>
<p><b>Parameters:</b></p>
<p><i>s</i> short flag true - returns a short string.</p>
<p><b>Returns:</b></p>
<p>a static string of hebrew parash name</p> <h3>char* hdate::Hdate::get_hebrew_year_string () [inline]<b></b></h3>
<p>get name hebrew year.</p>
<p><b>Returns:</b></p>
<p>a static string of hebrew year</p> <h3>char* hdate::Hdate::get_hebrew_day_string () [inline]<b></b></h3>
<p>get name hebrew hebrew day of the month</p>
<p><b>Returns:</b></p>
<p>a static string of hebrew day of the month</p> <h3>int hdate::Hdate::get_parasha () [inline]<b></b></h3>
<p>get parash number</p>
<p><b>Returns:</b></p>
<p>the hebrew parasha number</p> <h3>int hdate::Hdate::get_holyday () [inline]<b></b></h3>
<p>get holiday number</p>
<p><b>Returns:</b></p>
<p>the hebrew holiday number</p> <h3>int hdate::Hdate::get_gday () [inline]<b></b></h3>
<p>get Gregorian day of the month</p>
<p><b>Returns:</b></p>
<p>the Gregorian day of the month</p> <h3>int hdate::Hdate::get_gmonth () [inline]<b></b></h3>
<p>get Gregorian month</p>
<p><b>Returns:</b></p>
<p>the Gregorian month</p> <h3>int hdate::Hdate::get_gyear () [inline]<b></b></h3>
<p>get Gregorian year</p>
<p><b>Returns:</b></p>
<p>the Gregorian year</p> <h3>int hdate::Hdate::get_hday () [inline]<b></b></h3>
<p>get Hebrew day of the month</p>
<p><b>Returns:</b></p>
<p>the Hebrew day of the month</p> <h3>int hdate::Hdate::get_hmonth () [inline]<b></b></h3>
<p>get Hebrew month</p>
<p><b>Returns:</b></p>
<p>the Hebrew month</p> <h3>int hdate::Hdate::get_hyear () [inline]<b></b></h3>
<p>get Hebrew year</p>
<p><b>Returns:</b></p>
<p>the Hebrew year</p> <h3>int hdate::Hdate::get_day_of_the_week () [inline]<b></b></h3>
<p>get the day of the week</p>
<p><b>Returns:</b></p>
<p>the day of the week</p> <h3>int hdate::Hdate::get_size_of_year () [inline]<b></b></h3>
<p>get the size of the Hebrew year in days</p>
<p><b>Returns:</b></p>
<p>the size of the Hebrew year in days</p> <h3>int hdate::Hdate::get_new_year_day_of_the_week () [inline]<b></b></h3>
<p>get the day of the week of hebrew new years</p>
<p><b>Returns:</b></p>
<p>the day of the week of hebrew new years</p> <h3>int hdate::Hdate::get_julian () [inline]<b></b></h3>
<p>get the Julian day number</p>
<p><b>Returns:</b></p>
<p>the Julian day number</p> <h3>int hdate::Hdate::get_days () [inline]<b></b></h3>
<p>get the number of days sice Tishrey I</p>
<p><b>Returns:</b></p>
<p>the the number of days sice Tishrey I</p> <h3>int hdate::Hdate::get_weeks () [inline]<b></b></h3>
<p>get the number of weeks sice Tishrey I</p>
<p><b>Returns:</b></p>
<p>the the number of weeks sice Tishrey I</p> <h3>void hdate::Hdate::set_location (double in_latitude, double in_longitude, int in_tz) [inline]<b></b></h3>
<p>set location</p>
<p><b>Parameters:</b></p>
<p><i>in_longitude</i> longitude to use in calculations degrees, negative values are east
<br/>
<i>in_latitude</i> latitude to use in calculations degrees, negative values are south
<br/>
<i>in_tz</i> time zone</p> <h3>int hdate::Hdate::get_sunrise () [inline]<i></i></h3>
<p>sunrise time</p>
<p><b>Returns:</b></p>
<p>sunrise in minutes after midnight (00:00)</p> <h3>int hdate::Hdate::get_sunset () [inline]<b></b></h3>
<p>sunset time</p>
<p><b>Returns:</b></p>
<p>sunset in minutes after midnight (00:00)</p> <h3>int hdate::Hdate::get_first_light () [inline]<b></b></h3>
<p>first light time</p>
<p><b>Returns:</b></p>
<p>first light in minutes after midnight (00:00)</p> <h3>int hdate::Hdate::get_talit () [inline]<b></b></h3>
<p>talit time</p>
<p><b>Returns:</b></p>
<p>talit time in minutes after midnight (00:00)</p> <h3>int hdate::Hdate::get_first_stars () [inline]<b></b></h3>
<p>first stars time</p>
<p><b>Returns:</b></p>
<p>first stars in minutes after midnight (00:00)</p> <h3>int hdate::Hdate::get_three_stars () [inline]<b></b></h3>
<p>three stars time</p>
<p><b>Returns:</b></p>
<p>three stars in minutes after midnight (00:00)</p> <h3>int hdate::Hdate::get_sun_hour () [inline]<b></b></h3>
<p>sun light hour time</p>
<p><b>Returns:</b></p>
<p>sun light hour in minutes</p> <h3>int hdate::Hdate::get_midday () [inline]<b></b></h3>
<p>midday hour time</p>
<p><b>Returns:</b></p>
<p>midday hour in minutes</p> <h3>char* hdate::Hdate::get_translator_string () [inline]<b></b></h3>
<p>name of translator</p>
<p><b>Returns:</b></p>
<p>a static string with name of translator, or NULL if none</p> <h3>void hdate::Hdate::set_diaspora () [inline]<b></b></h3>
<p>set this <b>hdate</b> object to use diaspora holidays and dates</p> <h3>void hdate::Hdate::set_israel () [inline]<b></b></h3>
<p>set this <b>hdate</b> object to use israel holidays and dates</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for libhdate C++ language from the source code.</p>

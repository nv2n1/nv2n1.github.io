---
title: "hdate.h(3)"
name: "hdate-h"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hdate-h/"
description: "src/hdate.h –"
---

<p>src/hdate.h –</p>
<p>libhdate C language header.</p>
 <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct hdate_struct libhdate Hebrew date struct</p><h3>Defines</h3><pre><code>#define HDATE_DIASPORA_FLAG -1
use diaspora dates and holydays flag #define HDATE_ISRAEL_FLAG 0
use israel dates and holydays flag #define HDATE_SHORT_FLAG -1
use short strings flag #define HDATE_LONG_FLAG 0
use long strings flag #define HEBREW_NUMBER_BUFFER_SIZE 17
for hdate_get_int_string_ and hdate_get_int_wstring #define HEBREW_WNUMBER_BUFFER_SIZE 9
#define HDATE_STRING_INT 0
for function hdate_string: identifies string type: integer #define HDATE_STRING_DOW 1
for function hdate_string: identifies string type: day of week #define HDATE_STRING_PARASHA 2
for function hdate_string: identifies string type: parasha #define HDATE_STRING_HMONTH 3
for function hdate_string: identifies string type: hebrew_month #define HDATE_STRING_GMONTH 4
for function hdate_string: identifies string type: gregorian_month #define HDATE_STRING_HOLIDAY 5
for function hdate_string: identifies string type: holiday #define HDATE_STRING_OMER 6
#define HDATE_STRING_SHORT 1
for function hdate_string: use short form, if one exists #define HDATE_STRING_LONG 0
for function hdate_string: use long form #define HDATE_STRING_HEBREW 1
for function hdate_string: use embedded hebrew string #define HDATE_STRING_LOCAL 0
for function hdate_string: use local locale string</code></pre><h3>Functions</h3><p>hdate_struct * hdate_set_gdate (hdate_struct *h, int d, int m, int y) compute date structure from the Gregorian date hdate_struct * hdate_set_hdate (hdate_struct *h, int d, int m, int y) compute date structure from the Hebrew date hdate_struct * hdate_set_jd (hdate_struct *h, int jd) compute date structure from the Julian day char * hdate_get_format_date (hdate_struct const *h, int diaspora, int s) Return a string, with the hebrew date. int hdate_get_parasha (hdate_struct const *h, int diaspora) get the number of hebrew parasha. int hdate_get_holyday (hdate_struct const *h, int diaspora) get the number of hebrew holiday. char * hdate_get_int_string (int n) convert an integer to hebrew string. char * hdate_get_day_string (int day, int s) Return a static string, with name of week day. char * hdate_get_month_string (int month, int s) Return a static string, with name of month. char * hdate_get_hebrew_month_string (int month, int s) Return a static string, with name of hebrew month. char * hdate_get_holyday_string (int holyday, int s) Name of hebrew holiday. char * hdate_get_parasha_string (int parasha, int s) Name of Parasha. char * hdate_get_omer_string (int omer_day) Return a static string, with the day in the omer. int hdate_get_omer_day (hdate_struct const *h) Return the day in the omer of the given date. int hdate_get_holyday_type (int holyday) Return number of hebrew holyday type. int hdate_get_size_of_hebrew_year (int hebrew_year) size of hebrew year in days. int hdate_days_from_3744 (int hebrew_year) Days since Tishrey 3744. int hdate_get_year_type (int size_of_year, int new_year_dw) Return Hebrew year type based on size and first week day of year. int hdate_gdate_to_jd (int day, int month, int year) Compute Julian day from Gregorian date. int hdate_hdate_to_jd (int day, int month, int year, int *jd_tishrey1, int *jd_tishrey1_next_year) Compute Julian day from Hebrew day, month and year. void hdate_jd_to_gdate (int jd, int *day, int *month, int *year) Converting from the Julian day to the Gregorian date. void hdate_jd_to_hdate (int jd, int *day, int *month, int *year, int *jd_tishrey1, int *jd_tishrey1_next_year) Converting from the Julian day to the Hebrew day. int hdate_get_day_of_year (int day, int month, int year) days from 1 january void hdate_get_utc_sun_time_deg (int day, int month, int year, double latitude, double longitude, double deg, int *sunrise, int *sunset) utc sun times for altitude at a gregorian date void hdate_get_utc_sun_time (int day, int month, int year, double latitude, double longitude, int *sunrise, int *sunset) utc sunrise/set time for a gregorian date void hdate_get_utc_sun_time_full (int day, int month, int year, double latitude, double longitude, int *sun_hour, int *first_light, int *talit, int *sunrise, int *midday, int *sunset, int *first_stars, int *three_stars) utc sunrise/set time for a gregorian date int hdate_get_gday (hdate_struct const *h) get the Gregorian day of the month int hdate_get_gmonth (hdate_struct const *h) get the Gregorian month int hdate_get_gyear (hdate_struct const *h) get the Gregorian year int hdate_get_hday (hdate_struct const *h) get the Hebrew day of the month int hdate_get_hmonth (hdate_struct const *h) get the Hebrew month int hdate_get_hyear (hdate_struct const *h) get the Hebrew year int hdate_get_day_of_the_week (hdate_struct const *h) get the day of the week int hdate_get_size_of_year (hdate_struct const *h) get the size of the hebrew year int hdate_get_new_year_day_of_the_week (hdate_struct const *h) get the new year day of the week int hdate_get_julian (hdate_struct const *h) get the Julian day number int hdate_get_days (hdate_struct const *h) get the number of days passed since 1 tishrey int hdate_get_weeks (hdate_struct const *h) get the number of weeks passed since 1 tishrey hdate_struct * new_hdate () creat a new hdate struct object, must be deleted using delete_hdate. hdate_struct * delete_hdate (hdate_struct *h) delete an hdate struct object. char * hdate_get_version_string () Return a static string, with the package name and version. char * hdate_get_translator_string () name of translator int hdate_is_hebrew_locale () helper function to find hebrew locale char * hdate_string (int type_of_string, int index, int short_form, int hebrew_form) Return string values for hdate information.</p><h2>Detailed Description</h2>
<p>libhdate C language header.</p>
<p>libhdate - Hebrew calendar library, the C language header file.</p> <h2>Define Documentation</h2> <h3>#define <b>HDATE_DIASPORA_FLAG</b> -1</h3>
<p>use diaspora dates and holydays flag</p> <h3>#define <b>HDATE_ISRAEL_FLAG</b> 0</h3>
<p>use israel dates and holydays flag</p> <h3>#define <b>HDATE_SHORT_FLAG</b> -1</h3>
<p>use short strings flag</p> <h3>#define <b>HDATE_LONG_FLAG</b> 0</h3>
<p>use long strings flag</p> <h3>#define <b>HEBREW_NUMBER_BUFFER_SIZE</b> 17</h3>
<p>for hdate_get_int_string_ and hdate_get_int_wstring <b>Note:</b></p>
<p>How large should the buffer be? Hebrew year 10,999 would be י'תתקצ&quot;ט, eight characters, each two bytes, plus an end-of-string delimiter, equals 17. This could effectively yield a range extending to Hebrew year 11,899, י'א תתצ'ט, due to the extra ק needed for the '900' century. However, for readability, I would want a an extra space at that point between the millennium and the century...</p> <h3>#define <b>HEBREW_WNUMBER_BUFFER_SIZE</b> 9</h3> <h3>#define <b>HDATE_STRING_INT</b> 0</h3>
<p>for function hdate_string: identifies string type: integer</p> <h3>#define <b>HDATE_STRING_DOW</b> 1</h3>
<p>for function hdate_string: identifies string type: day of week</p> <h3>#define <b>HDATE_STRING_PARASHA</b> 2</h3>
<p>for function hdate_string: identifies string type: parasha</p> <h3>#define <b>HDATE_STRING_HMONTH</b> 3</h3>
<p>for function hdate_string: identifies string type: hebrew_month</p> <h3>#define <b>HDATE_STRING_GMONTH</b> 4</h3>
<p>for function hdate_string: identifies string type: gregorian_month</p> <h3>#define <b>HDATE_STRING_HOLIDAY</b> 5</h3>
<p>for function hdate_string: identifies string type: holiday</p> <h3>#define <b>HDATE_STRING_OMER</b> 6</h3> <h3>#define <b>HDATE_STRING_SHORT</b> 1</h3>
<p>for function hdate_string: use short form, if one exists</p> <h3>#define <b>HDATE_STRING_LONG</b> 0</h3>
<p>for function hdate_string: use long form</p> <h3>#define <b>HDATE_STRING_HEBREW</b> 1</h3>
<p>for function hdate_string: use embedded hebrew string</p> <h3>#define <b>HDATE_STRING_LOCAL</b> 0</h3>
<p>for function hdate_string: use local locale string</p> <h2>Function Documentation</h2> <h3><b>hdate_struct</b>* <b>hdate_set_gdate</b> (<b>hdate_struct</b> *h, intd, intm, inty)</h3>
<p>compute date structure from the Gregorian date <b>Parameters:</b></p>
<p><i>h</i> pointer this hdate struct.
<br/>
<i>d</i> Day of month 1..31
<br/>
<i>m</i> Month 1..12 if m or d is 0 return current date.
<br/>
<i>y</i> Year in 4 digits e.g. 2001</p>
<p><b>Returns:</b></p>
<p>pointer to this hdate struct</p> <h3><b>hdate_struct</b>* <b>hdate_set_hdate</b> (<b>hdate_struct</b> *h, intd, intm, inty)</h3>
<p>compute date structure from the Hebrew date <b>Parameters:</b></p>
<p><i>h</i> pointer this hdate struct.
<br/>
<i>d</i> Day of month 1..31
<br/>
<i>m</i> Month 1..14 ,(13 - Adar 1, 14 - Adar 2) if m or d is 0 return current date.
<br/>
<i>y</i> Year in 4 digits e.g. 5731</p>
<p><b>Returns:</b></p>
<p>pointer to this hdate struct</p> <h3><b>hdate_struct</b>* <b>hdate_set_jd</b> (<b>hdate_struct</b> *h, intjd)</h3>
<p>compute date structure from the Julian day <b>Parameters:</b></p>
<p><i>h</i> pointer this hdate struct.
<br/>
<i>jd</i> the julian day number.</p>
<p><b>Returns:</b></p>
<p>pointer to this hdate struct</p> <h3>char* <b>hdate_get_format_date</b> (<b>hdate_struct</b> const *h, intdiaspora, ints)</h3>
<p>Return a string, with the hebrew date. <b>Returns:</b></p>
<p>NULL pointer upon failure or, upon success, a pointer to a string containing the short ( e.g. '1 Tishrey' ) or long (e.g. 'Tuesday
<br/> 18 Tishrey 5763 Hol hamoed Sukot' ) formatted date. You must free() the pointer after use.</p>
<p><b>Parameters:</b></p>
<p><i>h</i> The <b>hdate_struct</b> of the date to print.
<br/>
<i>diaspora</i> if true give diaspora holydays
<br/>
<i>short_format</i> A short flag (true - returns a short string, false returns a long string).</p>
<p><b>Warning:</b></p>
<p>This was originally written using a local static string, calling for output to be copied away.</p> <h3>int <b>hdate_get_parasha</b> (<b>hdate_struct</b> const *h, intdiaspora)</h3>
<p>get the number of hebrew parasha. <b>Parameters:</b></p>
<p><i>h</i> pointer this hdate struct.
<br/>
<i>diaspora</i> if true give diaspora readings</p>
<p><b>Returns:</b></p>
<p>the number of parasha 1. Bereshit etc.. (55 through 61 are joined strings e.g. Vayakhel Pekudei)</p> <h3>int <b>hdate_get_holyday</b> (<b>hdate_struct</b> const *h, intdiaspora)</h3>
<p>get the number of hebrew holiday. <b>Parameters:</b></p>
<p><i>h</i> pointer this hdate struct.
<br/>
<i>diaspora</i> if true give diaspora holidays</p>
<p><b>Returns:</b></p>
<p>the number of holiday.</p> <h3>char* <b>hdate_get_int_string</b> (intn)</h3>
<p>convert an integer to hebrew string. <b>Parameters:</b></p>
<p><i>n</i> The int to convert ( 0 &lt; n &lt; 11000)</p>
<p><b>Returns:</b></p>
<p>a string of the hebrew number UTF-8 (logical)</p>
<p><b>Warning:</b></p>
<p>DEPRECATION: This function is now just a wrapper for hdate_string, and is subject to deprecation. Callers to this function must free() after using the memory pointed to by the return value. The original function outputted to a local static string, and suggested that the caller copied it away. [deprecation date 2011-12-28]</p> <h3>char* <b>hdate_get_day_string</b> (intday, ints)</h3>
<p>Return a static string, with name of week day. <b>Parameters:</b></p>
<p><i>day_of_week</i> The number of the day 1..7 (1 - sun).
<br/>
<i>short_form</i> A short flag (true - sun; false - sunday).</p>
<p><b>Warning:</b></p>
<p>DEPRECATION: This function is now just a wrapper for hdate_string, and is subject to deprecation. [deprecation date 2011-12-28]</p> <h3>char* <b>hdate_get_month_string</b> (intmonth, ints)</h3>
<p>Return a static string, with name of month. <b>Parameters:</b></p>
<p><i>month</i> The number of the month 1..12 (1 - jan).
<br/>
<i>short_form</i> A short flag.</p>
<p><b>Warning:</b></p>
<p>DEPRECATION: This function is now just a wrapper for hdate_string, and is subject to deprecation. [deprecation date 2011-12-28]</p> <h3>char* <b>hdate_get_hebrew_month_string</b> (intmonth, ints)</h3>
<p>Return a static string, with name of hebrew month. <b>Parameters:</b></p>
<p><i>month</i> The number of the month 1..14 (1 - tishre, 13 - adar 1, 14 - adar 2).
<br/>
<i>short_form</i> A short flag.</p>
<p><b>Warning:</b></p>
<p>DEPRECATION: This function is now just a wrapper for hdate_string, and is subject to deprecation. [deprecation date 2011-12-28]</p> <h3>char* <b>hdate_get_holyday_string</b> (intholyday, ints)</h3>
<p>Name of hebrew holiday. <b>Parameters:</b></p>
<p><i>holiday</i> The holiday number.
<br/>
<i>short_text</i> A short flag. 0=true, !0=false</p>
<p><b>Warning:</b></p>
<p>DEPRECATION: This function is now just a wrapper for hdate_string, and is subject to deprecation. [deprecation date 2011-12-28]</p> <h3>char* <b>hdate_get_parasha_string</b> (intparasha, ints)</h3>
<p>Name of Parasha. <b>Parameters:</b></p>
<p><i>parasha</i> The Number of Parasha 1-Bereshit (55 through 61 are joined strings e.g. Vayakhel Pekudei)
<br/>
<i>short_form</i> A short flag. 0=true, !0 = false</p>
<p><b>Warning:</b></p>
<p>DEPRECATION: This function is now just a wrapper for hdate_string, and is subject to deprecation. [deprecation date 2011-12-28]</p> <h3>char* <b>hdate_get_omer_string</b> (intomer_day)</h3>
<p>Return a static string, with the day in the omer. <b>Parameters:</b></p>
<p><i>omer</i> day The day in the omer.</p>
<p><b>Returns:</b></p>
<p>a pointer to a string with the day in the omer. The caller must free() the pointer after use.</p>
<p><b>Warning:</b></p>
<p>DEPRECATION: This function is now just a wrapper for hdate_string, and is subject to deprecation.</p>
<p><b>Attention:</b></p>
<p>The prior version of this function returned a pointer to a static string buffer. The current version returns a pointer to a malloc()ed buffer and needs to be free()d after use. [deprecation date 2011-12-28]</p> <h3>int <b>hdate_get_omer_day</b> (<b>hdate_struct</b> const *h)</h3>
<p>Return the day in the omer of the given date. <b>Parameters:</b></p>
<p><i>h</i> The <b>hdate_struct</b> of the date to use.</p>
<p><b>Returns:</b></p>
<p>The day in the omer, starting from 1 (or 0 if not in sfirat ha omer)</p> <h3>int <b>hdate_get_holyday_type</b> (intholyday)</h3>
<p>Return number of hebrew holyday type. Holiday types: 0 - Regular day 1 - Yom tov (plus yom kippor) 2 - Erev yom kippur 3 - Hol hamoed 4 - Hanuka and purim 5 - Tzomot 6 - Independance day and Yom yerushalaim 7 - Lag baomer ,Tu beav, Tu beshvat 8 - Tzahal and Holocaust memorial days 9 - National days</p>
<p><b>Parameters:</b></p>
<p><i>holyday</i> the holyday number</p>
<p><b>Returns:</b></p>
<p>the number of holyday type.</p> <h3>int <b>hdate_get_size_of_hebrew_year</b> (inthebrew_year)</h3>
<p>size of hebrew year in days. <b>Parameters:</b></p>
<p><i>hebrew_year</i> the hebrew year.</p>
<p><b>Returns:</b></p>
<p>size of Hebrew year</p> <h3>int <b>hdate_days_from_3744</b> (inthebrew_year)</h3>
<p>Days since Tishrey 3744. <b>Author:</b></p>
<p>Amos Shapir 1984 (rev. 1985, 1992) Yaacov Zamir 2003-2005</p>
<p><b>Parameters:</b></p>
<p><i>hebrew_year</i> The Hebrew year</p>
<p><b>Returns:</b></p>
<p>Number of days since 3,1,3744</p> <h3>int <b>hdate_get_year_type</b> (intsize_of_year, intnew_year_dw)</h3>
<p>Return Hebrew year type based on size and first week day of year. <b>Parameters:</b></p>
<p><i>size_of_year</i> Length of year in days
<br/>
<i>new_year_dw</i> First week day of year</p>
<p><b>Returns:</b></p>
<p>the number for year type (1..14)</p> <h3>int <b>hdate_gdate_to_jd</b> (intday, intmonth, intyear)</h3>
<p>Compute Julian day from Gregorian date. <b>Author:</b></p>
<p>Yaacov Zamir (algorithm from Henry F. Fliegel and Thomas C. Van Flandern ,1968)</p>
<p><b>Parameters:</b></p>
<p><i>day</i> Day of month 1..31
<br/>
<i>month</i> Month 1..12
<br/>
<i>year</i> Year in 4 digits e.g. 2001</p>
<p><b>Returns:</b></p>
<p>the julian day number</p> <h3>int <b>hdate_hdate_to_jd</b> (intday, intmonth, intyear, int *jd_tishrey1, int *jd_tishrey1_next_year)</h3>
<p>Compute Julian day from Hebrew day, month and year. <b>Author:</b></p>
<p>Amos Shapir 1984 (rev. 1985, 1992) Yaacov Zamir 2003-2005</p>
<p><b>Parameters:</b></p>
<p><i>day</i> Day of month 1..31
<br/>
<i>month</i> Month 1..14 (13 - Adar 1, 14 - Adar 2)
<br/>
<i>year</i> Hebrew year in 4 digits e.g. 5753
<br/>
<i>jd_tishrey1</i> return the julian number of 1 Tishrey this year
<br/>
<i>jd_tishrey1_next_year</i> return the julian number of 1 Tishrey next year</p>
<p><b>Returns:</b></p>
<p>the julian day number</p> <h3>void <b>hdate_jd_to_gdate</b> (intjd, int *day, int *month, int *year)</h3>
<p>Converting from the Julian day to the Gregorian date. <b>Author:</b></p>
<p>Yaacov Zamir (Algorithm, Henry F. Fliegel and Thomas C. Van Flandern ,1968)</p>
<p><b>Parameters:</b></p>
<p><i>jd</i> Julian day
<br/>
<i>day</i> return Day of month 1..31
<br/>
<i>month</i> return Month 1..12
<br/>
<i>year</i> return Year in 4 digits e.g. 2001</p> <h3>void <b>hdate_jd_to_hdate</b> (intjd, int *day, int *month, int *year, int *jd_tishrey1, int *jd_tishrey1_next_year)</h3>
<p>Converting from the Julian day to the Hebrew day. <b>Author:</b></p>
<p>Yaacov Zamir 2005</p>
<p><b>Parameters:</b></p>
<p><i>jd</i> Julian day
<br/>
<i>day</i> return Day of month 1..31
<br/>
<i>month</i> return Month 1..14 (13 - Adar 1, 14 - Adar 2)
<br/>
<i>year</i> return Year in 4 digits e.g. 2001
<br/>
<i>jd_tishrey1</i> return the julian number of 1 Tishrey this year
<br/>
<i>jd_tishrey1_next_year</i> return the julian number of 1 Tishrey next year</p> <h3>int <b>hdate_get_day_of_year</b> (intday, intmonth, intyear)</h3>
<p>days from 1 january <b>Parameters:</b></p>
<p><i>day</i> this day of month
<br/>
<i>month</i> this month
<br/>
<i>year</i> this year</p>
<p><b>Returns:</b></p>
<p>the days from 1 jan</p> <h3>void <b>hdate_get_utc_sun_time_deg</b> (intday, intmonth, intyear, doublelatitude, doublelongitude, doubledeg, int *sunrise, int *sunset)</h3>
<p>utc sun times for altitude at a gregorian date Returns the sunset and sunrise times in minutes from 00:00 (utc time) if sun altitude in sunrise is deg degries. This function only works for altitudes sun realy is. If the sun never get to this altitude, the returned sunset and sunrise values will be negative. This can happen in low altitude when latitude is nearing the pols in winter times, the sun never goes very high in the sky there.</p>
<p><b>Parameters:</b></p>
<p><i>day</i> this day of month
<br/>
<i>month</i> this month
<br/>
<i>year</i> this year
<br/>
<i>longitude</i> longitude to use in calculations
<br/>
<i>latitude</i> latitude to use in calculations
<br/>
<i>deg</i> degrees of sun's altitude (0 - Zenith .. 90 - Horizon)
<br/>
<i>sunrise</i> return the utc sunrise in minutes
<br/>
<i>sunset</i> return the utc sunset in minutes</p> <h3>void <b>hdate_get_utc_sun_time</b> (intday, intmonth, intyear, doublelatitude, doublelongitude, int *sunrise, int *sunset)</h3>
<p>utc sunrise/set time for a gregorian date <b>Parameters:</b></p>
<p><i>day</i> this day of month
<br/>
<i>month</i> this month
<br/>
<i>year</i> this year
<br/>
<i>longitude</i> longitude to use in calculations degrees, negative values are east
<br/>
<i>latitude</i> latitude to use in calculations degrees, negative values are south
<br/>
<i>sunrise</i> return the utc sunrise in minutes after midnight (00:00)
<br/>
<i>sunset</i> return the utc sunset in minutes after midnight (00:00)</p> <h3>void <b>hdate_get_utc_sun_time_full</b> (intday, intmonth, intyear, doublelatitude, doublelongitude, int *sun_hour, int *first_light, int *talit, int *sunrise, int *midday, int *sunset, int *first_stars, int *three_stars)</h3>
<p>utc sunrise/set time for a gregorian date <b>Parameters:</b></p>
<p><i>day</i> this day of month
<br/>
<i>month</i> this month
<br/>
<i>year</i> this year
<br/>
<i>longitude</i> longitude to use in calculations
<br/>
<i>latitude</i> latitude to use in calculations
<br/>
<i>sun_hour</i> return the length of shaa zaminit in minutes
<br/>
<i>first_light</i> return the utc alut ha-shachar in minutes
<br/>
<i>talit</i> return the utc tphilin and talit in minutes
<br/>
<i>sunrise</i> return the utc sunrise in minutes
<br/>
<i>midday</i> return the utc midday in minutes
<br/>
<i>sunset</i> return the utc sunset in minutes
<br/>
<i>first_stars</i> return the utc tzeit hacochavim in minutes
<br/>
<i>three_stars</i> return the utc shlosha cochavim in minutes</p> <h3>int <b>hdate_get_gday</b> (<b>hdate_struct</b> const *h)</h3>
<p>get the Gregorian day of the month <b>Parameters:</b></p>
<p><i>h</i> pointer this hdate struct.</p>
<p><b>Returns:</b></p>
<p>the Gregorian day of the month, 1..31.</p> <h3>int <b>hdate_get_gmonth</b> (<b>hdate_struct</b> const *h)</h3>
<p>get the Gregorian month <b>Parameters:</b></p>
<p><i>h</i> pointer this hdate struct.</p>
<p><b>Returns:</b></p>
<p>the Gregorian month, jan = 1.</p> <h3>int <b>hdate_get_gyear</b> (<b>hdate_struct</b> const *h)</h3>
<p>get the Gregorian year <b>Parameters:</b></p>
<p><i>h</i> pointer this hdate struct.</p>
<p><b>Returns:</b></p>
<p>the Gregorian year.</p> <h3>int <b>hdate_get_hday</b> (<b>hdate_struct</b> const *h)</h3>
<p>get the Hebrew day of the month <b>Parameters:</b></p>
<p><i>h</i> pointer this hdate struct.</p>
<p><b>Returns:</b></p>
<p>the Hebrew day of the month, 1..30.</p> <h3>int <b>hdate_get_hmonth</b> (<b>hdate_struct</b> const *h)</h3>
<p>get the Hebrew month <b>Parameters:</b></p>
<p><i>h</i> pointer this hdate struct.</p>
<p><b>Returns:</b></p>
<p>the Hebrew month, Tishery = 1 .. Adar I =13, Adar II = 14.</p> <h3>int <b>hdate_get_hyear</b> (<b>hdate_struct</b> const *h)</h3>
<p>get the Hebrew year <b>Parameters:</b></p>
<p><i>h</i> pointer this hdate struct.</p>
<p><b>Returns:</b></p>
<p>the Hebrew year.</p> <h3>int <b>hdate_get_day_of_the_week</b> (<b>hdate_struct</b> const *h)</h3>
<p>get the day of the week <b>Parameters:</b></p>
<p><i>h</i> pointer this hdate struct.</p>
<p><b>Returns:</b></p>
<p>the the day of the week.</p> <h3>int <b>hdate_get_size_of_year</b> (<b>hdate_struct</b> const *h)</h3>
<p>get the size of the hebrew year <b>Parameters:</b></p>
<p><i>h</i> pointer this hdate struct.</p>
<p><b>Returns:</b></p>
<p>the the size of the hebrew year.</p> <h3>int <b>hdate_get_new_year_day_of_the_week</b> (<b>hdate_struct</b> const *h)</h3>
<p>get the new year day of the week <b>Parameters:</b></p>
<p><i>h</i> pointer this hdate struct.</p>
<p><b>Returns:</b></p>
<p>the the new year day of the week.</p> <h3>int <b>hdate_get_julian</b> (<b>hdate_struct</b> const *h)</h3>
<p>get the Julian day number <b>Parameters:</b></p>
<p><i>h</i> pointer this hdate struct.</p>
<p><b>Returns:</b></p>
<p>the Julian day number.</p> <h3>int <b>hdate_get_days</b> (<b>hdate_struct</b> const *h)</h3>
<p>get the number of days passed since 1 tishrey <b>Parameters:</b></p>
<p><i>h</i> pointer this hdate struct.</p>
<p><b>Returns:</b></p>
<p>the number of days passed since 1 tishrey.</p> <h3>int <b>hdate_get_weeks</b> (<b>hdate_struct</b> const *h)</h3>
<p>get the number of weeks passed since 1 tishrey <b>Parameters:</b></p>
<p><i>h</i> pointer this hdate struct.</p>
<p><b>Returns:</b></p>
<p>the number of weeks passed since 1 tishrey.</p> <h3><b>hdate_struct</b>* <b>new_hdate</b> ()</h3>
<p>creat a new hdate struct object, must be deleted using delete_hdate. <b>Returns:</b></p>
<p>a new hdate object</p> <h3><b>hdate_struct</b>* <b>delete_hdate</b> (<b>hdate_struct</b> *h)</h3>
<p>delete an hdate struct object. <b>Parameters:</b></p>
<p><i>h</i> pointer this hdate struct.</p> <h3>char* <b>hdate_get_version_string</b> ()</h3>
<p>Return a static string, with the package name and version. <b>Returns:</b></p>
<p>a static string, with the package name and version</p> <h3>char* <b>hdate_get_translator_string</b> ()</h3>
<p>name of translator <b>Returns:</b></p>
<p>a static string with name of translator, or NULL if none.</p> <h3>int <b>hdate_is_hebrew_locale</b> ()</h3>
<p>helper function to find hebrew locale <b>Returns:</b></p>
<p>0 - latin locale, -1 - hebrew locale</p> <h3>char* <b>hdate_string</b> (inttype_of_string, intindex, intshort_form, inthebrew_form)</h3>
<p>Return string values for hdate information. <b>Returns:</b></p>
<p>a pointer to a string containing the information. In the cases integers and omer, the strings will NOT be static, and the caller must free() them after use. Returns a null pointer upon failure.</p>
<p><b>Parameters:</b></p>
<p><i>type_of_string</i> 0 = integer, 1 = day of week, 2 = parshaot, 3 = hmonth, 4 = gmonth, 5 = holiday, 6 = omer
<br/>
<i>index</i> integer ( 0 &lt; n &lt; 11000) day of week ( 0 &lt; n &lt; 8 ) parshaot ( 0 , n &lt; 62 ) hmonth ( 0 &lt; n &lt; 15 ) gmonth ( 0 &lt; n &lt; 13 ) holiday ( 0 &lt; n &lt; 37 ) omer ( 0 &lt; n &lt; 50 )
<br/>
<i>short_form</i> 0 = short format
<br/>
<i>hebrew_form</i> 0 = not hebrew (native/embedded)</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libhdate C language from the source code.</p>

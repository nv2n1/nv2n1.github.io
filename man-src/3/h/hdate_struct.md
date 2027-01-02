---
title: "hdate_struct(3)"
name: "hdate_struct"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hdate_struct/"
description: "hdate_struct –"
---

<p>hdate_struct –</p>
<p>libhdate Hebrew date struct</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;hdate.h&gt;</code></pre><h3>Data Fields</h3><p>int hd_day int hd_mon int hd_year int gd_day int gd_mon int gd_year int hd_dw int hd_size_of_year int hd_new_year_dw int hd_year_type int hd_jd int hd_days int hd_weeks</p><h2>Detailed Description</h2>
<p>libhdate Hebrew date struct</p> <h2>Field Documentation</h2> <h3>int <b>hdate_struct::hd_day</b> The number of day in the hebrew month (1..31).</h3> <h3>int <b>hdate_struct::hd_mon</b> The number of the hebrew month 1..14 (1 - tishre, 13 - adar 1, 14 - adar 2).</h3> <h3>int <b>hdate_struct::hd_year</b> The number of the hebrew year.</h3> <h3>int <b>hdate_struct::gd_day</b> The number of the day in the month. (1..31)</h3> <h3>int <b>hdate_struct::gd_mon</b> The number of the month 1..12 (1 - jan).</h3> <h3>int <b>hdate_struct::gd_year</b> The number of the year.</h3> <h3>int <b>hdate_struct::hd_dw</b> The day of the week 1..7 (1 - sunday).</h3> <h3>int <b>hdate_struct::hd_size_of_year</b> The length of the year in days.</h3> <h3>int <b>hdate_struct::hd_new_year_dw</b> The week day of Hebrew new year.</h3> <h3>int <b>hdate_struct::hd_year_type</b> The number type of year.</h3> <h3>int <b>hdate_struct::hd_jd</b> The Julian day number</h3> <h3>int <b>hdate_struct::hd_days</b> The number of days passed since 1 tishrey</h3> <h3>int <b>hdate_struct::hd_weeks</b> The number of weeks passed since 1 tishrey</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for libhdate C language from the source code.</p>
